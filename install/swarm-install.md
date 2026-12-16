# Install: Swarm

Install prompt for your Muse: Save this as a custom skill named `swarm`, category **Work and knowledge**, `include_in_prompt: true` (true because nothing else triggers it — the description must be visible so "/swarm" and "swarm this" route here). Adapt names, pronouns, and log paths (e.g. `~/workspace/logs/swarm-log.md`) to my setup, verify the skill is discoverable, and confirm when done. Version: 2026-12-15, calibrated over 11 real runs.

---

# Swarm

Parallel Muse subagents, coordinated by your Muse. Calibrated over 11 real runs: 10/11 produced a real delta (new option or caught flaw), 6 tracks is the proven default.

## Naming: two pools, never confuse them

- **`/swarm`** (typed to your Muse) or bare "swarm this" = **Muse subagents**, coordinated by your Muse. Default pool.
- **"Gemini swarm"** = Antigravity CLI `/swarm` inside `agy` (Hydrogen quota, steep overhead, ask the user first, parallel build/audit only). Rules live in the Gemini Delegation skill.
- Report headers always name the pool: "Swarming N Muse subagents: ..." vs "Gemini swarm via agy: ...".

## Triggers

- The user types `/swarm <task>` or says "swarm this" / "run in parallel" → run it, no questions, 1-line header as it spawns.
- Your Muse thinks a task would benefit → suggest first with a one-tap option ("Swarm this N ways?"). If the user ignores/declines, do the work normally, don't re-ask on the same task.
- Never auto-swarm without one of those two.

## Modes

- **Split mode (breadth):** divide a large surface into non-overlapping tracks (research areas, audit modules, options, sources).
- **Lens mode (depth):** 2–3 agents on the same problem with distinct roles. Default Advocate / Skeptic / Pragmatist; override with domain lenses when the decision calls for it (Speed/Cost/Maintainability, Security/UX/Effort).

## Sizing rubric (coordinator decides)

- **1 (no swarm):** sequential or small task — say so and just do it.
- **2–3:** few independent angles, or Lens mode decision stress-test.
- **4:** narrow audits with few distinct tracks.
- **6 (default Split size):** research/audit with distinct tracks; sweet spot for most real work.
- **8:** wide research only, many independent tracks, synthesis is a report.
- **9+:** only truly independent numerous tracks; confirm with the user first, say why. Handle ad hoc (e.g. two waves of 6); no sub-coordinators until a task actually needs them.

## Rules

- Coordinator writes the track split; each subagent gets a distilled, self-contained brief plus only relevant snippets/files. Subagents do NOT inherit the parent transcript — briefs must be fully self-contained. No track depends on another's output.
- **Output contract:** every brief caps the report at ~400 words, structured bullets, evidence/sources, explicit unknowns/gaps line. Uniform compact outputs keep synthesis lossless.
- **Read-only default.** Parallel writes only with strictly disjoint file paths declared per agent before spawning. No live browser work, sending, spending, or approval-needing actions from subagents — those return to the coordinator.
- **Stragglers:** don't let one hung/failed agent block the batch. Close it, synthesize completed tracks, flag the missing track explicitly.
- **Synthesis:** flag contradictions between tracks explicitly; never average them away. One coordinator review pass, no agent-to-agent ping-pong (proportional verification).
- **Usage:** check Muse usage before/after, report the delta. Results land in the chat where invoked.

## Gemini routing (coordinator level only)

Subagents never spawn their own `agy` calls (quota bursts, scratch collisions, effort discipline). Coordinator picks one pattern:

1. **Gemini as one track:** N-1 Muse subagents + 1 Gemini delegation. Gemini track gets a longer patience window (agy runs 1–3+ min vs ~30s Muse tracks) — never close it as a straggler on Muse timing; synthesize Muse tracks first, fold Gemini in when it lands.
2. **Gemini first, swarm second:** Gemini broad research, findings distributed into subagent briefs as shared ground truth.
3. **Swarm first, Gemini verifier:** Gemini adversarially reviews synthesis, single-pass — flags holes, coordinator resolves or surfaces; no automatic second swarm.

Subagents flag Gemini-shaped gaps in their unknowns line; coordinator decides if it earns a delegation. Gemini swarm (Antigravity) only when the user names it or approves a proposal.

## Run log

One line per run in `~/workspace/logs/swarm-log.md` (separate from the Gemini delegation log): date | task slug (mandatory) | mode | tracks | Gemini pattern | usage delta | wall time | ROI tag (used/partial/discarded + delta). Usage delta closed before the synthesis message goes out — no TBD/see-report left behind; if genuinely unmeasurable, log before/after percentages as an upper bound. Review after ~10 runs; tune sizing from data.
