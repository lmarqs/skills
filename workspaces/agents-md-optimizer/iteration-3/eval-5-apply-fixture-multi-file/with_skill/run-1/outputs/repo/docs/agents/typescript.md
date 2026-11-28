# TypeScript conventions

- Use `const` over `let` wherever possible.
- Prefer `interface` over `type` for object shapes.
- Strict null checks are on; keep them on.
- Use `unknown` and narrow it instead of `any`.
- Use named exports.
- Money is an integer number of cents; use the helpers in `packages/shared/money.ts`.
- Dates cross the API boundary as ISO 8601 strings in UTC.
