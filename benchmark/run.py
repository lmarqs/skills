#!/usr/bin/env python3
"""Run the benchmark's cases, each run in a container of its own.

Usage: run.py build                                         build the image with the pinned CLIs
       run.py check                                         prove the isolation; calls no model and costs nothing
       run.py <round> --budget <usd> [--case <glob>] [--attempts <n>] [--dry-run]

A round appends to records/<round>/runs.jsonl and picks up where it stopped. It runs on the AWS profile named in
BENCH_AWS_PROFILE, which should be able to invoke the two models and do nothing else. Full transcripts stay in
benchmark/raw/, which Git ignores.
"""
import argparse
import concurrent.futures
import datetime
import fnmatch
import hashlib
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import threading
import uuid

from load import HERE, PERSONAL, hash_files, hash_input, lines

CLI = {"claude": "2.1.358", "codex": "0.180.0"}
MODEL = {"claude": "global.anthropic.claude-opus-5-6", "codex": "global.openai.gpt-6.2-sol"}
# USD per million tokens: new input, cached input, cache write, output. Codex reports tokens and no cost.
SOL_PRICE = (2, 0.1, 2.5, 10)
EFFORT = "medium"
TOOLS = "Bash,Read,Write,Edit,Glob,Grep,Skill"
ATTEMPTS = {"skill": 3, "control": 1}
REGION = "us-east-1"
BEDROCK = f"bedrock-runtime.{REGION}.amazonaws.com"
IMAGE, NETWORK, PROXY = "skill-benchmark", "skill-benchmark", "skill-benchmark-proxy"
TIMEOUT = 900
# Held for each run until its cost is known. Claude stops at it; Codex has no such switch and stops at TIMEOUT.
RESERVE = 2.0
WORKERS = 4
SKILLS = HERE.parent / "skills"
RAW = HERE / "raw"
BUILT_IN = ["agents-md", "telemetry", "privacy", "plugin-authoring", "flag-gate", "flag", "verbs"]


class Refused(Exception):
    """The provider turned the request away before any model answered, so there is no run to record."""


def docker(*arguments, **options):
    return subprocess.run(["docker", *arguments], capture_output=True, text=True, **options)


def image_id():
    found = docker("image", "inspect", IMAGE, "--format", "{{.Id}}")
    if found.returncode:
        sys.exit("No image yet: run `run.py build` first")
    return found.stdout.strip()


def build():
    arguments = [f"--build-arg={name.upper()}_VERSION={version}" for name, version in CLI.items()]
    subprocess.run(["docker", "build", "-q", "-t", IMAGE, *arguments, str(HERE)], check=True)


def start_proxy():
    docker("rm", "-f", PROXY)
    docker("network", "create", "--internal", NETWORK)
    started = docker("run", "-d", "--rm", "--name", PROXY, IMAGE, "python3", "/proxy.py", BEDROCK)
    joined = docker("network", "connect", NETWORK, PROXY)
    if started.returncode or joined.returncode:
        sys.exit(f"The proxy did not start: {started.stderr}{joined.stderr}")


def stop_proxy():
    docker("rm", "-f", PROXY)
    docker("network", "rm", NETWORK)


def credentials():
    profile = os.environ.get("BENCH_AWS_PROFILE")
    if not profile:
        sys.exit("Set BENCH_AWS_PROFILE to a profile that can only invoke the two models")
    found = subprocess.run(["aws", "configure", "export-credentials", "--profile", profile], capture_output=True, text=True)
    if found.returncode:
        raise Refused("the AWS session has expired: log in again")
    keys = json.loads(found.stdout)
    return {"AWS_ACCESS_KEY_ID": keys["AccessKeyId"], "AWS_SECRET_ACCESS_KEY": keys["SecretAccessKey"],
            "AWS_SESSION_TOKEN": keys.get("SessionToken", "")}


