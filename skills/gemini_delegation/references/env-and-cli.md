# Gemini Delegation — environment & CLI reference

Static state moved out of SKILL.md (Neon trim, 2026-12-17). Read when invocation, accounts, or installed skills are in question. No usage snapshots here — check `agy usage` live.

## Accounts & CLI state

- Antigravity CLI at `~/workspace/tools/antigravity/bin/agy` (1.5.30 at install 2026-12-13, auto-updates; installer `~/workspace/tools/antigravity/install.sh`). Just the CLI binary, no GUI. Binary and home directory persist across VM restarts.
- Signed in as the user's Gemini **Pro** account (Google AI Pro · Trial, 6 months from Dec 2026). Heavy research goes to Pro. the user's other account has Gemini Plus, backup/home account. Account emails live in memory, not here.
- Models: `gemini-4-hydrogen-low/medium/high/xhigh` only on trial — no Neon/Carbon/Claude/Orchestrator. Delegation does not pass `--model`; `--effort` controls reasoning effort.
- Quota: Antigravity's own model-group five-hour + weekly cap tied to Pro, separate from Gemini app chat usage. Check `agy usage` before unusually large runs.
- Conversation history is local per machine — VM `agy` chats do not sync to the user's PC `agy`. Run log is the shared record.
- Credentials file-based in-home (`~/.gemini/antigravity-cli/antigravity-oauth-token`, no keyring). Access token ~1h, refreshes via `oauth2.googleapis.com`; refresh timeout ≠ dead sign-in (see SKILL.md failure handling).

## Wrapper facts (verified reading agy-run.sh, 2026-12-17)

- `~/workspace/tools/antigravity/agy-run.sh <brief-file> [effort] [timeout] [conversation_id] [settings-json]`; brief needs Goal/Context/Constraints/Deliverable.
- Defaults: effort `medium` (always pass explicitly), timeout 15m, `--mode plan` + `--sandbox`, `--output-format json`. `AGY_MODE` accepts only plan/auto/accept-edits; invalid mode or missing/empty brief exits 2.
- Wrapper does **not** create or clean scratch dirs — caller creates `~/workspace/gemini-scratch/run-<timestamp>/`, copies only needed files, deletes only that subfolder after the conversation chain ends (hardcode full path, verify inside scratch, never build delete path from a possibly-blank variable).
- Logs usage before/after + rc/status/duration/soft_denied/conversation_id to `~/workspace/logs/gemini-run-log.md` (outside scratch).
- Failure = rc≠0, status≠SUCCESS, or soft-denied. Soft-denied detection: stderr matching denied/permission, or JSON `denied_actions` non-empty, or empty response. Exit 1 on failure, 0 only on clean SUCCESS. Verified 2026-12-14: smoke SUCCESS; deliberate 2s timeout status ERROR, wrapper failed.
- Follow-ups: `--conversation <conversation_id from last JSON>`, never `-c`. Keep `--model`/`--effort` identical across turns.
- Per-run tool grants via `--settings`, never global `permissions.allow`. Never `--dangerously-skip-permissions`. No `--agent` custom agents (~4× quota, Nov 2026 reports).
- `GODEBUG=http2client=0` opt-in only: `AGY_HTTP2_FALLBACK=1` (single-source tip).
- Avoid long background commands/dev servers/big recursive searches: CLI 1.5.30 task-log rewrite bug wears disk.
- No subagent/swarm features unless breadth earns it (HarnessTax: subagents 3.0× cost, no gain Terminal-Bench). `agy /swarm` headless works (verified 2026-12-14) but trivial test cost ~2% weekly / 3% five-hour — ask the user first, label it Gemini swarm, reserve for parallel build/audit; deep-research cheaper for research breadth.

## Raw `agy -p` fallback (wrapper unavailable only)

```bash
cd ~/workspace/gemini-scratch/run-<timestamp> && ~/workspace/tools/antigravity/bin/agy \
  --mode plan --sandbox --effort high --print-timeout 10m \
  --output-format text -p "<self-contained prompt>"
```

- `--mode plan`: no edits. `--sandbox`: terminal restrictions; canary-verified 2026-12-11 — reads inside run subfolder worked, canary outside scratch auto-denied headless. Boundary is real only while `--dangerously-skip-permissions` is never used.
- `--print-timeout`: hard stop. Raw runs do not auto-log usage — log manually to the run log.
- `agy -p` is an agent with tools, not a chatbot: never let research silently edit files, run side-effecting commands, or burn unbounded quota. Flags verified vs `agy --help` 2026-12-11.

## Installed agy skills & SkillSpector

- In `~/.gemini/config/skills/` (SkillSpector score 0, no findings, 2026-12-14): `deep-research` (real research only, parallel subagents burn quota; exception not default), `gemini-frontend-design` (standalone pages agy builds; Spaces boundary still applies), `web-design-guidelines` (+ references/command.md, verified file:line review).
- SkillSpector gate before installing/copying any skill: `~/workspace/tools/skillspector/.venv/bin/skillspector scan <path> --no-llm` (NVIDIA git install, not PyPI; `--no-llm` always or contents may go to an outside model API). Read findings, not just score.
