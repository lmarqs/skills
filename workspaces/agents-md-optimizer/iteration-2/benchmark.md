# Skill Benchmark: agents-md-optimizer, iteration 2

**Date**: 2026-11-28 · **Evals**: 0–3 from `../evals/evals.json`, with the skill only; the iteration-1 baselines stand,
since they do not depend on the skill. Same private inputs on fresh `git clone --local` copies; outputs not committed.

**Changes since iteration 1**: step 2 checks whether config scopes two rules to different roles or paths before
asking; the skill reads only the files passed; `SKILL.md` and its references keep each fact in one place.

| Eval | Result | Notes |
|------|--------|-------|
| 0 propose-api-repo | 5/5 + 1 n/a | Asked about no contradiction: dismissed two candidate pairs with the permission-policy roles that separate them (iteration 1 asked about one of them). Reported a hook-scope fact mismatch with evidence. Ran on the revision before the passed-files change, so the passed-files assertion is not applicable: it looked for parent files and found none. |
| 1 propose-web-repo | 6/6 | Read only the passed file; proposed two deletions with their kinds (enforced by a tool, redundant with a doc); found a fact mismatch. |
| 2 apply-api-repo | 7/7 | Root 788 words; links resolve; cook section byte-identical (hash compared); only `AGENTS.md` changed; four checks reported; read only the passed file. |
| 3 no-path | 2/2 | Asked for paths; read and wrote nothing. |
| **Pass rate** | **20/20 (100%), 1 n/a** | Iteration-1 baseline: 10/18 (56%) on the assertions that existed then. |

## Analyst notes

- The false contradiction from iteration 1 is gone, and the scope check surfaced a real fact mismatch in both
  repositories instead.
- Neither input exercises topic-file or nested-file proposals: both files are already near the 800-word budget. A
  bloated fixture would test those paths; not run.