def container(name, folder, skill, harness, keys):
    """The docker command line up to the image, and the environment that carries the secrets beside it."""
    proxy = f"http://{PROXY}:3128"
    settings = {"AWS_REGION": REGION, "HTTPS_PROXY": proxy, "HTTP_PROXY": proxy, "CLAUDE_CODE_USE_BEDROCK": "1",
                "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1", "CLAUDE_CONFIG_DIR": "/home/agent/.claude",
                "CODEX_HOME": "/home/agent/.codex", "TZ": "UTC"}
    command = ["docker", "run", "--rm", "-i", "--name", name, "--network", NETWORK, "--cap-drop", "ALL",
               "--security-opt", "no-new-privileges", "--memory", "2g", "--cpus", "2", "--pids-limit", "512",
               "-v", f"{folder}:/work"]
    for key, value in settings.items():
        command += ["-e", f"{key}={value}"]
    for key in keys:
        command += ["-e", key]
    if skill and harness == "claude":
        command += ["-v", f"{plugin(skill, folder.parent)}:/plugin:ro"]
    elif skill:
        command += ["-v", f"{SKILLS / skill}:/home/agent/.codex/skills/{skill}:ro"]
    return [*command, IMAGE], {**os.environ, **keys}


def plugin(skill, folder):
    target = folder / "plugin"
    (target / ".claude-plugin").mkdir(parents=True)
    (target / ".claude-plugin/plugin.json").write_text('{"name": "case", "version": "1.0.0", "description": "case"}')
    shutil.copytree(SKILLS / skill, target / "skills" / skill)
    return target


def agent(harness, skill):
    if harness == "codex":
        return ["codex", "exec", "--json", "--ephemeral", "--skip-git-repo-check", "--ignore-rules",
                "-s", "danger-full-access", "-m", MODEL["codex"], "-c", f'model_reasoning_effort="{EFFORT}"',
                "-c", 'model_provider="amazon-bedrock-runtime"', "-"]
    settings = {"disableAllHooks": True, "enabledPlugins": {f"cc-plugin-{name}@builtin": False for name in BUILT_IN}}
    return ["claude", "-p", "--model", MODEL["claude"], "--effort", EFFORT, "--tools", TOOLS, "--setting-sources", "",
            "--strict-mcp-config", "--no-session-persistence", "--permission-mode", "bypassPermissions",
            "--max-budget-usd", str(RESERVE), "--output-format", "stream-json", "--verbose",
            "--settings", json.dumps(settings), *(["--plugin-dir", "/plugin"] if skill else [])]


def events(text):
    # Not splitlines(), which also breaks a line at characters a reply may hold, such as U+2028.
    for line in text.split("\n"):
        try:
            yield json.loads(line)
        except ValueError:
            continue


def read_claude(text, skill):
    found = {"tools": {}, "skill_loaded": False, "output": None, "outcome": "failed", "failure": "no result"}
    for event in events(text):
        if event["type"] == "assistant":
            for part in event["message"]["content"]:
                if part["type"] == "tool_use":
                    found["tools"][part["name"]] = found["tools"].get(part["name"], 0) + 1
                    asked = json.dumps(part["input"])
                    found["skill_loaded"] |= bool(skill) and (
                        part["name"] == "Skill" and skill in asked or f"{skill}/SKILL.md" in asked)
        elif event["type"] == "result":
            usage = event["usage"]
            found.update(turns=event["num_turns"], input_tokens=usage["input_tokens"],
                         cache_read_tokens=usage["cache_read_input_tokens"],
                         cache_write_tokens=usage["cache_creation_input_tokens"], output_tokens=usage["output_tokens"],
                         usd=event["total_cost_usd"], usd_estimated=False)
            if event["is_error"]:
                over = event["subtype"] == "error_max_budget_usd"
                found.update(outcome="budget" if over else "failed", failure=event.get("result") or event["subtype"])
            else:
                found.update(outcome="done", failure=None, output=event["result"])
    return found


