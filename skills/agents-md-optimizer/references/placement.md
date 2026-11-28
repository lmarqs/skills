# Where each line goes

Read this when classifying the target's lines in step 3.

## The test

Ask of each line: which tasks need it?

| Needed by | Goes to | Example |
|-----------|---------|---------|
| Every task in the repository | Root | "This is a pnpm workspace." · `pnpm -w typecheck` · "Never delete a failing test." |
| Tasks in one domain | Topic file, linked from the root | "Prefer `interface` over `type`." → `docs/agents/typescript.md` |
| Tasks in one package or directory | That directory's `AGENTS.md` | "This API uses Prisma." → `packages/api/AGENTS.md` |
| No task: the agent behaves the same without it | Deleted | See [deletion.md](deletion.md) |

## The root

The root holds, in this order:

1. One sentence on what the project is. It works as a role prompt: "This is a React component library for accessible
   data visualization."
2. The stack, one line, with major versions.
3. The package manager when it is not the ecosystem default, and exact build, test, typecheck and lint commands with
   their flags when they are not the default. Each command appears once.
4. Boundaries in three tiers: Always, Ask first, Never.
5. One pointer per topic file, naming when to read it.

With `agents-layout` present, its template's sections replace this list.

## Topic files

- One file per domain, named for the domain: `typescript.md`, `testing.md`, `database.md`, `git.md`.
- A topic file may link deeper files, such as `testing.md` pointing to the end-to-end setup; keep the tree shallow.
- Link official documentation instead of restating it.
- A rule needed by two domains belongs to the one where an agent would look first; the other links it.

## Monorepos and nesting

The agent reads every `AGENTS.md` from the repository root down to the file it edits, and merges them; the nearest
file wins a conflict.

- Root: what the repository is, how to find packages, shared tooling, and the commands that work from the root.
- Package: what the package is, its stack, its own conventions and commands.
- A rule repeated in a child and its parent is deleted from the child.
- Codex stops reading the chain at 32 KiB, so all files on a chain together stay under 16 KiB.

When the target is a package's file, propose no edit to its parents; report a conflict with them in step 2.
