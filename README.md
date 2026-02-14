# ProductOS (v1) — Agent Phases + Filesystem Memory + Git

This repo is a local-first Product decision engine: you fill a `brief.json`, run the agent phases (via OpenCode), and get structured JSON outputs + a 1-page decision memo written into `memory/` for versioning with git.

## Quick start

1. Create a project folder:
   - `memory/projects/<your-project>/`
2. Add a brief:
   - copy `memory/projects/_template/brief.json` → `memory/projects/<your-project>/brief.json`
3. (Optional) Add context notes:
   - `memory/projects/<your-project>/context/notes.md`
4. Run the workflow (example skeleton):
   - `opencode/workflows/productos.yaml`
5. Commit results:
   - `git add memory/projects/<your-project>`
   - `git commit -m "Decision run: <project> <run_id>"`

## Folder layout

- `opencode/prompts/` — agent prompt templates
- `opencode/workflows/` — example OpenCode workflow skeleton (adapt to your OpenCode syntax)
- `schemas/` — JSON schemas for brief + agent outputs + synthesis
- `memory/` — your versioned product memory (briefs, context, timestamped runs)
- `tools/` — helper scripts (optional)

## Conventions

- Each run is immutable: `memory/projects/<project>/runs/<YYYY-MM-DDTHHMM>/`
- Agents output **valid JSON** matching the schema.
- Unknown info must go into `unknowns[]` (do not guess).
- The Chief of Staff produces:
  - `90-synthesis.json`
  - `decision.md` (board-ready 1-page memo)

## Next steps ideas

- Add integrations later (Jira/Confluence/Slack) to auto-sync context into `memory/projects/<project>/context/`.
- Add an "Assumption Tracker" that compares expected vs actual outcomes across runs.