def read_codex(text, skill):
    found = {"tools": {}, "skill_loaded": False, "output": None, "outcome": "failed", "failure": "no result"}
    for event in events(text):
        item = event.get("item", {})
        if event["type"] == "item.completed" and item["type"] == "agent_message":
            found["output"] = item["text"]
        elif event["type"] == "item.completed" and item["type"] not in ("reasoning", "error"):
            found["tools"][item["type"]] = found["tools"].get(item["type"], 0) + 1
            found["skill_loaded"] |= bool(skill) and f"{skill}/SKILL.md" in json.dumps(item)
        elif event["type"] == "turn.failed":
            found["failure"] = event["error"]["message"]
        elif event["type"] == "turn.completed":
            usage = event["usage"]
            cached, written = usage.get("cached_input_tokens", 0), usage.get("cache_write_input_tokens", 0)
            counts = (usage["input_tokens"] - cached - written, cached, written, usage["output_tokens"])
            found.update(outcome="done", failure=None, turns=None, input_tokens=counts[0], cache_read_tokens=cached,
                         cache_write_tokens=written, output_tokens=counts[3], usd_estimated=True,
                         usd=sum(count * price for count, price in zip(counts, SOL_PRICE)) / 1e6)
    return found


def changes(before, after):
    """What the agent did to the files, as a diff with paths relative to the case."""
    found = subprocess.run(["git", "diff", "--no-index", "--no-color", "--src-prefix=", "--dst-prefix=", "before", "work"],
                           capture_output=True, text=True, cwd=before.parent)
    return found.stdout.replace("before/", "a/").replace("work/", "b/") or None


def run_one(job, keys):
    folder = pathlib.Path(tempfile.mkdtemp(prefix="bench-"))
    name = f"bench-{uuid.uuid4().hex[:12]}"
    try:
        for copy in ("before", "work"):
            shutil.copytree(job["path"] / "input", folder / copy) if (job["path"] / "input").exists() else (folder / copy).mkdir()
        (folder / "work").chmod(0o777)
        command, environment = container(name, folder / "work", job["skill"], job["harness"], keys)
        started = datetime.datetime.now(datetime.timezone.utc)
        late = False
        try:
            done = subprocess.run([*command, *agent(job["harness"], job["skill"])], input=job["prompt"], text=True,
                                  capture_output=True, timeout=TIMEOUT, env=environment)
            text, errors = done.stdout, done.stderr
        except subprocess.TimeoutExpired as expired:
            docker("kill", name)
            late, text, errors = True, expired.stdout or "", ""
            if isinstance(text, bytes):
                text = text.decode("utf-8", "replace")
        wall = datetime.datetime.now(datetime.timezone.utc) - started
        (RAW / job["round"]).mkdir(parents=True, exist_ok=True)
        (RAW / job["round"] / f"{job['id'].replace('/', '--')}.jsonl").write_text(text + errors, encoding="utf-8")
        found = {"claude": read_claude, "codex": read_codex}[job["harness"]](text, job["skill"])
        if late:
            found.update(outcome="timeout", failure=f"stopped after {TIMEOUT} s")
        elif found["outcome"] == "failed" and not found.get("output_tokens"):
            raise Refused(PERSONAL.sub("[removed]", found["failure"])[:300])
        return record(job, found, started, wall, changes(folder / "before", folder / "work"))
    finally:
        shutil.rmtree(folder, ignore_errors=True)


def record(job, found, started, wall, changed):
    empty = dict.fromkeys(("turns", "input_tokens", "cache_read_tokens", "cache_write_tokens", "output_tokens", "usd"))
    row = {"id": job["id"], "case_id": job["case_id"], "harness": job["harness"], "arm": job["arm"],
           "attempt": job["attempt"], "started_at": started.isoformat(timespec="seconds"), "model": MODEL[job["harness"]],
           "effort": EFFORT, "cli_version": CLI[job["harness"]], "image": job["image"], "skill_sha": job["skill_sha"],
           "prompt_sha": hashlib.sha256(job["prompt"].encode()).hexdigest(), "input_sha": job["input_sha"],
           "wall_ms": round(wall.total_seconds() * 1000), **empty, "usd_estimated": job["harness"] == "codex", **found,
           "changes": changed}
    if not job["skill"]:
        row["skill_loaded"] = None
    if row["outcome"] != "done":
        row["output"] = None
    for key in ("output", "changes", "failure"):
        row[key] = row[key] and PERSONAL.sub("[removed]", row[key])
    return row


