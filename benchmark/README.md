# Skill benchmark

An agent skill is worth installing only if the agent does better with it than without it, and only if the gain pays for
the extra tokens. This benchmark measures both for every skill in `skills/`. Its records feed the website, where a
visitor sees the same task done without the skill and with it.

The runner ([`run.py`](run.py)) and the database ([`schema.sql`](schema.sql), [`load.py`](load.py)) exist. The judges and
the website are described here and not built yet.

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
| `case.json` | Title, kind, the trap it sets, criteria |
| `prompt.md` | The task, as a person would ask it. Both arms get it |
| `input/` | The files the agent starts with |

**A case must be able to fail.** Before it is accepted, the control runs on it. A case every control passes measures
nothing and is replaced, apart from the clean cases below.

**The right answer is known before the runs.** The criteria are written and frozen with the case. Commit messages and
comments that give the answer away are taken out of the input.

At least 2 of the 12 are clean cases, where the right answer is to change little or nothing. They catch a skill that
invents problems.

**Criteria say what the result must do, never how the skill is worded.** A criterion is `must` (finds the defect),
`must_not` (invents a fact) or `keep` (a fact the original had and the result may not lose). A skill can be rewritten
freely as long as its results hold, and its length is judged by the tokens it costs.

## Anonymizing

This repository is public, so a case is anonymized before it enters it. People, companies, products, hosts, identifiers
and real figures are replaced, and the text is changed enough that a search does not lead to a source. Whoever prepares
a case keeps the notes on where the idea came from elsewhere.

Anonymizing can remove the very thing that made a case hard. So it comes first: the criteria are written for the
anonymized case, the runs use it, and the website shows it. Everything published is what was measured.

`load.py` refuses a case or a record that holds an AWS account or an email address, apart from `example.com` ones. It
can't recognise a company's name, so a person reads every case before it is committed.

## Isolation

Each run gets a new container with the pinned CLI, the case's files and, in the skill arm, the one skill. Nothing else
is mounted: a clean home folder is not enough, because Codex's sandbox can read the whole disk, other skills included.
The container reaches Bedrock and no other address.

Claude Code starts with `--setting-sources ""`, `--strict-mcp-config`, its built-in plugins turned off, a named list of
tools, and the skill as the only added plugin. Both CLIs still carry skills of their own. They are the same in both
arms, so they do not explain a difference, and each CLI's list is recorded.

A run counts only if its transcript shows the skill was read (`skill_loaded`).

```sh
mise exec -- python3 benchmark/run.py build   # the image, with both CLIs pinned
mise exec -- python3 benchmark/run.py check   # starts both CLIs with and without a skill; calls no model
```

`check` fails when a container sees another skill, a file of this machine, or any host but Bedrock. Run it after
changing a CLI version, the image or how a container starts.

## Records

Records are lines of JSON, appended and never edited. `load.py` rebuilds a DuckDB database from them:

```sh
mise run python:setup
mise exec -- python3 benchmark/load.py bench.duckdb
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

```sh
mise exec -- python3 benchmark/run.py <round> --budget 50 --case 'sql-*' --dry-run
BENCH_AWS_PROFILE=<profile> mise exec -- python3 benchmark/run.py <round> --budget 50
```

The profile should be able to invoke the two models and do nothing else, because the agents can read its keys. Claude
Code stops a run at its reserve. Codex has no such switch, so a run can pass its reserve before the time limit ends it.
When AWS refuses a request, the round stops and that run is not recorded. Starting the same round again continues it.

Rounds grow in steps, and each one is read before the next:

1. **Canary**: one case per skill, all 8 runs. It proves the isolation, the records and the judges, and gives the real
   cost of a run.
2. **Controls**: one control per CLI on every case, to replace the cases that are too easy.
3. **Full round**: the rest of the runs.

## Website

It is a static site, built from the database. Every skill page shares one frame: what the skill is for, how to install it,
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
