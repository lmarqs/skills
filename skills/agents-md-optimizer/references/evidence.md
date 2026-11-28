# Why the root stays small

Read this when the user questions a cut or asks why a rule must stay in the root.

## Findings

- Every line loads into every request, relevant or not. Frontier models follow about 150 to 200 instructions with
  reasonable consistency; smaller models fewer ([1], [2]).
- Files grow by one rule per annoyance, are almost never pruned, and end up with conflicting rules and no style ([1],
  [4]). Real files have a median of 335 to 535 words ([4]).
- A long file makes the agent ignore its rules. A line stays only while removing it would cause mistakes ([6]).
- Agents follow the instructions a file gives: a tool the file names is used far more often than one it does not. A
  repository overview does not help an agent reach the right files sooner ([3]).
- Files that work are specific: exact commands with flags, a stack with versions, and boundaries in three tiers:
  always, ask first, never. The constraint teams most often wish they had written is never deleting a failing test
  ([5]).
- File paths go stale and send the agent to the wrong place; domain concepts are more stable ([1]).
- Generated files ("init" output) fill the root with content that is better disclosed when needed ([1]).
- The nearest `AGENTS.md` wins; Codex stops reading the chain at 32 KiB ([7]).

## This skill's choices

- **Root ≤ 800 words**: one and a half times the top of the real-file median ([4]), room for commands and boundaries.
  The `agents-layout` template uses the same budget.
- **Chain ≤ 16 KiB**: half the 32 KiB Codex reads ([7]), leaving room for nested files.
- **Commands and boundaries stay in the root**, beyond [1]'s minimal root of description, package manager and build
  commands, because they have the most measured effect ([3], [5]).

These numbers are this skill's choices within the sources, not findings of their own.

## Sources

1. AI Hero, *A Complete Guide To AGENTS.md* (updated 2026-01-18), <https://www.aihero.dev/a-complete-guide-to-agents-md>.
2. HumanLayer, *Writing a good CLAUDE.md*, <https://www.humanlayer.dev/blog/writing-a-good-claude-md>.
3. Gloaguen et al., *Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?* (2026),
   <https://arxiv.org/abs/2602.11988>.
4. *Agent READMEs: An Empirical Study of Context Files for Agentic Coding* (2025), <https://arxiv.org/abs/2511.12884>.
5. GitHub, *How to write a great agents.md: lessons from over 2,500 repositories*,
   <https://github.blog/ai-and-ml/github-copilot/how-to-write-a-great-agents-md-lessons-from-over-2500-repositories/>.
6. Anthropic, *Claude Code best practices*, "Write an effective CLAUDE.md", <https://code.claude.com/docs/en/best-practices>.
7. OpenAI, *Custom instructions with AGENTS.md*, <https://learn.chatgpt.com/docs/agent-configuration/agents-md>.
