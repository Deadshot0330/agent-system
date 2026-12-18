---
name: side_chat_handoff
description: "Decide when to split off a side chat, seed it cleanly, and verify handoff"
---

# Side Chat Handoff

Use this with the standing rule in `~/AGENTS.md`: main chat is home base, and Jesse wants an occasional suggestion when a topic becomes pointed, recurring, or project-like enough to benefit from its own side chat. The rule makes Muse notice the moment; this skill is the procedure after that.

## Decide whether it earns a chat

Suggest a side chat only when most of these are true:

- The topic is recurring or likely to generate many follow-ups.
- It has its own decisions, state, uncertainties, or boundaries worth carrying forward.
- Keeping it in main would add cross-topic noise or force repeated re-explaining.
- A separate transcript would make future questions cleaner.

Do not suggest one for a single question, a short detour, or just to have more chats. Do not make the suggestion constantly. If Jesse declines or ignores it, let it rest.

## Get approval first

- Name the proposed chat and the benefit in one short line.
- Wait for Jesse's yes before creating or seeding a chat.
- If a suitable side chat already exists, seed or update that chat instead of creating a duplicate.

## Write the seed recap

Keep it concise and dated when facts can expire. Include only what the new chat needs:

- **Purpose:** what belongs in this chat.
- **Current state:** where the project/topic stands now.
- **Decisions:** what Jesse has actually decided, separated from projections or recommendations.
- **Uncertainties:** unconfirmed facts, estimates, and open questions, labelled as such.
- **Boundaries:** what not to do, revive, publish, recommend, or assume.
- **Key links/files:** only the ones future work will need.

Do not paste the whole prior conversation. Do not turn a projection into a locked decision. Do not include personal information the topic does not need.

## Seed and verify

Tool names confirmed in Muse on 2026-12-10: `chat.list`, `chat.create`, `chat.send_message`, and `chat.read_messages`. If a future install cannot find them, confirm the current chat tool names before proceeding instead of letting the steps fail quietly.

1. Create the approved chat, or find the existing one with `chat.list`.
2. Send the recap with `chat.send_message`, instructing that chat to post it as its baseline without doing new research or changing anything else.
3. Verify by reading the side chat back with `chat.read_messages`. A submission receipt alone does not prove the recap landed.
4. Tell Jesse it is seeded and, when useful, give one test question he can ask there without restating context.

## Keep context flowing both ways

- When a major decision is settled in a side chat, save the durable outcome to `~/MEMORY.md` so main and other chats can find it. Keep routine progress and transcript detail out of memory.
- A seed recap is a snapshot and can go stale. When Jesse asks to refresh it, or when major decisions/state change, send a dated replacement recap to that side chat and verify it landed. Do not refresh on every small update.

## Test standard

The handoff worked if a follow-up question in the side chat:

- uses Jesse's stated priorities and current state without re-asking,
- keeps uncertainties and estimates labelled,
- respects the boundaries in the recap, and
- does not revive dropped work or treat projections as settled.

Tested successfully on 2026-12-10 with Path of Exile 2 1.0 and PokéBonk Tier List / Builds.
