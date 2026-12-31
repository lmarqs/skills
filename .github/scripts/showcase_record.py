#!/usr/bin/env python3
"""Record what a skill produces: run each showcase case in isolated workers and keep the outputs.

A worker's whole context is the skill's files and one case. It gets no tools, settings, project
instructions or other skills, so the output shows the skill and nothing else.

Usage: showcase_record.py <skill> [case-prefix ...]
"""
import concurrent.futures
import datetime
import json
import pathlib
import re
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
RUNS = 3
# Pinned, because the CLI's default model changes and a record must say what produced it.
MODEL = "claude-opus-5-6"
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")


def skill_prompt(skill_dir):
    files = [skill_dir / "SKILL.md"] + sorted((skill_dir / "references").glob("*.md"))
    parts = ["You work by the skill below. Its files are given in full; where one names another, find it here."]
    parts += [f"\n\n===== FILE {f.relative_to(skill_dir)} =====\n\n{f.read_text(encoding='utf-8')}" for f in files]
    return "".join(parts)


def run_worker(system, message, empty_dir):
    result = subprocess.run(
        ["claude", "-p", "--model", MODEL, "--system-prompt", system, "--tools", "", "--setting-sources", "",
         "--strict-mcp-config", "--disable-slash-commands", "--no-session-persistence", "--output-format", "json"],
        input=message, capture_output=True, text=True, cwd=empty_dir, timeout=900, check=True)
    reply = json.loads(result.stdout)
    return reply["result"].strip() + "\n"


def main():
    skill, only = sys.argv[1], sys.argv[2:]
    showcase = ROOT / "workspaces" / skill / "showcase"
    config = json.loads((showcase / "showcase.json").read_text(encoding="utf-8"))
    with_skill = skill_prompt(ROOT / "skills" / skill)
    jobs = []
    for case in sorted((showcase / "cases").iterdir()):
        if only and not any(case.name.startswith(p) for p in only):
            continue
        body = (f"\n\n===CONTEXT===\n{(case / 'context.md').read_text(encoding='utf-8').strip()}"
                f"\n\n===INPUT===\n{(case / 'input.md').read_text(encoding='utf-8').strip()}\n")
        out = showcase / "runs" / case.name
        for n in range(1, RUNS + 1):
            jobs.append((out / f"run-{n}.md", with_skill, config["task"].format(skill_clause=config["skill_clause"]) + body))
        jobs.append((out / "without-skill.md", "You are a helpful assistant.", config["task"].format(skill_clause="") + body))

    with tempfile.TemporaryDirectory() as empty_dir, concurrent.futures.ThreadPoolExecutor(8) as pool:
        futures = {pool.submit(run_worker, system, message, empty_dir): path for path, system, message in jobs}
        for future in concurrent.futures.as_completed(futures):
            path = futures[future]
            text = future.result()
            # The launch still passes the account's email to the worker; a record must not carry it.
            if EMAIL.search(text) and not EMAIL.search((showcase / "cases" / path.parent.name / "input.md").read_text(encoding="utf-8")):
                sys.exit(f"{path}: the output holds an email address the input does not")
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
            print(path.relative_to(ROOT))

    commit = subprocess.run(["git", "log", "-1", "--format=%h", "--", f"skills/{skill}"],
                            capture_output=True, text=True, cwd=ROOT, check=True).stdout.strip()
    record = {"skill_commit": commit, "date": datetime.date.today().isoformat(), "model": MODEL, "runs_per_case": RUNS}
    (showcase / "runs" / "record.json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
