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
in scope. You edit the passed files and the files you create for them. Before reading, settle each path:

- **Missing**: report it and ask for the right path.
- **Not named `AGENTS.md` or `CLAUDE.md`**: ask whether it holds agent instructions before treating it as one.
- **Symlink**, such as `CLAUDE.md` pointing to `AGENTS.md`: work on the real file and keep the link. When both the link
  and its target are passed, process the file once.
- **Import only**, such as a `CLAUDE.md` holding just `@AGENTS.md`: keep it as it is and work on the imported file, if
  passed.

## Procedure

### 1. Read

Read every passed file. Count each one's words and the bytes of all of them together.

Mark sections between generator markers, such as `<!-- cook:begin … -->` and `<!-- cook:end … -->`. A tool owns them
and rewrites them on its next run, so they stay byte for byte.

### 2. Ask about contradictions

Find each pair of rules that cannot both be followed, within one passed file or across them. Before counting a pair,
check whether the two rules apply to different roles, paths or situations, in the file or in the config it names, such
as a permission policy or a hook: rules with different scopes can both be followed.

Quote both rules of each contradiction and ask the user which one wins, then wait: picking a winner yourself silently
changes how agents behave in their repository. When a rule states a fact the config contradicts, such as a hook's
scope, quote both and ask whether to correct the file or the config; you change only the file. When the rule to change
sits in a generated section, tell the user to change the generator's recipe instead.

The step is done when every pair is either answered by the user or dismissed with the scope that separates it; with
none, say so and continue. Each answer is a change the proposal carries.

### 3. Classify every line

Give every line of each passed file exactly one destination:

- **Stays**: needed by every task the file covers. It stays in the passed file it came from. A file's lean root holds
  a one-line description, the stack, the package manager when it is not the ecosystem default, the exact commands with
  their flags, the Always / Ask-first / Never boundaries, and one pointer per topic file. When the repository root has
  `.agents/skills/agents-layout/`, a passed file at the repository root takes its sections and their order from that
  skill's `templates/AGENTS.template.md` instead.
- **Topic file**: needed by one domain, such as TypeScript, testing, database or Git. Default location
  `docs/agents/<topic>.md`, unless the file already links a docs tree. Read
  [references/placement.md](references/placement.md) before proposing one.
- **Nested `AGENTS.md`**: needed by one package or directory. Read `placement.md` before proposing one.
- **Delete**: an agent would act the same without it, or it lost a contradiction. Read
  [references/deletion.md](references/deletion.md) before proposing a deletion.

When a proposed destination already exists and was not passed, ask the user whether to add to it before proposing it.

Keep exact commands and boundaries in the root even when that costs words: agents use the tools a file names.

### 4. Propose

Show the user, writing nothing yet:

- Each passed file's new content in full, with its word count.
- Each topic file or nested `AGENTS.md`: its path, its rules and the line that links it.
- Each deletion: the line quoted, and its kind from `deletion.md`.
- Each answered contradiction or corrected fact.
- The generated sections, marked as left untouched.

Write each pointer as a sentence that says when to read the file: "For TypeScript conventions, see
[docs/agents/typescript.md](docs/agents/typescript.md)." Write rules in plain sentence case; emphasis markers such as
`**IMPORTANT**` and capitals spend the attention the rules need.

If nothing needs to move, go or change, say so and stop: an already-lean file gains nothing from being split.

Wait for approval. The user owns these rules, and a moved rule is easy to miss in a diff.

### 5. Apply and verify

Write the approved files, then check and report each result:

- Every kept rule appears in exactly one file.
- Every link and `@` import in the files you wrote resolves.
- Each passed file and each `AGENTS.md` you created is at most 800 words; together they total at most 16 KiB.
- Generated sections are byte-identical to the original.

When a check fails, fix the cause and rerun it.
