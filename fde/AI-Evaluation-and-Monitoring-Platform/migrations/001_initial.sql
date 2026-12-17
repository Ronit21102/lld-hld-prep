CREATE TABLE IF NOT EXISTS datasets (
  id TEXT PRIMARY KEY, name TEXT NOT NULL, version INTEGER NOT NULL,
  body TEXT NOT NULL, created_at TEXT NOT NULL, UNIQUE(name, version));
CREATE TABLE IF NOT EXISTS prompts (
  id TEXT PRIMARY KEY, name TEXT NOT NULL, version INTEGER NOT NULL,
  body TEXT NOT NULL, created_at TEXT NOT NULL, UNIQUE(name, version));
CREATE TABLE IF NOT EXISTS runs (
  id TEXT PRIMARY KEY, dataset_id TEXT NOT NULL, prompt_id TEXT NOT NULL,
  model TEXT NOT NULL, status TEXT NOT NULL, body TEXT NOT NULL, created_at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS results (
  id TEXT PRIMARY KEY, run_id TEXT NOT NULL, example_id TEXT NOT NULL,
  passed INTEGER NOT NULL, score REAL NOT NULL, body TEXT NOT NULL);
CREATE INDEX IF NOT EXISTS idx_results_run ON results(run_id);
CREATE TABLE IF NOT EXISTS traces (
  id TEXT PRIMARY KEY, workflow TEXT NOT NULL, model TEXT NOT NULL, status TEXT NOT NULL,
  latency_ms REAL NOT NULL, cost_usd REAL NOT NULL, timestamp TEXT NOT NULL, body TEXT NOT NULL);
CREATE INDEX IF NOT EXISTS idx_traces_wf_ts ON traces(workflow, timestamp);
