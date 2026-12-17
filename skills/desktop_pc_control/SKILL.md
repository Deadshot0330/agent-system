# Desktop PC Control

Drive Jesse's Windows PC via Muse desktop Computer use. Routing tiers live in `~/AGENTS.md`; this skill is the how, not the when.

## Scope gate
Use only when CLI/local files, Cloud Browser, and Brave Extension cannot do it: native Windows apps (Gemini app), multi-monitor window layout, canvas/drag UIs (Excalidraw).

## Monitor map (verified 2026-12-17, all scale 1.0, no mixed DPI)
- 1 Left portrait 1080x1920, bounds x -1080..0, y -402..1518
- 2 Main 2560x1440 170Hz, x 0..2560, y 0..1440 (work area to 1392)
- 3 Top 1920x1080, x 348..2268, y -1080..0
- 4 Right portrait 1080x1920, x 2560..3640, y -556..1364 — Brave guide/trade home
Jesse preference (2026-12-17): Muse desktop app and Gemini desktop app open smaller on main monitor, not top. Do not move them to top monitor unless Jesse asks.
Window frames are physical pixels, origin main top-left. set_window_frame must lie on one monitor. Personal coordinates stay in skills/, never install/.

## Workflows v1
1. Gemini/Neon brief: activate Gemini, screenshot verify notebook + model tier, paste brief, verify pasted text landed before Return, wait for generation completion before clicking Copy, read reply via observation/Copy button, stop for Jesse. 1-shot only.
2. Window/monitor layout: list_windows, activate, set_window_frame to target monitor, verify frame in receipt.
3. Canvas/drag: activate, screenshot, tool click by label/coordinate, drag with shift for constrained shapes; Undo-on-error-only, never as default verify step.

## Reliability rules (verified 2026-12-17)
- Element observations go stale fast in Gemini/Mobalytics (placeholder flicker): screenshot + coordinate click fallback.
- Multi-line clipboard paste works, clipboard restored after; never log Jesse's pre-existing clipboard contents during restore. Paste receipt may say unverified while text is in field — check observation, then Return separately.
- Gemini readback: Copy/Copy code button + clipboard.read only. Double-click/drag text selection + Ctrl+C does not take.
- open_app url: Edge/Chrome only; Brave via browser.navigate strictly for Jesse-authorized canvas/window-layout tasks, never ungranted Brave tabs.
- Activate before input; foreground-only; if Jesse is using mouse/keyboard, stop and report. End session when done.

## Hard guardrails
- Never read/click ungranted Brave tabs via Desktop (extension isolation is not to be bypassed).
- 1-shot Neon: send, read reply, stop. Never auto-reply/loop.
- No Desktop/Live Browser in swarm/subagents.
- Screenshot privacy: window only, never whole screen; no screenshots of password managers/2FA/banking/private DMs; do not repeat private window titles beyond task.
- Never close Jesse's pre-existing windows/tabs. Commit gate: buy/save/send-external/login/destructive-OS = Jesse.
