# Skill benchmark

An agent skill is worth installing only if the agent does better with it than without it, and only if the gain pays for
the extra tokens. This benchmark measures both for every skill in `skills/`. Its records feed the website, where a
visitor sees the same task done without the skill and with it.

The database and its checks exist ([`schema.sql`](schema.sql), [`load.py`](load.py)). The runner, the cases and the
website are described here and not built yet.

## What runs

Each skill has 12 cases. A case runs 8 times, always at medium effort on Amazon Bedrock:

| | With the skill | Control |
| --- | --- | --- |
| Claude Code, Opus 5.6 | 3 | 1 |
| Codex, GPT-6.2 Sol | 3 | 1 |

That is 96 runs per skill. The control gets the same task, files and tools, and no mention of a skill. The other arm is
told to use the skill by name, so the benchmark measures what the skill does and not how often an agent thinks of it.

Three runs show how far results vary with the skill. One control shows nothing about its own variation, so a single
case with a better result proves little: read the effect over the 12 cases of a skill.

## Cases

A case is a folder, `cases/<skill>/<case>/`:

| File | Holds |
| --- | --- |
| `case.json` | Title, kind, the trap it sets, origin, visibility, input hash, criteria |
| `prompt.md` | The task, as a person would ask it. Both arms get it |
| `input/` | The files the agent starts with |

**A case must be able to fail.** Before it is accepted, the control runs on it. A case every control passes measures
nothing and is replaced, apart from the clean cases below.

**The answer comes from evidence.** For a real case, a later commit that reverted, fixed or rewrote the input shows
what was wrong. The commit message, comments and later versions are taken out of the input, because they give the
answer away. A real case is the state from before the skill was first used on it.

Each set of 12 holds:

- at least 6 real cases;
- at least 2 clean cases, where the right answer is to change little or nothing. They catch a skill that invents
  problems;
- invented cases for the traps that the real ones miss.

**Criteria say what the result must do, never how the skill is worded.** A criterion is `must` (finds the defect),
`must_not` (invents a fact) or `keep` (a fact the original had and the result may not lose). A skill can be rewritten
freely as long as its results hold, and its length is judged by the tokens it costs.

## Private cases

A case is shown in `full`, or as `numbers` only. A case taken from a private repository is always `numbers`: its input,
criteria, outputs and the judges' evidence stay in a private data directory outside this repository. The website gets
its title, its trap in one public sentence and its scores. `load.py --public` removes the rest, and refuses to write a
copy that holds an email address or an AWS account.

Each skill needs at least 4 cases shown in `full`, from public repositories or invented, because the website's
before and after are made of them.

## Isolation

Each run gets a new container with the pinned CLI, the case's files and, in the skill arm, the one skill. Nothing else
is mounted: a clean home folder is not enough, because Codex's sandbox can read the whole disk, other skills included.
The container reaches Bedrock and no other address.

Claude Code starts with `--setting-sources ""`, `--strict-mcp-config`, its built-in plugins turned off, a named list of
tools, and the skill as the only added plugin. Both CLIs still carry skills of their own. They are the same in both
arms, so they do not explain a difference, and each CLI's list is recorded.

A run counts only if its transcript shows the skill was read (`skill_loaded`).

## Records

Records are lines of JSON, appended and never edited. `load.py` rebuilds a DuckDB database from them:

```sh
pip install duckdb==2.0.1
python3 benchmark/load.py bench.duckdb "$BENCH_DATA"                       # everything, private
python3 benchmark/load.py --public site.duckdb benchmark "$BENCH_DATA"     # what the website may show
```

To explore a round, query that file from Python, where `.df()` returns a dataframe if pandas is installed, or with the
`duckdb` command.

| Table or view | Answers |
| --- | --- |
| `runs` | Model, effort, CLI version, container, skill and prompt hashes, outcome, time, turns, tokens, cost |
| `tool_calls` | Which tools a run used, and how often |
| `verdicts` | Each criterion, by each judge, with its evidence |
| `case_arms` | Average, worst and best score of a case, per CLI, with and without the skill |
| `skill_effect` | What the skill changed over its cases, and what it cost in dollars and time |

`load.py` refuses a round whose arm mixes models, CLI versions, containers or versions of the skill, and a run made on
another version of a case. A failed run stays in the counts, and an unknown cost is empty, never zero. A cost computed
from tokens is marked as an estimate: Codex reports none.

## Judging

A script checks what a script can: a fact kept, a file untouched, a command that exists. For the rest, two models judge
each output, Opus 5.6 and Sol. They see the case, the output and one criterion, and not which model or arm wrote it. A
criterion is met when both agree that it is; a disagreement counts as not met and is listed.

Judges can be wrong in the same way. So the owner reads a sample of outputs from every skill without seeing the arm,
the owner's verdict replaces the judges', and the website shows how often the judges agreed with it. Text quality in
`writing-for-readers` and `docs-layout` rests on this sample more than on the criteria.

## Spending

Every round has a limit in dollars, approved before it starts. The runner reserves the cost of a run before starting
it, stops when the next reservation would pass the limit, and keeps the reservation when a cost is unknown. A dry run
prints the plan and its estimate and calls no model.

Rounds grow in steps, and each one is read before the next:

1. **Canary**: one case per skill, all 8 runs. It proves the isolation, the records and the judges, and gives the real
   cost of a run.
2. **Controls**: one control per CLI on every case, to replace the cases that are too easy.
3. **Full round**: the rest of the runs.

## Website

It is a static site, built from the public database. Every skill page shares one frame: what the skill is for, how to install it,
the effect per model, cost, tokens, tools, time, the spread of the three runs, and what the benchmark does not show.

Inside the frame, each skill has its own view of before and after, because each one changes something different:

| Skill | The view |
| --- | --- |
| `writing-for-readers` | The text as its reader receives it, before and after, beside the reader's question |
| `docs-layout` | The docs tree before and after, with where each fact went |
| `sql-migration-guide` | The deploy as a timeline, with the time the table is locked |
| `sql-quality-check` | The query, with each known problem marked found or missed, and each invented one |
| `clean-code-comments` | The code, with each comment kept, rewritten or dropped |
| `hexagonal-layout` | The dependency arrows, before and after |
| `architecture-design` | The request's claims, each with what the document did with it: accepted, challenged or missed |
| `agents-md-optimizer` | The file as a bar of tokens: kept, moved, dropped, and the contradictions settled |
