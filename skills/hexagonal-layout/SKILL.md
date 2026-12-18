---
name: hexagonal-layout
description: >-
  Keep a system's business logic independent of the technology it talks to, by reasoning about which
  way dependencies point across a hexagonal / ports-and-adapters / clean-architecture boundary. A
  system holds three kinds of code — its reason to exist (the business logic), its connections to the
  outside world, and how it's run (the wiring and entrypoint) — so the question is never "which
  folder" but "is this the reason, a connection, or how it's run, and what may it depend on?" Use it
  to scaffold a new system, place a feature, integration, or entrypoint, review how it's shaped, or
  write an ADR about the layout — and whenever a dependency points the wrong way or you're unsure where
  something belongs. Language-/framework-agnostic: the kinds map onto whatever names a project uses
  (app/infra/run, domain/adapters/cmd). Reach for it even when the user never says
  "hexagonal": "where should this go", "scaffold it ports-and-adapters", "review against hexagonal
  principles", "which layer owns this" are all signals.
---

# Hexagonal layout: keep a system's reason independent of its technology

A system holds **three kinds of code**, told apart by why each exists:

- **The reason** — *why the system exists.* Its business logic, domain types, and use-cases, plus the
  **interfaces it declares** for what it needs from outside. It owns those interfaces and depends on nothing
  outward.
- **The connections** — *how it reaches the outside world.* The implementations of those interfaces against
  external systems. Where all the I/O lives.
- **How it's run** — *which connections to use, and how the program starts.* Picks the concrete
  implementations, wires them into the reason, and is the entrypoint. It's where the connections and the reason
  meet.

Names vary — `core`/`adapters`/`run`, `app`/`infra`/`run`, `domain`/`adapters`/`cmd` are all the same three
kinds. Detect what a project uses and follow it (and any ADR that fixes the layout); the kinds are what matter,
not the labels.

The kinds govern **which way imports point**, not which folders sit at the top. A tree grouped by feature, with
the three kinds inside each feature, satisfies them as well as a tree of three buckets does. Keep the project's
grouping; when you propose a target tree, check how many top-level trees one recent feature would touch in it, and
prefer the tree where that feature stays together.

You'll reach for this lens in a few situations — **scaffolding** a new system, **placing** a change in an
existing one, **reviewing** how one is shaped, or writing down the layout decision in an **ADR**. The same
question drives them all: is this piece the reason, a connection, or how it's run — and what may it depend on?

## Which way dependencies point

**Dependencies point toward the reason:** the connections depend on it, the run code on both, and the reason on
neither. The reason declares the interfaces; the connections implement them; run wires them. The reason doesn't
reach out for a collaborator — it's handed one. (In the usual bucket names: `run → core ← adapters`.)

An outward arrow from the reason is worth a second look, and its kind tells you how much it weighs:

- A **runtime dependency** is loaded and run with the program — it pulls in behaviour and ties the reason to a
  concrete.
- A **build-time dependency** is about shape, not behaviour — a type, interface, constant, or enum referred to
  while compiling or type-checking — so it weighs less.

How much weight to give either is the project's call.

## What this buys

Keeping the reason independent of its connections pays off three ways:

- **Technology-independent** — swap or defer an external choice without touching business logic.
- **Testable** — exercise the logic with stand-ins, no external system in the loop.
- **Reusable** — the same logic driven by more than one way of running it.

Hold this as loosely or firmly as the project decides; real codebases sit all along that spectrum. Read it as
*"be aware of how the system is shaped,"* not *"obey these rules."*

## Reason, connection, or how it's run?

Ask **what a piece of code is for**, and read its dependencies, not its surface topic:

| What it's for | Kind |
|---|---|
| A business rule, a domain concept, a use-case, or an interface the system needs | **Reason** |
| Reaching an external system to fulfil an interface the reason declared | **Connection** |
| Choosing which connections run, wiring them, and starting the process | **How it's run** |

Ask it of the code as it runs: list a module's imports and its outside calls (network, database, filesystem,
process, environment, clock) with a search, and read the list before naming the kind. A module is the reason
only when that list holds nothing but the reason's own code and the interfaces it declares; a module named for a
business topic that calls GitHub is a connection.

