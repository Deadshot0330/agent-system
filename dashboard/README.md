# Skill Dashboard Kit

Read-only Prompt-Budget & Outlier Radar for your Muse custom skills: counts, always-on listing cost, body size, and outlier warnings. No backend, no edit buttons.

## Generate your snapshot

From a clone of this repo:

```bash
python3 scripts/build_catalog.py --skills-dir ~/workspace/custom-skills --snapshot-out ~/workspace/skills_snapshot.json
```

`sample_snapshot.json` shows the exact schema (generated from this repo's public `skills/`).

## Build your Space (paste to your Muse)

```text
Build a read-only Muse Space called "Skill Management Dashboard" from ~/workspace/skills_snapshot.json (schema: sample_snapshot.json in https://github.com/Deadshot0330/agent-system/tree/main/dashboard). Embed the JSON exactly. Show 4 KPIs (total skills, always-on/on-demand split, always-on listing est. tokens per conversation, loaded-body est. tokens + warning count), generated timestamp, All / Always-On / On-Demand filter, category filter, sort by lines descending or A-Z, and one card per skill (title, slug, category, prompt badge, lines, listing/body est. tokens, description, warning flags). Explain listing vs body tokens in one line. Flat static dark background (#0b0d10, no animations, canvas, or backdrop blur). No backend, no editing, no external data.
```

Refresh anytime by re-running the generator and asking your Muse to update the Space from the new snapshot.
