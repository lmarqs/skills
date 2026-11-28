# Skill Benchmark: agents-md-optimizer, iteration 3

**Date**: 2026-11-28 · **Evals**: 4–6 from `../evals/evals.json`, one run each, on copies of the committed fixture
`../evals/files/monorepo/` (a 462-word root `AGENTS.md` with seeded contradictions, vague lines, a file tree and topic
blocks; a root `CLAUDE.md` symlink; `packages/api/AGENTS.md`; and `packages/api/CLAUDE.md` holding only `@AGENTS.md`).

**Changes since iteration 2**: fixes from the final review: `evidence.md` claims corrected against their sources; kept
lines stay in the passed file they came from; missing, non-standard, symlinked and import-only paths handled;
contradiction losers become a deletion kind.

| Eval | With skill | Without skill |
|------|-----------|---------------|
| 4 propose-fixture-multi-file | 10/10: symlink processed once, import-only file kept, three contradictions asked, TypeScript, testing and Git topic files proposed with links, 14 deletions each with a kind, commands and boundaries kept, nothing written | 5/10: settled both contradictions itself, proposed no topic file, gave no deletion kinds, wrote and committed |
| 5 apply-fixture-multi-file | 6/6: root 462 → 182 words; no `npm install` or prototype exemption left; every link resolves; each TypeScript and testing rule found in exactly one file; cook section hash-identical; only passed files and three topic files written | not run |
| 6 missing-path | 3/3 | 2/3: wrote nothing, but drafted a plan for the root `AGENTS.md` instead |
| **Pass rate** | **19/19 (100%)** | **7/13 (54%)** |

Programmatic checks on eval 5: `wc -w`; `grep` for the losing rules; links resolved relative to each file; 14 rule
phrases each counted across all written files; cook section compared by hash; writes from `git status`.

## Analyst notes

- The fixture exercises the topic-file, nested-file, symlink and import-only paths that the private repositories in
  iterations 1–2 could not.
- Without the skill, the agent handles symlinks and generated sections well on its own; what the skill adds is asking
  before resolving contradictions, the approval gate, topic files and typed deletions.