## Evidence

Each factual claim you report takes one of three forms:

- **A count**, with its unit and the command that produced it: "11 files (`grep -rl '#modules/partner' shared |
  wc -l`)". Files, import lines, commits and directories are different units; name the one you counted.
- **A quote** of the line it rests on, with `path:line`: a doc, an ADR, a glossary entry, a branch of code.
- **An inference**, labelled as one.

When a change spans kinds, split it along the seam — the interface in the reason, its implementation in a
connection, the wiring in run — when the seam pays (next section).

## When a seam pays

An interface between the reason and a connection pays when at least one of these holds:

- a second implementation exists or is planned (another provider, a queue instead of HTTP);
- a test of a business rule needs a stand-in for an outside system;
- a technology choice is being swapped or deferred.

When none holds, keep the direct call and say so. A client — a frontend, a CLI, a bot — whose only outside system
is its own backend has its seam already: that backend is the boundary, and the client keeps its calls direct.
Before declaring a new interface, search for the ones the project already has (`ports/`, `*Port`, `*Gateway`,
abstract classes) and reuse them.

## Naming

Top-level names should announce **what the system is** — its domain — not which pattern it uses. A generic
catch-all bucket becomes a junk drawer that hides intent and collects stray logic. Name buckets for intent; if
you group by kind, keep the names few. The split into the three kinds is what matters, not the labels.

## Smells to notice

Each lets a dependency point the wrong way and dulls a payoff. Notice them; fix the ones that cost a payoff
this project actually wants:

- **I/O or an outside concrete in the reason** — it can't run without the real system. Put it behind an
  interface the reason declares, when the seam pays.
- **Business logic in a connection** — a second connection can't reuse it. Move the decision into the reason;
  leave the connection a thin translation.
- **An interface declared with the connections instead of in the reason** — inverts the arrow. The reason owns
  its interfaces, where they're needed.
- **Wiring or config-reading in the reason** — ties it to one deployment. Keep construction and selection in
  run.
- **An anemic reason with the logic in run** — bound to one way of running. Push use-cases into the reason;
  keep run thin.
- **Shared code importing an entrypoint, or two areas importing each other** — `components/` importing `app/`,
  organization importing time-off while time-off imports organization. Neither can change or be tested alone.
  Move the shared piece below both.

How firmly to hold the line is the project's call — some teams stay aware of it, others add a check that flags
an arrow pointing the wrong way.

## Migrating an existing system

A migration plan is a list of steps, each one labelled:

- **Move** — files change place and imports are rewritten; behaviour is identical, and the existing tests pass
  unchanged.
- **Refactor** — code changes shape; it ships with tests that pin today's behaviour first.

Order the steps so each one deploys on its own: the refactors that take I/O out of a module come first, in
place, and the moves that relocate the module follow. Turn on an import rule after the moves it checks, starting
as a warning or with an allowlist of today's violations that only shrinks to empty; what an ADR deliberately
allows is written into the rule as an exception, not into the allowlist. A rule the database enforces at write time (a constraint, a lock, a permission check
inside a function) stays in the database: the reason may check early for a better message, beside it. When a step
contradicts an ADR, name the ADR and make amending it a step of its own.

## Workflow

The situation sets where you start; the through-line is the same — name each kind and check its arrows.

1. **Detect or establish the layout** — in an existing system, identify which bucket holds each kind, using the
   project's vocabulary; read its ADRs and architecture docs first, and keep its names. Scaffolding a new one,
   establish the three kinds and name the buckets for the domain (see *Naming*).
2. **Classify** — is this the reason, a connection, or how it's run? Done when each module you place has its
   import and outside-call list read. If a change spans kinds, split it where the seam pays.
3. **Place it and check the arrow** points toward the reason.
4. **Flag the smells** that cost a payoff this project cares about; leave the trade-offs it made deliberately.
   Reviewing a whole system is mostly this step, walked across the codebase.
5. **Plan the migration**, when one is asked for, as labelled steps (see *Migrating an existing system*).
