Applied. Both files are now lean, and detail loads only when a task needs it. Nothing is committed.

## What changed

**`AGENTS.md`** (462 words, now 233)
- Kept: a one-line project summary, the commands, the domain rules a task can trip on (money as integer cents, ISO 8601 UTC dates, zod request schemas), git rules, and the boundaries.
- Moved out: the generic TypeScript rules went to `docs/agents/typescript.md` and the test details to `docs/agents/testing.md`. A "Read on demand" section links both, plus `packages/api/AGENTS.md`.
- Removed: the welcome text and history, generic advice ("write clean code", "be careful", "meaningful variable names", the shouted "double-check"), the directory tree and auth-file pointer (an agent can find these by listing files), and "Remember to have fun".
- Left as is: the `cook:begin agents-layout` section, byte for byte. Cook generates it.

**`packages/api/AGENTS.md`** (67 words, now 38)
- `npm run dev` became `pnpm dev`.
- Removed "This is a pnpm workspace", which repeated the root file, and "Use meaningful variable names".
- Kept the Prisma schema path, the migrate command, and the rule never to edit a merged migration.

**`packages/api/CLAUDE.md`**: unchanged (`@AGENTS.md`).

## How the conflicts were resolved
- **pnpm vs npm:** pnpm is used everywhere. `npm install <package>` became `pnpm add <package>` in the package directory, and you commit `pnpm-lock.yaml`. No `npm` command remains in either file.
- **Tests first vs prototypes:** I deleted the "Prototypes" section. The rule is now "Write the test first, prototypes included."

## Checks
- The generated Cook section is identical to the original (checked with diff).
- A grep finds no non-pnpm `npm` command left.
- Not checked: I did not run any pnpm command, because the fixture has no `package.json`. I assumed `pnpm dev` matches the API's `dev` script, the way `npm run dev` did before.