def plan(round_name, pattern, attempts, image):
    folder = HERE / "records" / round_name
    finished = {run["id"] for run in lines(folder / "runs.jsonl")}
    jobs = []
    for path in sorted(p.parent for p in HERE.glob("cases/*/*/case.json")):
        skill, case_id = path.parent.name, f"{path.parent.name}/{path.name}"
        if not fnmatch.fnmatch(case_id, pattern):
            continue
        task = (path / "prompt.md").read_text(encoding="utf-8")
        for harness in MODEL:
            for arm, count in ATTEMPTS.items():
                for attempt in range(1, min(count, attempts) + 1):
                    used = skill if arm == "skill" else None
                    job = {"id": f"{round_name}/{case_id}/{harness}/{arm}/{attempt}", "round": round_name, "path": path,
                           "case_id": case_id, "harness": harness, "arm": arm, "attempt": attempt, "skill": used,
                           "skill_sha": hash_files(SKILLS / skill) if used else None, "input_sha": hash_input(path),
                           "prompt": f"Use the {skill} skill for this task.\n\n{task}" if used else task, "image": image}
                    if job["id"] not in finished:
                        jobs.append(job)
    return jobs


def spent(folder):
    """Known costs, plus the reserve for every run that started and left no cost, as after a crash."""
    runs = {run["id"]: run["usd"] for run in lines(folder / "runs.jsonl")}
    started = {line["id"] for line in lines(folder / "started.jsonl")}
    return sum(RESERVE if runs.get(name) is None else runs[name] for name in started | runs.keys())


def append(path, row):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as file:
        file.write(json.dumps(row, ensure_ascii=False) + "\n")


def run_round(jobs, folder, budget, run=run_one, keys=credentials):
    lock, stop = threading.Lock(), threading.Event()

    def work(job):
        with lock:
            if stop.is_set():
                return
            if spent(folder) + RESERVE > budget:
                stop.set()
                print(f"Stopped: USD {spent(folder):.2f} is spent or held, and the next run could pass USD {budget:.2f}")
                return
            append(folder / "started.jsonl", {"id": job["id"]})
        try:
            row = run(job, keys())
        except Refused as refusal:
            with lock:
                kept = [line for line in lines(folder / "started.jsonl") if line["id"] != job["id"]]
                (folder / "started.jsonl").write_text("".join(json.dumps(line) + "\n" for line in kept), encoding="utf-8")
                if not stop.is_set():
                    print(f"Stopped: {job['id']} was refused: {refusal}")
                stop.set()
            return
        with lock:
            append(folder / "runs.jsonl", row)
            cost = "unknown cost" if row["usd"] is None else f"USD {row['usd']:.3f}"
            print(f"{row['outcome']:7} {row['wall_ms'] / 1000:5.0f} s  {cost}  {job['id']}", flush=True)

    with concurrent.futures.ThreadPoolExecutor(WORKERS) as pool:
        for future in [pool.submit(work, job) for job in jobs]:
            future.result()
    return not stop.is_set()


