---
name: shareable_skill_packaging
description: "Author lean skills and package generalized install guides for sharing"
---

# Shareable Skill Packaging

Use when the user wants to author/trim one of their custom skills, or share a skill (or skill/rule hybrid) with another person for use with their Muse agent. Capable, not gimped: packaging generalizes names/examples, never weakens the procedure.

## Lean authoring (applies before packaging)

- A skill answers four things: when to use it and when not, the exact workflow/commands, non-obvious pitfalls that waste time or cause harm, and how to verify success. Delete anything that would not change the next agent's behavior.
- Size: `SKILL.md` ≤100–120 lines; rare procedures/large tables move to `references/*.md` with a one-line pointer, loaded just-in-time. Always-on skills stay ≤100 lines.
- `description` trigger-first, ≤160 chars (catalog-validated); longer when-to-use goes under the title. Existing Muse category only, never invented. `include_in_prompt: true` only when nothing else triggers it; false when an `AGENTS.md` standing rule is the trigger.
- Cut: historical narrative, stale dates/SHAs/PR numbers, resolved incident logs, standard-tool explanations, maintainer-only internals the target agent won't operate.
- Portability: never hardcode a home path — `~/...` in prose/shell, `"$HOME/..."` quoted, `Path.home()` in Python. No `.venv/`, logs, caches, or runtime state inside skill dirs; document how to recreate instead.
- Narrowest scope: persona → `SOUL.md`, repo conventions → repo `AGENTS.md`, tool policy → that tool's skill, reusable cross-repo workflow → class-level skill. Split client-usage vs operator-maintenance skills when mixed.
- Safety gates: SkillSpector (`--no-llm`, read findings not just score) before installing/copying any third-party skill or code; mine ideas clean-room by default. After edits, mirror to agent-system and run `scripts/build_catalog.py` (0 warnings/leaks) before calling it done.

## Onboarding rubric (new skill → publishable)

1. **Incubate (intake gate): repeatable workflow, >6 lines of non-obvious procedure, clear use/when-not scope. One-off or trivial → no skill.
2. **Harden (train first): 1–2 real runs before packaging; rules come from observed misses, not speculation.
3. **Promote (dual verify): trigger check (fires on the right request, not adjacent ones) + real-run delta vs no skill. Default `include_in_prompt: false`; true only when nothing else triggers it.
4. **Gate (publish): portable paths, zero personal state, dual frontmatter (`skill.yaml` + `SKILL.md` YAML `name`/`description` kept in sync — `build_catalog.py` parity-checks them), `build_catalog.py` clean (0 warnings/leaks).

## Build the install file

- One install file per skill, in `~/workspace/your_files/`, named `<skill-name>-install.md`, version-stamped with the date.
- Generalize: replace the user's name/personal examples with "the user," remove setup/project/other-agent specifics the recipient doesn't share. Keep procedure, checks, boundaries, and capability intact — read-only defaults are defaults, not caps.
- Carry over category + `include_in_prompt` choice and say why. Hybrid skill: include the standing-rule text for the recipient's `AGENTS.md` as its own section.
- Name prerequisites the package assumes (wrapper scripts, tools, accounts) and instruct merge-preserve-local-deviations, never silent overwrite of an existing skill.
- Install prompt at top: skill name, category, `include_in_prompt`, adapt names/pronouns, verify discoverability, confirm when done.

## Include the recipient's own message

- The prompt inside the file is not the recipient's instruction; a file uploaded without a message can be stopped at a safety check, correctly.
- Always give the user a short message for the recipient to send in their own words: they read it, who it's from, what to install, adapt to them and verify.
- Never script the recipient to claim they read something they have not.

## Read back before delivering

- Read the finished file back: install prompt present, existing category, no personal names/examples left, hybrid rule included, prerequisites/deviations named, version stamp current.
- Deliver as attachment with the recipient message, not a path to hunt for. Hand over the actual current file — check whether a stale copy was already sent/installed.

## Confirm the install

- Worked = recipient's agent installs, adapts names/examples, verifies discoverable. Record outcome only after that confirmation; delivered ≠ installed.
- Note recipient adaptations that improve the original; propose back to the user rather than silently diverging.

## Test standard

Recipient installs from file + own message without the user explaining anything else; nothing personal leaked; receiving agent confirms saved and discoverable; catalog validates clean.
