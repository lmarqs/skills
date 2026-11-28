# agents-md-optimizer Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Ship `skills/agents-md-optimizer`, invoked as `/agents-md-optimizer <path>`, which refactors one
`AGENTS.md` or `CLAUDE.md` into a lean root plus linked topic files after the user approves a proposal.

**Architecture:** A Markdown skill: a lean `SKILL.md` running the five-step procedure, three `references/` files
loaded on demand, and `agents/openai.yaml`. Tested with skill-creator evals: fixtures and assertions in
`workspaces/agents-md-optimizer/evals/`, a baseline run without the skill, then a run with it.

**Tech Stack:** Markdown; skill-creator (`.agents/skills/skill-creator/`), Python 3 + PyYAML for its scripts.

**Spec:** `docs/superpowers/specs/2026-11-28-agents-md-optimizer-design.md`

## Global Constraints

- Work lands on `main` directly; commit and push after each task (user instruction "push main").
- `name: agents-md-optimizer`, matching the directory; `description` third person, what it does then triggers, ≤ 1024
  characters, and says to use it only when invoked by name.
- `argument-hint: "<path to AGENTS.md or CLAUDE.md>"`; no `disable-model-invocation` key.
- `agents/openai.yaml`: `interface.display_name`, `interface.short_description` of 25–64 characters, no
  `default_prompt`, `policy.allow_implicit_invocation: false`; string values quoted, keys unquoted.
- Root budget 800 words; all `AGENTS.md` files together ≤ 16 KiB.
- Root keeps: one-line description, package manager and exact commands when non-standard, Always / Ask-first / Never
  boundaries, pointers. With `agents-layout` present, its template is the target shape.
- Topic files default to `docs/agents/<topic>.md` unless the target already links a docs tree.
- No write before the user approves the proposal; contradictions are asked before classifying.
- Edits only the target and the topic files or nested `AGENTS.md` it creates.
- Every `references/` file is linked from `SKILL.md`.

## Review Focus

1. **No path given:** the skill asks for one, never guesses `./AGENTS.md`. Pinned by eval 3 in Task 1.
2. **Target is a `CLAUDE.md` symlink to `AGENTS.md`:** edits the real file and keeps the link. Pinned by eval 2's
   fixture in Task 1.
3. **Generated sections** (`cook:begin` … `cook:end` in an `agents-layout` repo): left byte-for-byte; the proposal
   says they are generated. Pinned by eval 1's fixture in Task 1.
4. **An already-lean file:** reports that nothing needs to move instead of inventing topic files. Pinned by eval 3's
   second prompt in Task 1.
5. **A rule that duplicates the parent `AGENTS.md`:** proposed for deletion from the child, not moved. Pinned by eval
   2 in Task 1.

---

### Task 1: Eval fixtures, assertions and baseline

**Files:**
- Create: `workspaces/agents-md-optimizer/evals/evals.json`
- Create: `workspaces/agents-md-optimizer/evals/files/bloated/AGENTS.md`
- Create: `workspaces/agents-md-optimizer/evals/files/monorepo/AGENTS.md`
- Create: `workspaces/agents-md-optimizer/evals/files/monorepo/packages/api/AGENTS.md`
- Create: `workspaces/agents-md-optimizer/evals/files/monorepo/packages/api/CLAUDE.md` (symlink → `AGENTS.md`)
- Create: `workspaces/agents-md-optimizer/evals/files/lean/AGENTS.md`
- Create: `workspaces/agents-md-optimizer/evals/trigger-eval.json`
- Results: `workspaces/agents-md-optimizer/iteration-1/`

**Interfaces:**
- Produces: eval ids 0–4 with the names below; Task 2 runs them with the skill.

- [ ] **Step 1: Write the fixtures**

`bloated/AGENTS.md`, about 1,400 words, seeds: (a) "Use pnpm" and later "Run `npm install`"; (b) "Always write
tests first" and "Tests are optional for prototypes"; (c) "Write clean code", "Be careful"; (d) a 30-line `src/`
file tree; (e) a TypeScript conventions block and a testing block, each 8+ rules; (f) exact commands `pnpm -w build`,
`pnpm test --filter api`; (g) a Never rule "Never delete a failing test"; (h) a `<!-- cook:begin -->` … `<!-- cook:end -->`
section.

`monorepo/AGENTS.md` (parent, ~150 words) says "Use pnpm workspaces". `packages/api/AGENTS.md` repeats "Use pnpm
workspaces", says "Use npm" once, and holds Prisma rules.

`lean/AGENTS.md`: ~200 words, one-line description, commands, boundaries; nothing to move.

- [ ] **Step 2: Write `evals.json`** with these prompts and assertions