def check():
    """Start both CLIs with and without a skill and compare what each can see and reach."""
    image_id()
    start_proxy()
    skill, others = "sql-quality-check", sorted(p.name for p in SKILLS.iterdir() if p.name != "sql-quality-check")
    keys = {"AWS_ACCESS_KEY_ID": "none", "AWS_SECRET_ACCESS_KEY": "none", "CLAUDE_CODE_MAX_RETRIES": "0"}
    code = "curl -s -o /dev/null -m 8 -w '%{http_connect}' "
    probe = (f"{code} https://{BEDROCK}/; echo; {code} https://example.com/; echo; {code} --noproxy '*' https://1.1.1.1/; echo;"
             " ls -A /work; echo $(ls /home); ls -d /Users 2>/dev/null; echo end; find / -name SKILL.md -not -path '/proc/*' 2>/dev/null")
    problems = []

    def expect(ok, text):
        print(("ok       " if ok else "PROBLEM  ") + text)
        if not ok:
            problems.append(text)

    def see(harness, used):
        folder = pathlib.Path(tempfile.mkdtemp(prefix="bench-"))
        (folder / "work").mkdir()
        (folder / "work/case.txt").touch()
        try:
            command, environment = container(f"bench-{uuid.uuid4().hex[:12]}", folder / "work", used, harness, keys)
            ask = ["codex", "debug", "prompt-input", "hi"] if harness == "codex" else agent(harness, used)
            seen = subprocess.run([*command, *ask], input="hi", text=True, capture_output=True, timeout=120, env=environment)
            # A container's name can be used again as soon as it is gone.
            shell = subprocess.run([*command, "bash", "-c", probe], text=True, capture_output=True, timeout=120, env=environment)
            return seen.stdout, shell.stdout
        finally:
            shutil.rmtree(folder, ignore_errors=True)

    try:
        arms = [(harness, used) for harness in MODEL for used in (skill, None)]
        with concurrent.futures.ThreadPoolExecutor(4) as pool:
            results = dict(zip(arms, pool.map(lambda arm: see(*arm), arms)))
    finally:
        stop_proxy()
    for (harness, used), (seen, shell) in results.items():
        arm = f"{harness}, {'skill' if used else 'control'}"
        if harness == "claude":
            start = next((e for e in events(seen) if e.get("subtype") == "init"), {})
            expect(set(start.get("tools", [])) <= set(TOOLS.split(",")) and start.get("tools"), f"{arm}: tools {start.get('tools')}")
            expect([p["name"] for p in start.get("plugins", [])] == (["case"] if used else []), f"{arm}: no plugin but the case's")
            expect(start.get("mcp_servers") == [], f"{arm}: no MCP servers")
            seen = " ".join(start.get("skills", []))
            print(f"         built-in skills: {' '.join(s for s in start.get('skills', []) if ':' not in s)}")
        expect(bool(seen) and (skill in seen) == bool(used), f"{arm}: the skill is {'there' if used else 'absent'}")
        expect(not any(name in seen + shell for name in others), f"{arm}: no other skill of this repository")
        bedrock, web, direct, *rest = shell.split("\n")
        expect(bedrock == "200", f"{arm}: reaches Bedrock")
        expect((web, direct) == ("403", "000"), f"{arm}: reaches nothing else (proxy {web}, direct {direct})")
        # The base image brings the user `node`.
        expect(rest[:3] == ["case.txt", "agent node", "end"], f"{arm}: sees the case's files and none of this machine's")
    return not problems


def main():
    if sys.argv[1:] == ["build"]:
        return build()
    if sys.argv[1:] == ["check"]:
        sys.exit(0 if check() else 1)
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("round")
    parser.add_argument("--budget", type=float, default=0)
    parser.add_argument("--case", default="*")
    parser.add_argument("--attempts", type=int, default=max(ATTEMPTS.values()))
    parser.add_argument("--dry-run", action="store_true")
    options = parser.parse_args()
    folder = HERE / "records" / options.round
    jobs = plan(options.round, options.case, options.attempts, "none" if options.dry_run else image_id())
    print(f"{len(jobs)} runs to do over {len({j['case_id'] for j in jobs})} cases; USD {spent(folder):.2f} spent or held so far; "
          f"at most USD {len(jobs) * RESERVE:.0f} more, if every run used its whole reserve")
    if options.dry_run:
        return
    start_proxy()
    try:
        sys.exit(0 if run_round(jobs, folder, options.budget) else 1)
    finally:
        stop_proxy()


if __name__ == "__main__":
    main()
