# Install: Swarm

Install prompt for your Muse: Save this as a custom skill named `swarm`, category **Work and knowledge**, `include_in_prompt: true` (nothing else triggers it — "/swarm" and "swarm this" must route here). Keep the YAML frontmatter + matching `skill.yaml`. Adapt names and log paths to my setup, verify discoverable, confirm when done. Version: 2026-12-18. Source-SHA: 62fe26cfcacf

---

---
name: swarm
description: "Run parallel Muse subagents with Split/Lens scoping, sizing, and usage logging"
---

# Swarm

Parallel Muse subagents, coordinated by Muse (Sybil). Designed with Jesse and Gemini Neon sanity-checking, 2026-12-14, after an 8-track PoE2 Tactician research test completed in ~30s for ≤1% weekly usage. v1 — calibrate sizing from the run log over real runs, then edit.

## Naming: two pools, never confuse them

- **`/swarm`** (typed to Muse) or bare "swarm this" = **Muse subagents**, coordinated by Muse. Default pool.
- **"Gemini swarm"** = Antigravity CLI `/swarm` inside `agy` (Hydrogen quota, steep overhead, ask Jesse first, parallel build/audit only). Rules live in the Gemini Delegation skill.
- Report headers always name the pool: "Swarming N Muse subagents: ..." vs "Gemini swarm via agy: ...".

## Triggers

- Jesse types `/swarm <task>` or says "swarm this" / "run in parallel" → run it, no questions, 1-line header as it spawns.
- Muse thinks a task would benefit → suggest first with a one-tap option ("Swarm this N ways?"). If Jesse ignores/declines, do the work normally, don't re-ask on the same task.
- Never auto-swarm without one of those two.

## Modes

- **Split mode (breadth):** divide a large surface into non-overlapping tracks (research areas, audit modules, options, sources).
- **Lens mode (depth):** 2–3 agents on the same problem with distinct roles. Default Advocate / Skeptic / Pragmatist; override with domain lenses when the decision calls for it (Speed/Cost/Maintainability, Security/UX/Effort).

## Sizing rubric (coordinator decides)

- **1 (no swarm):** sequential or small task — say so and just do it.
- **2–3:** few independent angles, or Lens mode decision stress-test.
- **4:** narrow audits with few distinct tracks.
- **6 (provisional default Split size, 2026-12-16 Neon review):** size to independent facets first (typically 4–6) — never pad a 3–4 facet task up to 6. 6 is modal habit that hasn't failed, not a proven optimum vs 4; useful/total log data will settle it.
- **8:** wide research only, many independent tracks, synthesis is a report.
- **9+:** only truly independent numerous tracks; confirm with Jesse first, say why. Handle ad hoc (e.g. two waves of 6); no sub-coordinators until a task actually needs them.

## Rules

- Coordinator writes the track split; each subagent gets a distilled, self-contained brief plus only relevant snippets/files. Subagents do NOT inherit the parent transcript — briefs must be fully self-contained. No track depends on another's output.
- **Output contract:** every brief caps the report at ~400 words, structured bullets, evidence/sources, explicit unknowns/gaps line. Uniform compact outputs keep synthesis lossless.
- **Read-only default.** Parallel writes only with strictly disjoint file paths declared per agent before spawning. No live browser work, sending, spending, or approval-needing actions from subagents — those return to the coordinator.
- **Stragglers:** don't let one hung/failed agent block the batch. Close it, synthesize completed tracks, flag the missing track explicitly.
- **Synthesis:** flag contradictions between tracks explicitly; never average them away. One coordinator review pass, no agent-to-agent ping-pong (proportional verification).
- **Usage:** check Muse usage before/after (`subscription-status status`), report the delta. Results land in the chat where invoked.

## Gemini routing (coordinator level only)

Subagents never spawn their own `agy` calls (quota bursts, scratch collisions, effort discipline). Coordinator picks one pattern:

1. **Gemini as one track:** N-1 Muse subagents + 1 Gemini delegation. Patience window scales with the ask: a fast sanity-check track can land in ~12s; heavy crosscheck/deep-research runs ~200s+. Never close it as a straggler on Muse timing; synthesize Muse tracks first, fold Gemini in when it lands. Don't under-use cheap fast tracks by assuming every Gemini call costs 3–4 minutes.
2. **Gemini first, swarm second (Pattern 2, on trial 2026-12-16):** for ambiguous/unfamiliar research where the right tracks aren't known yet — Gemini fast framing (taxonomy, top unknowns, 4–6 hypotheses), then Muse Split fans out on those tracks. Two deliberate trials; keep only if framing changes ≥2 tracks or prevents a framing trap, else drop the pattern. Log the verdict per trial.
3. **Swarm first, Gemini verifier:** Gemini adversarially reviews synthesis, single-pass — flags holes, coordinator resolves or surfaces; no automatic second swarm.

Subagents flag Gemini-shaped gaps in their unknowns line; coordinator decides if it earns a delegation. Gemini swarm (Antigravity) only when Jesse names it or approves a proposal.

## Run log

One line per run in `~/workspace/logs/swarm-log.md` (separate from the Gemini delegation log): date | task slug (mandatory) | mode | tracks useful/total (e.g. 4/6) | contradictions 1-line | Gemini pattern | usage delta | wall time | ROI tag (used/partial/discarded + delta). Usage delta closed before the synthesis message goes out — no TBD/see-report placeholders ever — write log line once after usage check, or log unmeasured; if genuinely unmeasurable, log before/after percentages as an upper bound. Calibrated at 11 runs 2026-12-15 (10/11 real delta); Neon tweak 2026-12-16 added useful/total + placeholder ban. Next review: after 3–5 more Split runs with closed usage, check for dead weight at 6 vs 4 and Pattern 2 trial results.
- Match leash to track strength: strong tracks get outcome/evidence/boundaries, weak/mechanical tracks tight scope + non-goals. A track stopped on a coordinator-written boundary gets widened/resumed, not respawned; never widen global allowlists for a permission stop.
