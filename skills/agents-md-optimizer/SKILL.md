---
name: agents-md-optimizer
description: "Refactors the AGENTS.md or CLAUDE.md files it is given into lean roots plus linked topic files, proposing every change before writing. Use only when explicitly invoked by name with file paths, as in \"/agents-md-optimizer AGENTS.md\"."
---

# AGENTS.md optimizer

Every line of an `AGENTS.md` loads into every request, so the file earns a line only for what every task needs; the
rest sits behind a pointer or goes. [references/evidence.md](references/evidence.md) has the sources; read it when the
user questions a cut.

## The files

The arguments are the files to refactor, such as `AGENTS.md packages/api/AGENTS.md`. Without a path, ask for one and
stop: a guessed path risks editing a file the user did not mean.

Work only on the files passed. Find no other `AGENTS.md` or `CLAUDE.md` on your own: the user chooses which files are
in scope. You edit the passed files and the files you create for them. If a passed file is a symlink, such as
`CLAUDE.md` pointing to `AGENTS.md`, edit the real file and keep the link.

## Procedure

### 1. Read

Read every passed file. Count each one's words and the bytes of all of them together.

Mark sections between generator markers, such as `<!-- cook:begin … -->` and `<!-- cook:end … -->`. A tool owns them
and rewrites them on its next run, so they stay byte for byte.

### 2. Ask about contradictions

Find each pair of rules that cannot both be followed, within one passed file or across them. Before
counting a pair, check whether the two rules apply to different roles, paths or situations, in the file or in the
config it names, such as a permission policy or a hook: rules with different scopes can both be followed. When a rule
states a fact the config contradicts, such as a hook's scope, report the mismatch with the evidence.

Quote both rules of each contradiction and ask the user which one wins, then wait: picking a winner yourself silently
changes how agents behave in their repository. The step is done when every pair is either answered by the user or
dismissed with the scope that separates it; with none, say so and continue.

### 3. Classify every line

Give every line exactly one destination:

- **Root**: needed by every task. The one-line description, the stack, the package manager when it is not the
  ecosystem default, the exact commands with their flags, the Always / Ask-first / Never boundaries, and one pointer
  per topic file. When the repository has `.agents/skills/agents-layout/`, its `templates/AGENTS.template.md` sets the
  root's sections instead.
- **Topic file**: needed by one domain, such as TypeScript, testing, database or Git. Default location
  `docs/agents/<topic>.md`, unless the file already links a docs tree.
- **Nested `AGENTS.md`**: needed by one package or directory.

Before proposing a topic file or a nested `AGENTS.md`, read [references/placement.md](references/placement.md).
- **Delete**: an agent would act the same without it. Read [references/deletion.md](references/deletion.md) before
  proposing a deletion.

Boundaries and exact commands have the most measured effect of anything in the file; keep them in the root even when
that costs words.

### 4. Propose

Show the user, writing nothing yet:

- The new root in full, with its word count.
- Each topic file or nested `AGENTS.md`: its path, its rules and the root line that links it.
- Each deletion: the line quoted, and its kind from `deletion.md`.
- The generated sections, marked as left untouched.

Write each pointer as a sentence that says when to read the file: "For TypeScript conventions, see
[docs/agents/typescript.md](docs/agents/typescript.md)." Write rules in plain sentence case; emphasis markers such as
`**IMPORTANT**` and capitals spend the attention the rules need.

If nothing needs to move or go, say so and stop: an already-lean file gains nothing from being split.

Wait for approval. The user owns these rules, and a moved rule is easy to miss in a diff.

### 5. Apply and verify

Write the approved files, then check and report each result:

- Every kept rule appears in exactly one file.
- Every link in each passed file resolves.
- Each passed file is at most 800 words; the passed files and any nested `AGENTS.md` you created total at most 16 KiB.
- Generated sections are byte-identical to the original.

When a check fails, fix the cause and rerun it.
