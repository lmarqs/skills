# What to delete

Read this before proposing a deletion in step 3. A line is deleted when an agent would act the same without it. Quote
the line and name its kind in the proposal.

| Kind | Example | Why it goes |
|------|---------|-------------|
| Vague | "Be careful." · "Follow best practices." | No action follows from it, so it costs attention and changes nothing. |
| Obvious | "Write clean code." · "Use meaningful variable names." | The model already does this by default. |
| Shown by the code | A `src/` file tree · "Auth handlers are in `src/api/routes/auth.ts`." | The agent can list the files; a moved file sends it to the wrong place. Describe what the code does instead, if anything. |
| Redundant | A rule stated twice · a rule the parent `AGENTS.md` already states | The second copy can only drift from the first. |
| Restates the README | The project's history, a feature overview | Agents reach the right files no sooner with an overview; link the README instead. |
| Enforced by a tool | "Use 2-space indentation" when a formatter runs in CI | The tool already decides; name the command that runs it instead. |
| Social | "Thanks for helping out!" · "Remember to have fun!" | Not an instruction. |

## Keep despite looking deletable

- An exact command, even if it looks standard: agents run the commands a file names.
- A Never rule, even if it seems obvious, such as "Never delete a failing test": teams most often wish they had
  written it.
- A domain term that the code does not explain, such as the difference between an organization and a workspace.
