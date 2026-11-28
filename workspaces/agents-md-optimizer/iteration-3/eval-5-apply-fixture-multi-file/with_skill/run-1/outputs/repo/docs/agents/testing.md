# Testing

- Use Vitest for unit tests and Playwright for end-to-end tests in `e2e/`.
- Name test files `*.test.ts` next to the file they test.
- A bug fix ships with a test that failed before the fix.
- Snapshot tests are only for the email templates.
- Keep tests independent; no shared mutable state.
