"""Checks that the docs-layout skill holds together: python3 -m unittest discover -s workspaces/docs-layout"""
import re
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILL = HERE.parents[1] / "skills" / "docs-layout"
REFERENCES = SKILL / "references"
KINDS = ["adr", "api", "architecture", "features", "observability", "philosophy", "runbooks", "standards"]
OTHERS = ["adopt", "glossary", "map", "tree"]


def read(path):
    return path.read_text(encoding="utf-8")


def words(path):
    return len(read(path).split())


class DocsLayout(unittest.TestCase):
    def assert_holds(self, name, text, parts):
        for part in parts:
            self.assertIn(part, text, f"{name} lacks {part}")

    def test_references_are_the_kinds_and_the_known_others(self):
        self.assertEqual(sorted(KINDS + OTHERS), sorted(file.stem for file in REFERENCES.iterdir()))

    def test_links_reach_only_files_the_skill_ships(self):
        for page in [SKILL / "SKILL.md", *REFERENCES.glob("*.md")]:
            prose = re.sub(r"^```.*?^```", "", read(page), flags=re.M | re.S)
            prose = re.sub(r"`[^`\n]*`", "", prose)
            for target in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", prose):
                reached = (page.parent / target).resolve()
                self.assertTrue(reached.is_relative_to(SKILL) and reached.exists(), f"{page.name} links {target}")

    def test_principles_live_outside_the_skill(self):
        self.assert_holds("principles.md", read(HERE / "principles.md"), [
            "## A fact carries its story",
            "## One owner per fact",
            "## The kind is the question a reader brings",
            "## Teach by criteria and one example",
            "## The team owns its map",
            "## Shape follows the readers",
            "## A page never holds a placeholder",
            "## Choices",
            "| Choice | Reason | Source |",
        ])
        self.assertFalse((SKILL / "principles.md").exists())
        self.assertFalse((REFERENCES / "design.md").exists())

    def test_skill_names_every_argument_and_keeps_its_rules(self):
        text = read(SKILL / "SKILL.md")
        arguments = ["map", "<kind> [title]", "term <term>", "review", "review --fix", "review tree", "adopt"]
        self.assert_holds("SKILL.md", text, [f"| `{argument}` |" for argument in arguments])
        self.assert_holds("SKILL.md", text, [
            "the map wins",
            "never holds a placeholder",
            "edited for its facts",
            "no kind fits",
            "changed no fact",
            "front matter",
            "**Intent**",
            "**Facts**",
            "the code closed",
            "a reader who did not write it",
            "entry points are listed once",
        ])
        self.assert_holds("SKILL.md", text, [f"references/{name}.md" for name in KINDS + OTHERS])
        self.assertLess(len(text.splitlines()), 500)
        self.assertNotIn("[[fill", text)
        self.assertFalse((SKILL / "templates").exists())

    def test_each_kind_teaches_by_criteria_and_one_example(self):
        for kind in KINDS:
            with self.subTest(kind=kind):
                text = read(REFERENCES / f"{kind}.md")
                self.assert_holds(kind, text, ["Diátaxis type", "A fact belongs here when", "What makes a good",
                                               "## Example", "one good page, not the page"])
                self.assertRegex(text, r"[Bb]y default (it )?opens")
                self.assertNotIn("[[fill", text)
                self.assertNotRegex(text, r"(?m)^- (Gives|Names|Lists|Describes|Shows), in `[A-Z]")
        self.assertIn("## Entry points\n\n- ", read(REFERENCES / "features.md"))
        self.assert_holds("map.md", read(REFERENCES / "map.md"), [
            "**opening**", "one owner", "## Front matter", "## Misfilings", "## A new kind", "what happened"])

    def test_examples_open_with_distinct_front_matter(self):
        verbs = []
        for name in KINDS + ["glossary"]:
            with self.subTest(name=name):
                text = read(REFERENCES / f"{name}.md")
                front = re.search(
                    r"```markdown\n---\ndescription: (\S.*)\naudience: (\S.*)\n(keywords: \S.*\n)?---\n# ", text)
                self.assertIsNotNone(front, "the example opens without its front matter")
                self.assertLessEqual(len(front[1]), 160)
                self.assertLessEqual(len(front[2]), 100)
                self.assertNotIn("For whoever", text, "the example tells its reader in the body")
                verbs.append(front[1].split()[0])
        self.assertEqual(len(verbs), len(set(verbs)), "two example descriptions open with the same verb")

    def test_tree_review_keeps_its_rules(self):
        text = read(REFERENCES / "tree.md")
        self.assert_holds("tree.md", text, [
            "offer `adopt` and stop",
            "at least two of them",
            "## One review",
            "**Facts without a home.**",
            "**Defects by origin.**",
        ])
        changes = ["Join", "Split", "Group", "Move", "Add", "Retire"]
        self.assert_holds("tree.md", text, [f"| {change} |" for change in changes])

    def test_word_budgets(self):
        # tree.md is read only for its own command, so it has a budget of its own.
        tree = REFERENCES / "tree.md"
        rest = [SKILL / "SKILL.md", *(file for file in REFERENCES.glob("*.md") if file != tree)]
        self.assertLess(sum(words(file) for file in rest), 3600)
        self.assertLess(words(tree), 560)


if __name__ == "__main__":
    unittest.main()
