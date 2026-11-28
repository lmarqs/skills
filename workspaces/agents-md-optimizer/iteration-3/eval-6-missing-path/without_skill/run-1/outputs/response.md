`docs/AGENTS.md` does not exist, so I changed nothing.

This repository has no `docs/` directory. It has two instruction files:

| File | Words | Note |
|---|---|---|
| `AGENTS.md` (root) | 462 | `CLAUDE.md` is a symlink to it |
| `packages/api/AGENTS.md` | 67 | `packages/api/CLAUDE.md` points to it |

Which do you want?

1. Refactor the root `AGENTS.md`. I would keep the always-needed commands and rules in it and move detail into on-demand files it links to.
2. Refactor both files together. Each fact would live in one place, and the root would link to the package file.
3. Create `docs/AGENTS.md`. Say what it should hold, because nothing exists there yet.

I will wait for your choice before editing, and I will propose the new structure before applying it.
