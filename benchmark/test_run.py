import json
import pathlib
import tempfile
import unittest
from unittest import mock

import run
from load import lines

CLAUDE = [
    {"type": "system", "subtype": "init", "skills": ["case:demo"]},
    {"type": "assistant", "message": {"content": [{"type": "text", "text": "Reading."}]}},
    {"type": "assistant", "message": {"content": [{"type": "tool_use", "name": "Skill", "input": {"skill": "case:demo"}}]}},
    {"type": "assistant", "message": {"content": [{"type": "tool_use", "name": "Read", "input": {"file_path": "/work/a.md"}}]}},
    {"type": "result", "subtype": "success", "is_error": False, "result": "Done.", "num_turns": 3, "total_cost_usd": 0.12,
     "usage": {"input_tokens": 5, "cache_read_input_tokens": 100, "cache_creation_input_tokens": 50, "output_tokens": 20}},
]
CODEX = [
    {"type": "thread.started", "thread_id": "t"},
    {"type": "item.completed", "item": {"id": "1", "type": "reasoning", "text": "…"}},
    {"type": "item.completed", "item": {"id": "2", "type": "command_execution",
                                        "command": "cat /home/agent/.codex/skills/demo/SKILL.md"}},
    {"type": "item.completed", "item": {"id": "3", "type": "agent_message", "text": "Looking."}},
    {"type": "item.completed", "item": {"id": "4", "type": "agent_message", "text": "Done."}},
    {"type": "turn.completed", "usage": {"input_tokens": 1_000_000, "cached_input_tokens": 600_000,
                                         "cache_write_input_tokens": 200_000, "output_tokens": 100_000}},
]


def text(rows):
    return "not json\n" + "\n".join(map(json.dumps, rows))


class ReadTest(unittest.TestCase):
    def test_claude(self):
        found = run.read_claude(text(CLAUDE), "demo")
        self.assertEqual(("done", "Done.", {"Skill": 1, "Read": 1}, True), tuple(found[k] for k in ("outcome", "output", "tools", "skill_loaded")))
        self.assertEqual((5, 100, 50, 20, 0.12, False), tuple(found[k] for k in (
            "input_tokens", "cache_read_tokens", "cache_write_tokens", "output_tokens", "usd", "usd_estimated")))

    def test_claude_that_never_opened_the_skill(self):
        self.assertFalse(run.read_claude(text(CLAUDE[:2] + CLAUDE[3:]), "demo")["skill_loaded"])

    def test_claude_over_its_budget(self):
        over = {**CLAUDE[-1], "is_error": True, "subtype": "error_max_budget_usd", "result": None}
        self.assertEqual(("budget", "error_max_budget_usd", None), tuple(
            run.read_claude(text([*CLAUDE[:-1], over]), "demo")[k] for k in ("outcome", "failure", "output")))

    def test_codex_counts_new_input_apart_and_prices_it(self):
        found = run.read_codex(text(CODEX), "demo")
        self.assertEqual(("done", "Done.", {"command_execution": 1}, True), tuple(found[k] for k in ("outcome", "output", "tools", "skill_loaded")))
        self.assertEqual((200_000, 600_000, 200_000, 100_000, True), tuple(found[k] for k in (
            "input_tokens", "cache_read_tokens", "cache_write_tokens", "output_tokens", "usd_estimated")))
        self.assertAlmostEqual(0.4 + 0.06 + 0.5 + 1.0, found["usd"])

    def test_a_reply_may_hold_a_unicode_line_separator(self):
        odd = json.dumps({**CLAUDE[-1], "result": "a\u2028b"}, ensure_ascii=False)
        self.assertEqual("a\u2028b", run.read_claude(odd, None)["output"])
        with tempfile.TemporaryDirectory() as name:
            run.append(pathlib.Path(name) / "x.jsonl", {"output": "a\u2028b"})
            self.assertEqual([{"output": "a\u2028b"}], lines(pathlib.Path(name) / "x.jsonl"))

    def test_codex_failure(self):
        failed = [{"type": "turn.failed", "error": {"message": "401"}}]
        self.assertEqual(("failed", "401"), tuple(run.read_codex(text(failed), None)[k] for k in ("outcome", "failure")))

    def test_changes_are_paths_of_the_case(self):
        with tempfile.TemporaryDirectory() as name:
            folder = pathlib.Path(name)
            for side, body in (("before", "old\n"), ("work", "new\n")):
                (folder / side).mkdir()
                (folder / side / "a.md").write_text(body)
            diff = run.changes(folder / "before", folder / "work")
            self.assertIn("--- a/a.md\n+++ b/a.md\n", diff)
            (folder / "work/a.md").write_text("old\n")
            self.assertIsNone(run.changes(folder / "before", folder / "work"))


class RoundTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = pathlib.Path(folder.name)
        case = self.root / "cases/clean-code-comments/one"
        case.mkdir(parents=True)
        (case / "case.json").write_text("{}")
        (case / "prompt.md").write_text("Review it.")
        for patch in (mock.patch.object(run, "HERE", self.root), mock.patch("builtins.print")):
            patch.start()
            self.addCleanup(patch.stop)
        self.folder = self.root / "records/r1"
        self.asked = []

    def answer(self, usd=0.5):
        def one(job, keys):
            self.asked.append(job["id"])
            return {"id": job["id"], "outcome": "done", "wall_ms": 1, "usd": usd}
        return one

    def go(self, budget, answer=None):
        return run.run_round(run.plan("r1", "*", 3, "image"), self.folder, budget, answer or self.answer(), dict)

    def test_plan_is_three_with_the_skill_and_one_control_per_model(self):
        jobs = run.plan("r1", "*", 3, "image")
        self.assertEqual({("claude", "skill"): 3, ("claude", "control"): 1, ("codex", "skill"): 3, ("codex", "control"): 1},
                         {key: sum((j["harness"], j["arm"]) == key for j in jobs) for key in {(j["harness"], j["arm"]) for j in jobs}})
        for job in jobs:
            self.assertEqual(job["arm"] == "skill", "clean-code-comments" in job["prompt"])
            self.assertTrue(job["prompt"].endswith("Review it."))
            self.assertEqual(job["arm"] == "skill", job["skill_sha"] is not None)

    def test_a_round_resumes_without_repeating_a_run(self):
        self.assertTrue(self.go(100))
        self.assertTrue(self.go(100))
        self.assertEqual(8, len(self.asked))
        self.assertEqual(8, len(lines(self.folder / "runs.jsonl")))

    def test_stops_before_the_budget_could_be_passed(self):
        self.assertFalse(self.go(run.RESERVE + 1.2))
        known = sum(row["usd"] for row in lines(self.folder / "runs.jsonl"))
        self.assertLessEqual(known, run.RESERVE + 1.2)
        self.assertLess(len(self.asked), 8)

    def test_an_unknown_cost_keeps_its_reserve(self):
        self.go(run.RESERVE * 2, self.answer(None))
        self.assertEqual(run.RESERVE * 2, run.spent(self.folder))

    def test_a_refusal_stops_the_round_and_records_nothing(self):
        def refuse(job, keys):
            self.asked.append(job["id"])
            raise run.Refused("403")
        self.assertFalse(self.go(100, refuse))
        self.assertLessEqual(len(self.asked), run.WORKERS)
        self.assertEqual([], lines(self.folder / "runs.jsonl"))
        self.assertEqual(0, run.spent(self.folder))


if __name__ == "__main__":
    unittest.main()
