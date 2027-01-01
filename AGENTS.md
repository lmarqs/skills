# lmarqs/skills

A sharable collection of agent skills. Only `skills/**` ships to consumers; the [README](README.md) lists the
skills and installation command.

Stack: Markdown skills; Python 3 with PyYAML for the packaging scripts; Cook 17.0.0, pinned in `mise.toml`,
for the agent layout.

## Quick reference

- Install or add a dependency: `mise install`; `pip install pyyaml` (unverified); add a tool with
  `mise use <tool>@<version>`
- Build: `.github/scripts/package-skills.sh [dir]` writes one claude.ai upload zip per skill, `scaffold` and
  `agents-md-optimizer` excluded;
  CI runs it on pull requests and publishes the zips to the `skills-latest` release on `main`.
- Website: `.github/scripts/showcase_record.py <skill>` runs each case in `workspaces/<skill>/showcase/cases/` three
  times in isolated workers and writes `showcase/runs/`; `.github/scripts/showcase_build.py _site` builds the site
  from the records, and CI publishes it with GitHub Pages on `main`.
- Run, lint, format, generate code, local services: none
- Quick check: run `python3 .github/scripts/quick_validate.py skills/<name>` for each touched
  skill before moving on.
- Done check: all applicable checks pass, subject to the documented validator exception under Gotchas:
  1. The Quick check, which also caps `description` at 1024 characters.
  2. Every `references/` file linked from its body, printing nothing:
     `sh -c 'for f in skills/$0/references/*.md; do [ -e "$f" ] && ! grep -q "references/${f##*/}" "skills/$0/SKILL.md" && echo "unlinked $f"; done; true' <name>`
  3. Parse each touched skill's `agents/openai.yaml` with PyYAML and verify every rule under Skill metadata.
  4. When `AGENTS.md`, `.agents/` or `.gitignore` changed: run the layout check from the personally installed
     `agents-layout` skill at the repository root, then `cook check`.
  5. When `.claude-plugin/` or a skill directory changed: `claude plugin validate .`, which CI also runs.
  6. When `skills/docs-layout` or its workspace changed: `python3 -m unittest discover -s workspaces/docs-layout`,
     which CI also runs. The reasons behind that skill are in `workspaces/docs-layout/principles.md`; change a
     principle there first.

## Boundaries

**Always**

- Report each check's result, or that it did not run.
- Update this file in the change that alters a command, path or rule it names.
- Keep this file under 800 words, with at most five Gotchas, each a trap any task can hit; past 1,200 words, move a
  section into a skill or memory file before adding. All `AGENTS.md` files together stay under 16 KiB.
- List a new skill in the README's skills table.
- Change generated files by cooking their recipe: `cook.lock`, `.agents/adapters/`,
  `.agents/runs/`, and the `cook:begin` sections of `.gitignore` and this file.
- Fix the cause when a check fails; the check stays as strict as it was.

**Never** commit secrets or credentials, or put personal data in logs, fixtures or commits.

**Stop and ask** before large edits or a non-trivial change without an approved plan, and when a check fails again
after a fix, a command is refused, or a decision is left open.

Enforced by `.agents/permission/policy.yaml`. A refusal is the rule working.

## Where things go

- New code: one skill per `skills/<name>/`, its trigger metadata in `SKILL.md` frontmatter, a lean body, and depth
  such as tables and examples in `skills/<name>/references/*.md`.
- The maintainer's global instructions: `global/AGENTS.md`.
- Tests: evals and benchmarks per skill in `workspaces/<name>/`, such as `workspaces/sql-migration-guide/iteration-1/`.
- Decisions and domain rules: the skill's own `references/`.
- A procedure an agent repeats: a skill in `.agents/skills/`.
- A trap in one area: `.agents/memory/`, listed under Deep dive.

## Rules

- A behavior change ships with a test; a bug fix with one that failed before the fix.
- Comments record only reasons the code cannot show.
- Change only what the task needs, matching the surrounding code.
- Commits: one change per commit with an imperative subject; work reaches `main` through a pull request or a push.

## Skill metadata

- `SKILL.md`: `name` is kebab-case and matches its directory. `description` is third person: what it does, then
  trigger conditions and user synonyms. See `skills/sql-migration-guide/SKILL.md` for an example.
- Every shipped skill includes `skills/<name>/agents/openai.yaml`. Its `interface` contains `display_name` and
  `short_description` (25–64 characters); omit `default_prompt`. Quote string values, leave keys unquoted, and
  keep metadata aligned with `SKILL.md`. Add icons, colors, or tool dependencies only when supplied.
- Explicit-invocation-only skills set `policy.allow_implicit_invocation: false` in that YAML file.

## Gotchas

- `quick_validate.py` rejects `skills/scaffold` and `skills/agents-md-optimizer` for their `disable-model-invocation`
  frontmatter key, a key Claude Code reads, and packaging skips them; judge every other skill by its own result.
- skill-creator writes eval scratch to `skills/<name>-workspace/`, which `.gitignore` keeps out of the shipped
  `skills/**`; keep eval results in `workspaces/<name>/`.

## Deep dive (read on demand)

- When authoring skills, running evals, or tuning descriptions, use the personally installed `skill-creator` skill.
- When changing agent instructions, permissions, or harness links, use the personally installed `agents-layout` skill.
<!-- cook:begin io.github.lmarqs.cookbook:git#worktrees/worktrees -->
<!-- io.github.lmarqs.cookbook:git#worktrees --instructions=AGENTS.md -->
- Worktrees: branch `<branch>` is checked out at `.worktrees/<branch>`; `.worktrees/README.md` says how to
  create one ready to run and remove it.
<!-- cook:end io.github.lmarqs.cookbook:git#worktrees/worktrees -->
