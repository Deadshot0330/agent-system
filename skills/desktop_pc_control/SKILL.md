---
name: desktop_pc_control
description: "Control Jesse's Windows PC for native apps, monitor layouts, and canvas UIs"
---

# Desktop PC Control

Drive the user's Windows PC via Muse desktop Computer use. Routing tiers live in `~/AGENTS.md`; this skill is the how, not the when.

## Scope gate
Use only when CLI/local files, Cloud Browser, and Brave Extension cannot do it: native Windows apps (Gemini app), multi-monitor window layout, canvas/drag UIs (Excalidraw).

## Monitor map (template — fill in your own)
Record each monitor: position, resolution/refresh, physical-pixel bounds, scale/DPI, and what lives there. Window frames are physical pixels, origin main top-left; set_window_frame must lie on one monitor. Keep your real coordinates in your local skill copy, never in shared install packages.

## Workflows v1
1. Gemini/Neon brief: activate Gemini, screenshot verify notebook + model tier, paste brief, verify pasted text landed before Return, wait for generation completion before clicking Copy, read reply via observation/Copy button, stop for the user. 1-shot only.
2. Window/monitor layout: list_windows, activate, set_window_frame to target monitor, verify frame in receipt.
3. Canvas/drag: activate, screenshot, tool click by label/coordinate, drag with shift for constrained shapes; Undo-on-error-only, never as default verify step.

## Reliability rules (verified 2026-12-17)
- Element observations go stale fast in Gemini/Mobalytics (placeholder flicker): screenshot + coordinate click fallback.
- Multi-line clipboard paste works, clipboard restored after; never log the user's pre-existing clipboard contents during restore. Paste receipt may say unverified while text is in field — check observation, then Return separately.
- Gemini readback: Copy/Copy code button + clipboard.read only. Double-click/drag text selection + Ctrl+C does not take.
- open_app url: Edge/Chrome only; Brave via browser.navigate strictly for user-authorized canvas/window-layout tasks, never ungranted Brave tabs.
- Activate before input; foreground-only; if the user is using mouse/keyboard, stop and report. End session when done.

## Hard guardrails
- Never read/click ungranted Brave tabs via Desktop (extension isolation is not to be bypassed).
- 1-shot Neon: send, read reply, stop. Never auto-reply/loop.
- No Desktop/Live Browser in swarm/subagents.
- Screenshot privacy: window only, never whole screen; no screenshots of password managers/2FA/banking/private DMs; do not repeat private window titles beyond task.
- Never close the user's pre-existing windows/tabs. Commit gate: buy/save/send-external/login/destructive-OS = the user.
