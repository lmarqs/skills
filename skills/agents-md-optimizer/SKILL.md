---
name: agents-md-optimizer
description: "Refactors one AGENTS.md or CLAUDE.md that has grown into a ball of mud into a lean root file plus linked topic files, by progressive disclosure. Finds contradictions and asks which rule wins, keeps in the root only what every task needs (a one-line description, exact non-standard commands, Always / Ask-first / Never boundaries and pointers), moves domain rules to linked files and package rules to nested AGENTS.md files, and proposes deleting what has no effect: vague, obvious, redundant or file-tree content. Proposes every change before writing any. Use only when explicitly invoked by name with a file path: \"/agents-md-optimizer AGENTS.md\", \"/agents-md-optimizer packages/api/CLAUDE.md\"."
---

# AGENTS.md optimizer

Every line of an `AGENTS.md` or `CLAUDE.md` loads into every request, relevant or not, and frontier models follow only
about 150 to 200 instructions consistently. Files grow by one rule per annoyance and are almost never pruned, so they
end up long, contradictory and partly ignored. This skill turns one such file into a small root that points to the
rest. [references/evidence.md](references/evidence.md) has the sources; read it when the user questions a cut.

## The target

The argument is the one file to refactor. Without a path, ask for one and stop: guessing `./AGENTS.md` risks editing
a file the user did not mean.

You edit only the target and the files you create for it. Other files are inputs. If the target is a symlink, such as
`CLAUDE.md` pointing to `AGENTS.md`, edit the real file and keep the link.

## Procedure

### 1. Read

Read the target, every `AGENTS.md` or `CLAUDE.md` in its parent directories up to the repository root (the agent
merges them with the target), and the files the target already links to. Count the target's words, and the bytes of
all `AGENTS.md` files on the chain.

Note sections between generator markers, such as `<!-- cook:begin … -->` and `<!-- cook:end … -->`. A tool owns
them and rewrites them on its next run, so they stay byte for byte; say so in the proposal. When the repository has
`.agents/skills/agents-layout/`, its `templates/AGENTS.template.md` is the target shape for the root.

### 2. Ask about contradictions

List each pair of rules that cannot both be followed, within the target or between the target and a parent, quoting
both. Ask the user which one wins, and wait. Picking a winner yourself silently changes how agents behave in their
repository.

### 3. Classify every line

Give each line exactly one destination, following [references/placement.md](references/placement.md):

- **Root**: needed by every task. Keep the one-line description, the package manager and exact commands when they are
  not the ecosystem default, the Always / Ask-first / Never boundaries, and one pointer per topic file.
- **Topic file**: needed by one domain, such as TypeScript conventions, testing, database or Git. Default location
  `docs/agents/<topic>.md`, unless the target already links a docs tree.
- **Nested `AGENTS.md`**: needed by one package or directory only.
- **Delete**: has no effect on what an agent does. [references/deletion.md](references/deletion.md) lists the kinds,
  with examples; read it before proposing a deletion.

Boundaries and exact commands have the most measured effect of anything in the file. Never move them out of the root
to save words.

### 4. Propose

Show the user, without writing anything:

- The new root file in full, with its word count.
- Each topic file or nested `AGENTS.md`: its path, its rules and the line in the root that links it.
- Each deletion: the line quoted, and its reason.
- Generated sections left untouched.

If nothing needs to move or go, say so and stop; an already-lean file gains nothing from being split.

Wait for approval. The user owns these rules, and a moved rule is easy to miss in a diff.

### 5. Apply and verify

Write the approved files, then check and report each result:

- Every kept rule appears in exactly one file.
- Every link in the root resolves.
- The root is at most 800 words; all `AGENTS.md` files on the chain total at most 16 KiB.
- Generated sections are byte-identical to the original.

When a check fails, fix the cause and rerun it.

## Writing the root

Write pointers conversationally and say when to read the file: "For TypeScript conventions, see
[docs/agents/typescript.md](docs/agents/typescript.md)." Drop all-caps and exclamation marks: emphasis spends the
attention the rules need. Describe capabilities and the rough shape of the code, not file paths that will move.
