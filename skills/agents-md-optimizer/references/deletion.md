# Kinds of deletion

| Kind | Example | Why it goes |
|------|---------|-------------|
| Vague | "Be careful." · "Follow best practices." | No action follows from it, so it costs attention and changes nothing. |
| Obvious | "Write clean code." · "Use meaningful variable names." | The model already does this by default. |
| Shown by the code | A `src/` file tree · "Auth handlers are in `src/api/routes/auth.ts`." | The agent can list the files; a moved file sends it to the wrong place. If the line carries meaning, keep it as what the code does and its rough shape. |
| Redundant | A rule stated twice · a rule another passed file already states | The second copy can only drift from the first. |
| Restates the README | The project's history, a feature overview | Agents reach the right files no sooner with an overview; link the README instead. |
| Enforced by a tool | "Use 2-space indentation" when a formatter runs in CI | The tool already decides; name the command that runs it instead. |
| Lost a contradiction | The rule the user did not pick in step 2 | Two rules that cannot both be followed make the agent guess. |
| Social | "Thanks for helping out!" · "Remember to have fun!" | Not an instruction. |

A domain term the code does not explain, such as the difference between an organization and a workspace, looks like
exposition but stays: no lookup recovers it.
