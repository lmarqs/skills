#!/usr/bin/env python3
"""Build the benchmark database from the JSON records.

Usage: load.py <database> [<data directory>]

The data directory, this one by default, holds cases/<skill>/<case>/case.json and
records/<round>/{runs,verdicts,judge_spend}.jsonl. A case's id is its path, and its input hash covers prompt.md and input/.
"""
import hashlib
import json
import pathlib
import re
import sys

import duckdb

HERE = pathlib.Path(__file__).resolve().parent
# An AWS error names the account and the person who signed in, and a CLI can echo either.
# Addresses at the domains reserved for examples are made up, so a case may use them.
PERSONAL = re.compile(r"[\w.+-]+@(?!([\w-]+\.)*example\.(com|net|org)\b)[\w-]+\.[\w.-]+|arn:aws[\w-]*:|\b\d{12}\b")


def lines(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").split("\n") if line] if path.exists() else []


def hash_files(*paths):
    digest = hashlib.sha256()
    for path in paths:
        for file in sorted(p for p in [path, *path.rglob("*")] if p.is_file()):
            digest.update(f"{file.relative_to(path.parent)}\0{file.stat().st_size}\0".encode() + file.read_bytes())
    return digest.hexdigest()


def hash_input(case):
    return hash_files(case / "prompt.md", case / "input")


def insert(db, table, row):
    columns = ", ".join(row)
    db.execute(f"INSERT INTO {table} ({columns}) VALUES ({', '.join('?' * len(row))})", list(row.values()))


def load_case(db, path):
    folder = path.parent
    case = json.loads(path.read_text(encoding="utf-8"))
    criteria = case.pop("criteria")
    case = {"id": f"{folder.parent.name}/{folder.name}", "skill": folder.parent.name, **case, "input_sha": hash_input(folder)}
    insert(db, "cases", case)
    for criterion in criteria:
        insert(db, "criteria", {"case_id": case["id"], **criterion})


def load_round(db, folder):
    frozen = dict(db.execute("SELECT id, input_sha FROM cases").fetchall())
    for run in lines(folder / "runs.jsonl"):
        if run["input_sha"] != frozen[run["case_id"]]:
            raise ValueError(f"{run['id']}: ran on another version of {run['case_id']}")
        tools = run.pop("tools")
        insert(db, "runs", {"round": folder.name, **run})
        for tool, calls in tools.items():
            insert(db, "tool_calls", {"run_id": run["id"], "tool": tool, "calls": calls})
    for verdict in lines(folder / "verdicts.jsonl"):
        insert(db, "verdicts", verdict)
    for spend in lines(folder / "judge_spend.jsonl"):
        insert(db, "judge_spend", {"round": folder.name, **spend})


def check_one_setup_per_arm(db):
    mixed = db.execute("""
        SELECT r.round, c.skill, r.harness, r.arm FROM runs r JOIN cases c ON c.id = r.case_id
        GROUP BY 1, 2, 3, 4
        HAVING COUNT(DISTINCT (r.model, r.effort, r.cli_version, r.image, r.skill_sha)) > 1""").fetchall()
    if mixed:
        raise ValueError(f"These arms mix models, versions or skill texts: {mixed}")


def check_nothing_personal(root):
    for path in sorted(p for folder in ("cases", "records") for p in (root / folder).rglob("*") if p.is_file()):
        found = PERSONAL.search(path.read_text(encoding="utf-8", errors="replace"))
        if found:
            raise ValueError(f"{path.relative_to(root)} holds an address or account at character {found.start()}")


def build(target, root=HERE):
    target, root = pathlib.Path(target), pathlib.Path(root)
    check_nothing_personal(root)
    target.unlink(missing_ok=True)
    db = duckdb.connect(str(target))
    try:
        db.execute((HERE / "schema.sql").read_text(encoding="utf-8"))
        for path in sorted(root.glob("cases/*/*/case.json")):
            load_case(db, path)
        for folder in sorted(root.glob("records/*")):
            load_round(db, folder)
        check_one_setup_per_arm(db)
    except BaseException:
        db.close()
        target.unlink()
        raise
    return db


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    for row in build(*sys.argv[1:]).execute("SELECT * FROM skill_effect ORDER BY ALL").fetchall():
        print(row)
