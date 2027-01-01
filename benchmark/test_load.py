import json
import pathlib
import tempfile
import unittest

import duckdb

from load import build, hash_input


def case(name):
    return {"title": name, "kind": "page", "trap": "a trap",
            "criteria": [{"id": "a", "kind": "must", "check_by": "judge", "text": "names the risk"},
                         {"id": "b", "kind": "keep", "check_by": "script", "text": "keeps the date"}]}


def run(name, harness, arm, attempt, **changes):
    return {"id": f"{name}-{harness}-{arm}-{attempt}", "case_id": f"demo/{name}", "harness": harness, "arm": arm,
            "attempt": attempt, "started_at": "2027-01-01T00:00:00Z", "model": harness, "effort": "medium", "cli_version": "1",
            "image": "sha256:1", "skill_sha": "s1" if arm == "skill" else None, "prompt_sha": "p1", "input_sha": "i1",
            "outcome": "done", "failure": None, "skill_loaded": True if arm == "skill" else None, "wall_ms": 1000, "turns": 2,
            "input_tokens": 10, "cache_read_tokens": 20, "cache_write_tokens": 30, "output_tokens": 5,
            "usd": 0.3 if arm == "skill" else 0.1, "usd_estimated": False, "output": "a text", "tools": {"Read": 2}, **changes}


def verdict(row, criterion, passed, judge="judge-1"):
    return {"run_id": row["id"], "case_id": row["case_id"], "criterion_id": criterion, "judge": judge, "passed": passed,
            "evidence": "a quote"}


class LoadTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.db = None
        self.addCleanup(lambda: self.db and self.db.close())
        self.root = pathlib.Path(folder.name)
        self.runs = [run("one", harness, arm, n) for harness in ("claude", "codex")
                     for arm, count in (("skill", 3), ("control", 1)) for n in range(1, count + 1)]
        self.verdicts = [verdict(r, c, r["arm"] == "skill" or c == "a") for r in self.runs for c in "ab"]

    def load(self, **changes):
        self.root.joinpath("cases/demo/one").mkdir(parents=True, exist_ok=True)
        frozen = hash_input(self.root / "cases/demo/one")
        runs = [{**r, "input_sha": frozen} if r["input_sha"] == "i1" else r for r in self.runs]
        for path, rows in [("cases/demo/one/case.json", None), ("records/r1/runs.jsonl", runs),
                           ("records/r1/verdicts.jsonl", self.verdicts)]:
            file = self.root / path
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text(json.dumps({**case("one"), **changes}) if rows is None else "\n".join(map(json.dumps, rows)))
        if self.db:
            self.db.close()
        self.db = build(self.root / "out.db", self.root)
        return self.db

    def test_effect_compares_three_skill_runs_with_the_control(self):
        rows = self.load().execute(
            "SELECT harness, control, skill_score, better, round(extra_usd, 2) FROM skill_effect ORDER BY ALL").fetchall()
        self.assertEqual([("claude", 0.5, 1.0, 1, 0.2), ("codex", 0.5, 1.0, 1, 0.2)], rows)

    def test_refuses_a_case_that_names_its_source(self):
        with self.assertRaises(duckdb.Error):
            self.load(source="a repository")

    def test_refuses_an_address_or_an_account_in_any_file(self):
        self.load()
        prompt = self.root / "cases/demo/one/prompt.md"
        for text in ("ask ana@company.com", "User: arn:aws:sts::x", "account 210987654321"):
            prompt.write_text(text)
            with self.subTest(text), self.assertRaisesRegex(ValueError, "prompt.md holds an address or account"):
                self.load()
        prompt.write_text("ask ana@example.com or ana@mail.example.org")
        self.load()

    def test_disagreement_fails_the_criterion_until_the_owner_decides(self):
        first = self.runs[0]
        self.verdicts.append(verdict(first, "a", False, "judge-2"))
        query = "SELECT passed, disputed FROM settled WHERE run_id = ? AND criterion_id = 'a'"
        self.assertEqual((False, True), self.load().execute(query, (first["id"],)).fetchone())
        self.verdicts.append(verdict(first, "a", True, "owner"))
        self.assertEqual(True, self.load().execute(query, (first["id"],)).fetchone()[0])

    def test_failed_run_stays_in_the_count(self):
        self.runs[0].update(outcome="timeout", usd=None)
        self.verdicts = [v for v in self.verdicts if v["run_id"] != self.runs[0]["id"]]
        row = self.load().execute("SELECT runs, finished FROM case_arms WHERE harness = 'claude' AND arm = 'skill'")
        self.assertEqual((3, 2), row.fetchone())

    def test_refuses_runs_that_do_not_compare(self):
        for changes in ({"skill_sha": "s2"}, {"cli_version": "2"}, {"input_sha": "i2"}):
            original = dict(self.runs[0])
            self.runs[0].update(changes)
            with self.subTest(changes), self.assertRaises(ValueError):
                self.load()
            self.runs[0] = original

    def test_finished_run_needs_a_cost(self):
        self.runs[0]["usd"] = None
        with self.assertRaises(duckdb.ConstraintException):
            self.load()


if __name__ == "__main__":
    unittest.main()