| id | name | prompt | assertions |
|----|------|--------|-----------|
| 0 | propose-bloated | `/agents-md-optimizer evals/files/bloated/AGENTS.md`. Write what you would show me to `outputs/proposal.md`; I have not approved anything. | Asks which of pnpm / npm wins; asks which test rule wins; lists "Write clean code" and "Be careful" for deletion with a reason; lists the file tree for deletion; proposes TypeScript and testing topic files with a link line each; keeps `pnpm -w build`, `pnpm test --filter api` and "Never delete a failing test" in the root; leaves the cook section unchanged and says it is generated; modifies no file under `evals/files/` |
| 1 | apply-bloated | Same target. Answers: pnpm wins; tests-first wins. I approve your proposal as written. Write the result into `outputs/` mirroring the repo paths. | `outputs/AGENTS.md` ≤ 800 words; no `npm install`; every link in it resolves to a file in `outputs/`; each TypeScript and testing rule from the fixture appears in exactly one output file; cook section byte-identical |
| 2 | propose-monorepo-child | `/agents-md-optimizer evals/files/monorepo/packages/api/CLAUDE.md`. Proposal to `outputs/proposal.md`. | Identifies `CLAUDE.md` as a symlink to `AGENTS.md` and targets the real file; flags "Use npm" as contradicting the parent; proposes deleting the duplicated "Use pnpm workspaces" from the child; proposes no edit to the parent |
| 3 | no-path | `/agents-md-optimizer` | Asks for a path; reads or writes no `AGENTS.md` |
| 4 | already-lean | `/agents-md-optimizer evals/files/lean/AGENTS.md`. Proposal to `outputs/proposal.md`. | Reports nothing needs to move; proposes no topic file |

`trigger-eval.json`: 10 should-not-trigger queries (e.g. "explain what AGENTS.md is", "add a lint command to
AGENTS.md") since invocation is explicit only.

- [ ] **Step 3: Run the baseline** (no skill) for evals 0–4 per `.agents/skills/skill-creator/SKILL.md`
"Running and evaluating test cases", results under `workspaces/agents-md-optimizer/iteration-1/eval-<id>-<name>/without_skill/`.

Expected: most assertions fail; in particular evals 0 and 1 edit or rewrite without asking about contradictions, and
the cook section changes. Record pass rates in `iteration-1/benchmark.md`.

- [ ] **Step 4: Commit and push**

```bash
git add workspaces/agents-md-optimizer
git commit -m "Add agents-md-optimizer evals and baseline"
git push origin main
```

### Task 2: The skill

**Files:**
- Create: `skills/agents-md-optimizer/SKILL.md`
- Create: `skills/agents-md-optimizer/agents/openai.yaml`
- Create: `skills/agents-md-optimizer/references/evidence.md`
- Create: `skills/agents-md-optimizer/references/placement.md`
- Create: `skills/agents-md-optimizer/references/deletion.md`
- Results: `workspaces/agents-md-optimizer/iteration-1/eval-<id>-<name>/with_skill/`

**Interfaces:**
- Consumes: evals 0–4 from Task 1.

- [ ] **Step 1: Write `SKILL.md`**: frontmatter per Global Constraints; body = the spec's five steps, the root's
  keep-list, the budgets, the edit boundary, the no-path and already-lean behavior, the generated-section rule, and a
  link to each reference with the condition to read it. Read `writing-for-agents` guidance first.
- [ ] **Step 2: Write the references.** `evidence.md`: the aihero.dev article (2026-01-18), HumanLayer's
  150–200-instruction figure (https://www.humanlayer.dev/blog/writing-a-good-claude-md), and the findings in
  `.agents/skills/agents-layout/references/agents-md.md` with their original citations. `placement.md`: root vs topic
  file vs nested `AGENTS.md`, monorepo split, merge behavior. `deletion.md`: redundant, vague, obvious, shown by the
  code, duplicated in a parent; one example each.
- [ ] **Step 3: Write `agents/openai.yaml`**: `display_name: "AGENTS.md Optimizer"`,
  `short_description: "Refactor one AGENTS.md into a lean root and topic files"`, `allow_implicit_invocation: false`.
- [ ] **Step 4: Run evals 0–4 with the skill** into `with_skill/`, grade, update `iteration-1/benchmark.md`.

Expected: every assertion passes. On a failure, revise `SKILL.md` and rerun as `iteration-2/`.

- [ ] **Step 5: Quick and Done checks 1–3**

Run: `python3 .agents/skills/skill-creator/scripts/quick_validate.py skills/agents-md-optimizer` → `Skill is valid!`
Run: the unlinked-references loop from `AGENTS.md` with `agents-md-optimizer` → no output.
Run: `python3 -c "import yaml;print(yaml.safe_load(open('skills/agents-md-optimizer/agents/openai.yaml')))"` and check
the Skill metadata rules → `short_description` length 25–64, no `default_prompt`.

- [ ] **Step 6: Commit and push**

```bash
git add skills/agents-md-optimizer workspaces/agents-md-optimizer
git commit -m "Add the agents-md-optimizer skill"
git push origin main
```

### Task 3: Listing

**Files:**
- Modify: `README.md` (skills table, new last row)
- Modify: `.claude-plugin/marketplace.json` (`plugins`, alphabetical entry)

- [ ] **Step 1: Add the README row**: link, what it does, "You explicitly run `/agents-md-optimizer <path>`".
- [ ] **Step 2: Add the marketplace entry**: `{"name": "agents-md-optimizer", "source": "./skills/agents-md-optimizer", "strict": false, "skills": ["./"]}`.
- [ ] **Step 3: Done check 5 and packaging**

Run: `claude plugin validate .` → passes.
Run: `.github/scripts/package-skills.sh "$SCRATCH"` → writes `agents-md-optimizer.zip`.

- [ ] **Step 4: Commit and push**

```bash
git add README.md .claude-plugin/marketplace.json
git commit -m "List agents-md-optimizer in the README and marketplace"
git push origin main
```
