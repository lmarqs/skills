# Rollout playbook and monitoring

> Status: in force. It is the mechanism of every rollout.

This document brings together the trial mechanism, the preflight, the watch and the pitfalls, as observed in production,
so that none of it has to be rediscovered. It complements `images.md`.

## How pier gets deployed (confirmed on 2026-04-29: there is no deploy by branch)
- Open question resolved: `pier` is not driven by a `pier` *branch*. The controller generates from `main` and deploys the
  chart at `main-latest`, all four sites at once (`pier`, `north`, `south`, `island`). Before the trial, the four ran the
  same tag.
- Auto-sync is OFF in production: the application has an empty `syncPolicy` and stays `OutOfSync`+`Healthy`. ⇒ an image set
  by hand on ONE site **persists** until someone clicks **Sync** in the controller (which takes ALL four sites to
  `main-latest`).
- The trial mechanism is therefore an image set on the single target site. Use `task rollout:run pier --tag <sha> --yes`
  after the preflight below. `rollout:run` sets the image AND the version label in one patch (#1188), validates it with a
  **server dry run** first (#1213) and confirms the **real convergence** afterwards instead of trusting the status command
  (#1215). `--dry-run` validates and stops.
- Exit codes carry a verdict (#984). The wait budget comes from the startup probe plus a margin of 90s. Exit 0 =
  converged; 1 = the site itself reports `ProgressDeadlineExceeded` (real failure); 4 = budget exhausted with the rollout
  still progressing. 4 is a timeout, not a verdict of failure: keep watching before acting. `rollout:back` requires an
  explicit target (`--undo` or `--to-tag <sha>`) and refuses to run without one. `--undo` also refuses when the previous
  revision has the **same image** as the current one, as it would report success without changing anything (#1190).
- Sequence with gates: set the image on `pier` (**PRODUCTION**, explicit authorization from the duty manager) → watch for
  at least 1 day → merge to `main` → a person clicks Sync, which rolls all four. Never merge before the watch has passed.

### Preflight: preconditions of every image set on pier

**1. Ancestry: the image must descend from every commit that runs on `north`/`south`/`island`.**
`task rollout:preflight <commit>`: 0 = safe · 1 = behind or divergent · 2 = undetermined. Any result other than zero means
**do not deploy**: rebase the candidate and rebuild. Run it **immediately before** setting the image and again after any
wait. The sites advance on their own, and a check from ten minutes ago proves nothing (on 2026-05-20 there were three
advances in one hour, invalidating two candidates).

**2. Tag: the published tag has 12 hex characters.** `git log --oneline` abbreviates to what it chooses (9 here). Take the
tag from `git rev-parse --short=12 <ref>`, never from `--oneline`. With a wrong tag the patch is valid, so the site stays
in `ImagePullBackOff` until the budget ends and it reports `ProgressDeadlineExceeded`. The readiness gate keeps the old
instances serving the whole time, so the cost is a stuck trial and ~15 minutes, not an outage. Recover with
`rollout:back --to-tag <last-good>`.

**3. Slot: `pier` is a single shared slot.** `rollout:run` records who holds it and refuses to deploy over an active trial
unless it gets `--replace-trial`; `rollout:back` clears the record. Pass `--note "<why>"`, so that the refusal tells the
next person what they would be ending.

**4. Horizon: a trial survives only until the next Sync.** Any Sync reverts `pier` to `main-latest`, including for merges
that have nothing to do with the change being tried. Reconfirm the image on every look with `task rollout:status` (0 =
read, 2 = unreadable).

After a rollout, run `task rollout:smoke`. It confirms that no dependency reports `DOWN`. It is the check that catches an
instance that is *Ready* but connected to a broken dependency.

### History

Until 2026-04 the trial was done by pushing to a `pier` branch, which built nothing. In 2026-06 a rollback
was blocked by a permission, so `rollout:back` now has the same permission as `rollout:run`.
