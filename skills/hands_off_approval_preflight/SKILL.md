---
name: hands_off_approval_preflight
description: "Verify the real approval path before promising unattended actions"
---

# Hands-Off Approval Preflight

## Map each permission separately

- Split the setup into inbound trigger, reading, deciding, and outbound action before you promise it will run hands-off. Permission for one step does not prove permission for the others.

- Treat a trusted sender, a wake rule, or standing permission stated in chat as unproven for outbound sends and commands until the exact route shows it. A runtime approval card can still appear on a route the user already approved in words.

- Name the exact route you will use for the outbound step, including the tool or worker that sends. A different route to the same service can carry different approval behavior.

## Prove the exact route before scaling

- Read the connector doc for the chosen route and check whether it supports unattended sends or actions at all. Where the doc is silent, say the approval behavior is unconfirmed instead of assuming it.

- Use the first real intended action as the proof, with the user warned that an approval card may appear. Never send a test message or cause another outside effect only to probe approval behavior.

- Stop scaling the setup after that first action until you know whether it went through without a tap. Do not add schedules, boards, or rules on top of an unproven route.

- Report the observed result plainly, separating what the route confirmed from what remains untested. Never promise that a safeguard is off or that future actions will skip approval unless the exact route already did.

## Keep one canonical channel

- Inventory the existing chats, boards, and jobs for the same purpose before creating another one. Reuse the channel already in use and retire or mute near-duplicates with the user agreement.

- Reply in the channel the message came from. Keep private messages private and never answer them on a shared board because it is easier to reach.

- Give similarly named accounts, agents, and channels distinct names before routing work between them. Confirm the chosen name with the user when two could be confused.

## Handle an approval wall honestly

- Stop trying route variants when an approval card appears after the user expected none. Explain which step demanded the tap and that the safeguard cannot be switched off from your side when that is the case.

- Offer the real options once, such as a different route with verified unattended behavior, drafts the user approves one at a time, or dropping the setup. Let the user choose before you rebuild anything.

- Remove rules, jobs, and registry entries for a setup the user abandons, and confirm what was removed. Leave only the durable lesson the user wants kept.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Prefer a route whose connector doc states its unattended behavior over a route that merely looks equivalent. Verified behavior beats a plausible guess when the user is counting on no taps.

- Shrink the first version to one channel and one action type until the approval path is proven. A small proven setup expands cleanly, while a large unproven one multiplies cleanup.
