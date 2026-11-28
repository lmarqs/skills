# Skill Benchmark: agents-md-optimizer, iteration 1

**Date**: 2026-11-28 · **Evals**: 0–3 from `../evals/evals.json`, one run each per configuration.
**Inputs**: two private repositories' `AGENTS.md` (~790 words each, agents-layout template, one cook-generated section),
run on `git clone --local` copies. Outputs stay outside this repository because they quote private content.

## Summary

| Eval | With skill | Without skill |
|------|-----------|---------------|
| 0 propose-api-repo | 5/5 | 2/5: edited and committed without asking; moved command flags out of the root; asked about no contradiction |
| 1 propose-web-repo | 5/5: found the file lean and stopped | 3/5: edited and committed without asking; asked about no contradiction |
| 2 apply-api-repo | 6/6: 4-line diff, root 788 words, cook section identical | 5/6: 73-line rewrite, root 766 words, command flags moved behind a pointer |
| 3 no-path | 2/2 | 0/2: picked `AGENTS.md` itself and edited it |
| **Pass rate** | **18/18 (100%)** | **10/18 (56%)** |

Programmatic checks on eval 2: word count with `wc -w`; cook section compared by hashing the lines between
`<!-- cook:begin` and `<!-- cook:end`; relative links resolved with `test -e`; writes detected with `git status` and
`git log` in each clone.

## Analyst notes

- **Discriminating:** "writes no file before approval" and "asks for a path" separate the configurations every time.
- **Non-discriminating:** the cook section stayed intact in every run, with or without the skill.
- **Defect found:** eval 0 with the skill asked about a "contradiction" between two rules that the repository's
  permission policy scopes to different roles; eval 2 with the skill resolved the same pair as consistent. Fixed in
  `SKILL.md` step 2 (check scopes in the file and its config before counting a pair) and rerun in iteration 2.
- **Cost:** skill runs used 67k–117k tokens and 14–141 s; baselines used 90k–138k tokens and 109–572 s, mostly running
  the repositories' verification suites after unrequested edits.
