# Testing

- Unit tests: Vitest, in `*.test.ts` next to the file under test.
- End-to-end tests: Playwright, in `e2e/`.
- Every API route has an integration test against the real PostgreSQL started by `pnpm db:test`.
- Snapshot tests only for email templates.
- Tests are independent: no shared mutable state.
