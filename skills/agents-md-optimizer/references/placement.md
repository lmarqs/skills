# Topic files and nesting

## Topic files

- One file per domain, named for the domain: `typescript.md`, `testing.md`, `database.md`, `git.md`.
- A topic file may link deeper files, such as `testing.md` pointing to the end-to-end setup; keep the tree shallow.
- Link official documentation instead of restating it.
- A rule needed by two domains belongs to the one where an agent would look first; the other links it.

## Monorepos and nesting

Harnesses that support nested files, such as Codex, apply a directory's `AGENTS.md` to work in that directory.

- Root: what the repository is, how to find packages, shared tooling, and the commands that work from the root.
- Package: what the package is, its stack, its own conventions and commands. Example: "This API uses Prisma." goes
  to `packages/api/AGENTS.md`.
