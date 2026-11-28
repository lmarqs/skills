# API package

This package is the Ledgerly HTTP API.

- This is a pnpm workspace.
- Use npm scripts from this directory: `npm run dev` starts the API on port 3000.
- The API uses Prisma; the schema is `prisma/schema.prisma`. Run `pnpm prisma migrate dev` after changing it.
- Never edit a migration that has been merged; add a new one.
- Use meaningful variable names.
