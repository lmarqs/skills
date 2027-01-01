#!/usr/bin/env python3
"""Build the benchmark database from the JSON records.

Usage: load.py <database> <data directory> [...]           everything, for private use
       load.py --public <database> <data directory> [...]  what the website may show

A data directory holds cases/<skill>/<case>/case.json and records/<round>/{runs,verdicts,judge_spend}.jsonl.
"""
import json
import pathlib
import re
import sys

import duckdb

HERE = pathlib.Path(__file__).resolve().parent
# An AWS error names the account and the person who signed in, and a CLI can echo either.
PERSONAL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+|arn:aws[\w-]*:|\b\d{12}\b")


def lines(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line] if path.exists() else []


def insert(db, table, row):
    columns = ", ".join(row)
    db.execute(f"INSERT INTO {table} ({columns}) VALUES ({', '.join('?' * len(row))})", list(row.values()))


def load_case(db, path, public):
    case = json.loads(path.read_text(encoding="utf-8"))
    criteria = case.pop("criteria")
    case.pop("source", None)
    insert(db, "cases", case)
    for criterion in criteria:
        hidden = public and case["visibility"] == "numbers"
        insert(db, "criteria", {"case_id": case["id"], **criterion, **({"text": None} if hidden else {})})


def load_round(db, folder, public):
    shown = dict(db.execute("SELECT id, visibility FROM cases").fetchall())
    frozen = dict(db.execute("SELECT id, input_sha FROM cases").fetchall())
    for run in lines(folder / "runs.jsonl"):
        if run["input_sha"] != frozen[run["case_id"]]:
            raise ValueError(f"{run['id']}: ran on another version of {run['case_id']}")
        tools = run.pop("tools")
        if public and shown[run["case_id"]] == "numbers":
            run["output"] = run["failure"] = None
        insert(db, "runs", {"round": folder.name, **run})
        for tool, calls in tools.items():
            insert(db, "tool_calls", {"run_id": run["id"], "tool": tool, "calls": calls})
    for verdict in lines(folder / "verdicts.jsonl"):
        if public and shown[verdict["case_id"]] == "numbers":
            verdict["evidence"] = None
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


def check_nothing_personal(db):
    tables = db.execute("SELECT table_name FROM duckdb_tables()").fetchall()
    for line in (str(row) for (table,) in tables for row in db.execute(f"SELECT * FROM {table}").fetchall()):
        found = PERSONAL.search(line)
        if found:
            raise ValueError(f"The public copy holds an address or account: {line[max(0, found.start() - 60):found.start()]}…")


def build(target, folders, public=False):
    target = pathlib.Path(target)
    target.unlink(missing_ok=True)
    db = duckdb.connect(str(target))
    try:
        db.execute((HERE / "schema.sql").read_text(encoding="utf-8"))
        roots = [pathlib.Path(folder) for folder in folders]
        for root in roots:
            for path in sorted(root.glob("cases/*/*/case.json")):
                load_case(db, path, public)
        for root in roots:
            for folder in sorted(root.glob("records/*")):
                load_round(db, folder, public)
        check_one_setup_per_arm(db)
        if public:
            check_nothing_personal(db)
    except BaseException:
        db.close()
        target.unlink()
        raise
    return db


if __name__ == "__main__":
    arguments = [a for a in sys.argv[1:] if a != "--public"]
    if len(arguments) < 2:
        sys.exit(__doc__)
    for row in build(arguments[0], arguments[1:], "--public" in sys.argv).execute("SELECT * FROM skill_effect ORDER BY ALL").fetchall():
        print(row)
