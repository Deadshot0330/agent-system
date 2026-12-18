# Install: Memory Rules Audit

Install prompt for your Muse: Save this as a custom skill named `memory_rules_audit`, category **Work and knowledge**, `include_in_prompt: false` (manual/on-request only — add a one-line trigger rule to my AGENTS.md instead). Keep YAML frontmatter + matching `skill.yaml`. Adapt names/paths to my setup, verify discoverable, confirm when done. Version: 2026-12-18. Source-SHA: 6a2be03e4250

---

---
name: memory_rules_audit
description: "Audit memory, rules, and skills for bloat, drift, and tier balance"
---

# Memory & Rules Audit

Use when Jesse asks for a memory/rules/skills audit. The standing rule in `~/AGENTS.md` triggers it; this skill is the procedure. Manual on-demand only — never start an unasked recurring audit. (Existing exception: Weekly Memory & Rules Audit cron, Mondays 08:00 America/New_York, report-only, review 2027-01-07.)

## Inventory first

- Measure `~/MEMORY.md`, `~/AGENTS.md`, `~/USER.md` (bytes/lines); list custom skills with category, `include_in_prompt`, line count. Run `python3 ~/workspace/agent-system-repo/scripts/build_catalog.py --check` for catalog validation/leak scan.
- Find longest entries; layered history with superseded states readable as current is the usual bloat pattern.
- One home per fact: durable facts/preferences `~/MEMORY.md`, working rules `~/AGENTS.md`, identity/communication `~/USER.md` with pointer, not duplication. Flag duplicates/drift.

## Skill classification

- Read the full `SKILL.md` before any merge/delete verdict — never judge by name/description.
- Classify each skill: `keep` (unique trigger, lean), `patch` (missing rule/pitfall/path), `merge` (overlaps another trigger/workflow), `disable-archive` (unused/superseded, unique lessons folded elsewhere), `reconcile-drift` (live vs repo mirror vs install package diverged).
- Overlap: one canonical survivor; move only unique verified rules into it, rare detail to `references/` with a one-line pointer. No alias/forwarder shims — they keep trigger overlap alive. Adjacent-but-valid pair gets a one-line routing note each.
- Tiering (Muse mapping): spine = `AGENTS.md` standing rules; routers = `include_in_prompt: true` listings; JIT leaves = `include_in_prompt: false` loaded by trigger; disabled/archived = out of the index. Do not bloat the spine or add prompt slots to fix discoverability — fix the trigger/routing note instead.

## Stale, contradictory, expiring

- Entries contradicting themselves/each other; dated entries past/about to pass (launches, expiries, snapshots, temporary/pending/unconfirmed).
- Invented categories, `include_in_prompt` not matching how a skill is triggered, template text left in rules.
- Label unconfirmed as unconfirmed; verify size/state claims against actual files, never repeat an unobserved threshold.
- Compounding: at the 2nd occurrence of a miss (or 1 serious footgun), propose a one-sentence rule + check placed where it loads *before* the decision. Resolve contradictions directly instead of stacking a third rule on top. No new tracker/board just to remember a lesson.

## Propose, then wait

- Output: audit table (item | issue | recommendation | tier) + top 3 highest-impact actions. Group fixes so Jesse can approve all or part. Change nothing before approval.
- Expiring entries: one refresh after the date passes beats editing twice.
- Before trimming history, verify it survives retrievably (daily notes, side-chat seed, goal/reference file); if not, propose where it moves first.
- Forgotten, not trimmed → forget workflow, not manual deletion.

## Apply and verify

- Apply only approved fixes; fix the single wrong entry, never reset a file.
- Verify fresh: new sizes, no leftover fragments, rules in their one home, skills discoverable, `build_catalog.py` exit 0 with 0 warnings/leaks after mirroring.
- Report before/after sizes and anything deliberately left for later. Record the run folded into an existing entry, not new bloat.

## Test standard

Jesse can approve from the findings alone; trimmed facts retrievable or explicitly dropped with his OK; no file duplicates another's job; verified sizes/catalog show bloat actually went down.
