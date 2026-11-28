# API package

This package is the Ledgerly HTTP API.

- `pnpm run dev` from this directory starts the API on port 3000.
- The API uses Prisma; the schema is `prisma/schema.prisma`. Run `pnpm prisma migrate dev` after changing it.
- Never edit a migration that has been merged; add a new one.
- Use `zod` schemas for every request body and derive the type from the schema.
- Each API route has an integration test against a real PostgreSQL started by `pnpm db:test`.
