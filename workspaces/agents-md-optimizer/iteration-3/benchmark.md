# Skill Benchmark: agents-md-optimizer

**Model**: claude-opus-5-5 (subagents)
**Date**: 2026-11-28T14:45:40Z
**Evals**: 4, 5, 6 (1 run each per configuration) on the committed fixture `../evals/files/monorepo/`

## Summary

| Metric | With Skill | Without Skill | Delta |
|--------|------------|---------------|-------|
| Pass Rate | 100% ± 0% | 79% ± 18% | +0.21 |
| Time | 118.2s ± 118.2s | 48.0s ± 24.7s | +70.2s |
| Tokens | 78270 ± 9158 | 71073 ± 3811 | +7197 |
## Analyst notes

- **Discriminating:** asking before settling every contradiction, typing each deletion, keeping commands verbatim, and
  keeping every rule exactly once on apply. The baseline dropped two TypeScript rules and duplicated `pnpm db:test`.
- **Non-discriminating:** the missing-path eval and the cook-section check pass in both configurations.
- **Baseline variance:** an earlier run of the same evals (commit `eadc897`) scored the baseline 7/13: it applied and
  committed without asking. In this run it proposed first, citing the maintainer's global instructions, so the gap on
  the approval gate depends on the environment's own rules.
- **Cost:** the skill spends more time on the multi-file proposal (247 s against 69 s) for typed deletions and three
  topic files.
