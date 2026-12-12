# Shared agent layout

Every coding agent in this repository reads the same instructions and policy. The personally installed
`agents-layout` skill explains how to use the layout and troubleshoot it.

## What lives where

| Path | Holds | Decided by |
| --- | --- | --- |
| `/AGENTS.md` | Instructions for every agent, whatever its harness or run. Each harness reads it natively | The team |
| `skills/` | One directory per skill with its `SKILL.md`. Codex reads it natively; Claude through the `/.claude/skills` symlink | The team |
| `commands/` | One Markdown file per slash command. Claude reads it through `/.claude/commands`; Codex does not | The team |
| `hooks/` | Scripts that each harness's hook settings run, by their path from the repository root, and the files they load. Each `session-start.d/*.sh` prints context that every harness adds to a session as it starts, with the harness name as `$1` | The team; Cook owns the `session-start` dispatcher |
| `memory/` | Durable facts the code and `README.md` do not show, read when `AGENTS.md` points to them; no secrets | The team |
| `permission/policy.yaml` | Sets of commands and tools, and the decisions for each run | The team |
| `adapters/<harness>/` | Cook renders the base run rules and hooks. The team owns other keys, including the Claude bypass setting, Codex sandbox settings and `[mcp_servers]` | Cook and the team |
| `bin/launch`, `runs/` | The launcher, run overlays and a summary of each run | Cook |
| `/.claude/`, `/.codex/` symlinks | `.claude/skills` → `.agents/skills`, `.claude/settings.json` → `adapters/claude/settings.json`, and `.codex/config.toml`, `.codex/hooks.json`, `.codex/rules` → the same names in `adapters/codex/`. Committed, so a fresh clone, a cloud session or CI reads the setup with no cooking | Cook |
| `/.claude/settings.local.json` | Personal preferences and standing approvals | Each person; Cook never writes it |

After editing `permission/policy.yaml`, regenerate the adapters with the pinned recipes and their recorded arguments:

```sh
cook replicate io.github.lmarqs.cookbook:agents#connect
```

## Launching

Plain `claude` and `codex` sessions load the shared `attended` base run. To launch a named run with its
settings, use `.agents/bin/launch <run> <harness> [arguments...]`. Add `--print` before the run name to see the
command. [The run summary](runs/README.md) lists the available runs.

Claude applies the project's allow rules only in a workspace someone has trusted, so start `claude` here once,
interactively, before relying on unattended runs. Codex loads `.codex/rules` only in a trusted project. A worktree of
this clone, inside it or beside it, needs no setup of its own: the layout is committed, both harnesses take its trust
from this checkout, Codex's hook trust included, and Claude reads this checkout's `.claude/settings.local.json` there.
Codex trusts each hook as it was when accepted: after a cook or a pull changes `.codex/hooks.json`, start `codex` here
interactively and accept the hook review again, or Codex skips the changed hooks without a message.

## Loop runners

A loop runner can use `.agents/bin/launch <run> <harness>` as its launch command. Claude bypass mode is disabled
through `permissions.disableBypassPermissionsMode` in `adapters/claude/settings.json`. The Worktrees line in
[AGENTS.md](../AGENTS.md#quick-reference) describes worktree setup and removal.

## Personal settings

Each person customizes in their harness's own settings, never in this directory. `.claude/settings.local.json` holds
one person's settings for this project; Claude writes "don't ask again" approvals there. External user settings may
override this behavior.

Claude reads an `AGENTS.md` only while no `CLAUDE.md`, `.claude/CLAUDE.md` or `CLAUDE.local.md` exists in its
directory or one above; any of them makes it skip that `AGENTS.md`. `.gitignore` keeps them out of commits, so none
reaches the team, but a local one still takes effect for whoever has it. Reading `AGENTS.md` needs Claude Code 2.1.277 or later.

This directory sets what the team shares, not what a person may do. A personal `allow` does not outrank a team `ask`
or `deny`, but anyone can still override the shared setup on their machine: `claude --setting-sources user` skips the
project's settings, the bypass refusal included, and `codex exec --ignore-rules` skips the rules. Enforcing a rule on
everyone takes the organization's managed settings, outside the repository.
