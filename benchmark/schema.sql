-- The database is rebuilt from the JSON records each time; nothing is edited here by hand.
PRAGMA foreign_keys = ON;

CREATE TABLE cases (
  id TEXT PRIMARY KEY,            -- <skill>/<case>
  skill TEXT NOT NULL,
  title TEXT NOT NULL,            -- readable by anyone, also for a private case
  kind TEXT NOT NULL,             -- what varies inside a skill: runbook, rename column, N+1
  trap TEXT NOT NULL,             -- what makes the case hard, in one public sentence
  origin TEXT NOT NULL CHECK (origin IN ('real', 'invented')),
  visibility TEXT NOT NULL CHECK (visibility IN ('full', 'numbers')),
  input_sha TEXT NOT NULL         -- hash of the frozen input; runs on another input do not compare
) STRICT;

CREATE TABLE criteria (
  case_id TEXT NOT NULL REFERENCES cases(id),
  id TEXT NOT NULL,
  kind TEXT NOT NULL CHECK (kind IN ('must', 'must_not', 'keep')),
  check_by TEXT NOT NULL CHECK (check_by IN ('script', 'judge')),
  text TEXT,                      -- null in the public copy of a private case
  PRIMARY KEY (case_id, id)
) STRICT;

CREATE TABLE runs (
  id TEXT PRIMARY KEY,
  round TEXT NOT NULL,
  case_id TEXT NOT NULL REFERENCES cases(id),
  harness TEXT NOT NULL CHECK (harness IN ('claude', 'codex')),
  arm TEXT NOT NULL CHECK (arm IN ('skill', 'control')),
  attempt INTEGER NOT NULL CHECK (attempt >= 1),
  at TEXT NOT NULL,
  model TEXT NOT NULL,
  effort TEXT NOT NULL,
  cli_version TEXT NOT NULL,
  image TEXT NOT NULL,            -- container digest
  skill_sha TEXT,                 -- hash of the skill's files; null for a control
  prompt_sha TEXT NOT NULL,
  input_sha TEXT NOT NULL,
  outcome TEXT NOT NULL CHECK (outcome IN ('done', 'failed', 'timeout', 'budget')),
  failure TEXT,
  skill_loaded INTEGER,           -- 1 when the transcript shows the skill was read; null for a control
  wall_ms INTEGER NOT NULL,
  turns INTEGER,
  input_tokens INTEGER,           -- new input only; cached input is counted apart
  cache_read_tokens INTEGER,
  cache_write_tokens INTEGER,
  output_tokens INTEGER,
  usd REAL,                       -- null when unknown, never 0
  usd_estimated INTEGER NOT NULL, -- 1 when computed from tokens and a price table
  output TEXT,                    -- null in the public copy of a private case
  UNIQUE (round, case_id, harness, arm, attempt),
  CHECK ((arm = 'control') = (skill_sha IS NULL)),
  CHECK (outcome <> 'done' OR usd IS NOT NULL)
) STRICT;

CREATE TABLE tool_calls (
  run_id TEXT NOT NULL REFERENCES runs(id),
  tool TEXT NOT NULL,
  calls INTEGER NOT NULL,
  PRIMARY KEY (run_id, tool)
) STRICT;

CREATE TABLE verdicts (
  run_id TEXT NOT NULL REFERENCES runs(id),
  case_id TEXT NOT NULL,
  criterion_id TEXT NOT NULL,
  judge TEXT NOT NULL,            -- 'script', a model id, or 'owner'
  passed INTEGER NOT NULL,
  evidence TEXT,
  PRIMARY KEY (run_id, criterion_id, judge),
  FOREIGN KEY (case_id, criterion_id) REFERENCES criteria(case_id, id)
) STRICT;

CREATE TABLE judge_spend (
  at TEXT NOT NULL,
  round TEXT NOT NULL,
  judge TEXT NOT NULL,
  usd REAL NOT NULL
) STRICT;

-- A criterion is met when every judge that looked at it agrees; the owner's verdict replaces the others.
CREATE VIEW settled AS
SELECT run_id, case_id, criterion_id,
       COALESCE(MAX(CASE WHEN judge = 'owner' THEN passed END), MIN(passed)) AS passed,
       COUNT(DISTINCT passed) > 1 AS disputed
FROM verdicts GROUP BY run_id, case_id, criterion_id;

CREATE VIEW run_scores AS
SELECT r.*, c.skill, AVG(s.passed) AS score, SUM(s.disputed) AS disputed
FROM runs r JOIN cases c ON c.id = r.case_id LEFT JOIN settled s ON s.run_id = r.id
GROUP BY r.id;

-- Failed runs stay in the counts, so an arm cannot look good by not finishing.
CREATE VIEW case_arms AS
SELECT round, skill, case_id, harness, arm, model,
       COUNT(*) AS runs, SUM(outcome = 'done') AS finished,
       AVG(CASE WHEN outcome = 'done' THEN score END) AS score,
       MIN(score) AS worst, MAX(score) AS best,
       AVG(usd) AS usd, AVG(wall_ms) AS wall_ms,
       AVG(input_tokens + cache_read_tokens + cache_write_tokens) AS tokens_in, AVG(output_tokens) AS tokens_out
FROM run_scores GROUP BY round, skill, case_id, harness, arm, model;

CREATE VIEW skill_effect AS
SELECT w.round, w.skill, w.harness, COUNT(*) AS cases,
       AVG(c.score) AS control, AVG(w.score) AS skill_score, AVG(w.score - c.score) AS effect,
       SUM(w.score > c.score) AS better, SUM(w.score < c.score) AS worse,
       AVG(w.usd - c.usd) AS extra_usd, AVG(w.wall_ms - c.wall_ms) AS extra_ms
FROM case_arms w JOIN case_arms c
  ON (c.round, c.case_id, c.harness) = (w.round, w.case_id, w.harness) AND c.arm = 'control' AND w.arm = 'skill'
WHERE w.score IS NOT NULL AND c.score IS NOT NULL
GROUP BY w.round, w.skill, w.harness;
