# lmarqs/skills

[![skills.sh](https://skills.sh/b/lmarqs/skills)](https://skills.sh/lmarqs/skills)

A small, sharable collection of agent skills. [What each skill produces](https://lmarqs.github.io/skills/) shows
recorded runs of each one.

## Install

```bash
npx skills@latest add lmarqs/skills
```

For claude.ai, download a skill's zip from the
[`skills-latest` release](https://github.com/lmarqs/skills/releases/tag/skills-latest) and upload it in claude.ai's
skill settings. `scaffold` and `agents-md-optimizer` have no zip.

## Skills

| Skill | What it does | Triggers when… |
|-------|--------------|----------------|
| [`hexagonal-layout`](skills/hexagonal-layout/SKILL.md) | Keeps a system's business logic independent of its technology by reasoning about which way dependencies point. Three kinds of code — the reason it exists, its connections to the outside, and how it's run (core · adapters · run). Language- and framework-agnostic. | You scaffold a new system, place a feature/integration/entrypoint, review how an existing one is shaped, or write a layout ADR — or a dependency points the wrong way and you're unsure where something belongs ("where should this go", "scaffold it ports-and-adapters", "review against hexagonal principles", "which layer owns this"). |
| [`architecture-design`](skills/architecture-design/SKILL.md) | Acts as the architect rather than the scribe, then writes the document: challenges the framing, writes stakeholders as usage roles and goals as outcomes, keeps external constraints and prior decisions out of the requirements, gives every requirement a goal, a scenario or a derived metric, and a proof, sources every claim about the current state, embeds the diagrams, and leaves a document that reads without opening a single link. A pragmatic blend of RFC and ADR, recording *why* a technical choice was made: size the decision, contextualize, requirements, design, tradeoff analysis (options and the baseline scored against requirement IDs, each risk with impact·probability·mitigation·contingency), the decision with its consequences and confirmation, then conclude & communicate. Matches the request's language. | You're choosing between technical options or documenting a decision ("write an RFC", "design doc", "architecture decision", "ADR", "tradeoff analysis", "technical documentation of an implementation") — including the retrospective case of documenting an implementation after the fact. |
| [`sql-quality-check`](skills/sql-quality-check/SKILL.md) | Audits SQL quality systematically — catches performance smells in raw SQL, ORM-generated queries, schema decisions, or PR diffs, explains the database-level impact, gives a corrected version, and makes the tradeoff explicit. Generic: no project/domain/ORM/language config; raises context (transactional table? intentional scan? expected volume?) during analysis. | You write, review, or optimize a query or data-access code ("review this query", "why is this slow", "is this index right") — or you spot N+1, `SELECT *`, a cartesian/row explosion, a missing date filter, OFFSET pagination, `LIKE '%term%'`, `NOT IN` with nulls, an unindexed sort, or a long transaction. |
| [`sql-migration-guide`](skills/sql-migration-guide/SKILL.md) | Senior-engineer knowledge for changing a live SQL schema and its data without outages, broken rollbacks or silent data loss. Classifies each change on availability, compatibility and reversibility, stages breaking changes with Expand–Migrate–Contract, designs batched idempotent backfills, sequences DDL against rolling deploys, and names verification and recovery before deploy. PostgreSQL and MySQL mechanics in references. | You plan, write or review a migration (`ALTER TABLE`, add/drop/rename a column, `NOT NULL`, a new index or constraint, a backfill, a zero-downtime change) or ask "will this lock the table", "is this migration safe", "can we roll this back". |
| [`scaffold`](skills/scaffold/SKILL.md) | Scaffolds or audits a project's [mise](https://mise.jdx.dev) setup the house-standard way — a lean `mise.toml`, directory-namespaced `.mise/tasks/*` scripts (`tf:apply`, `node:setup`), a project "mise" house-rules skill, and command-skills for the few destructive tasks. Greenfield or brownfield (detect, report drift, fix on approval). Advisory: recommends the standard, explains the tradeoffs, lets you decide. | You set up a new project/repo, add or standardize a task runner, want build/test/lint/dev/deploy commands made consistent, say "add mise" or "set it up like our other repos", or bootstrap tooling for terraform, python, node, go, localstack, docker-compose, aws, or arduino/platformio. |
| [`clean-code-comments`](skills/clean-code-comments/SKILL.md) | Decides whether a code comment earns its place — writes the ones that do, removes the ones that don't. Built on the Clean Code premise that a comment is a small failure of expression: prefer saying it in code (better name, extracted function, named constant) and keep only comments code can't carry — intent, warnings, external constraints, legal, TODO, public-API docs. Language-agnostic; findings in English, code quoted verbatim. | You write, review, or clean up comments ("should I comment this", "review these comments", "are these comments useful") — or you spot a comment that just restates the code, commented-out code, a changelog/byline comment, noise, a banner, a `} // end` label, or a stale comment that no longer matches the code. |
| [`docs-layout`](skills/docs-layout/SKILL.md) | Teaches where a fact goes in `docs/` and why, so each fact sits on one page that people and agents share. Writes the map, `docs/README.md`, with the team in its own words, then writes and reviews pages by it: decisions, features, interfaces, standards, telemetry, runbooks, architecture and tenets. Reviews the whole tree for pages to join, split or move. Where the map and the skill differ, the map wins. | You record a decision, describe a feature or interface, write a runbook, add a glossary term, ask where a fact goes, review `docs/`, or adopt an existing docs tree. |
| [`writing-for-readers`](skills/writing-for-readers/SKILL.md) | Holds any text a person or agent will read to objective, reader-centered criteria, for writing and for reviewing. Declares the reader, what they know, their question and the scope first; puts the answer first; makes headings promise exactly what their bodies deliver; keeps each fact in one place so the text cannot contradict itself; resolves every pronoun and term; and keeps examples to their point. Grounded in reading research and style guides, each criterion with a test. | You write, rewrite or review a README, doc, spec, runbook, PR description, announcement or an agent's answer ("write the docs for X", "review this doc", "does this read well", "rewrite this for new hires", "this is confusing", "who is this for"). |
| [`agents-md-optimizer`](skills/agents-md-optimizer/SKILL.md) | Refactors the `AGENTS.md` or `CLAUDE.md` files you pass into lean roots plus linked topic files by progressive disclosure: asks which rule wins in each contradiction, keeps only what every task needs in the root (exact commands, Always / Ask-first / Never boundaries, pointers), moves domain and package rules out, and proposes deleting vague, obvious, redundant or file-tree content. Proposes every change before writing; leaves generated sections untouched. | You explicitly run `/agents-md-optimizer <path>...`. |

## Global configuration

`global/` holds the maintainer's personal, cross-project configuration. It lives outside
`skills/`, so the installer does not ship it.

- [`global/AGENTS.md`](global/AGENTS.md): agent instructions. Link it into an agent's
  global config:

  ```bash
  ln -s "$PWD/global/AGENTS.md" ~/.claude/CLAUDE.md
  ```

- [`global/ccstatusline-config.json`](global/ccstatusline-config.json): the
  [ccstatusline](https://github.com/sirmalloc/ccstatusline) status line layout. Pass it
  with `--config` in the `statusLine` command of `~/.claude/settings.json`, replacing
  `<repo>` with this clone's absolute path:

  ```json
  "statusLine": {
    "type": "command",
    "command": "ccstatusline --config <repo>/global/ccstatusline-config.json"
  }
  ```

## Adding a skill

Each skill includes `skills/<name>/SKILL.md` and `agents/openai.yaml` alongside it
for Codex's display name and short description. Optional
`references/` holds progressive-disclosure detail. For authoring and evals, use a
personal installation of [`skill-creator`](https://github.com/anthropics/skills).
The validator and packager used by CI live in `.github/scripts/`. See
[AGENTS.md](AGENTS.md) for the contributor guide.

## License

[MIT](LICENSE)
