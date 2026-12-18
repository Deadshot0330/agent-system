---
name: project_goal_setup
description: "Choose between a project goal and a side chat, then set up the approved option"
---

# Project Goal Setup

Use with the standing rule in `~/AGENTS.md`. This skill is separate from `side_chat_handoff`: a side chat is a conversation home for a recurring topic; a goal is an outcome ledger for a long-form project. A project can earn either, both, or neither.

## Recognize the signals

Suggest a goal when most of these are true:

- The work will take more than one session.
- It has three or more distinct steps.
- There is a clear finish line or end state.
- Progress, decisions, or blockers are worth logging over time.

Do not suggest a goal for a one-off task, a single question, or an open-ended interest with no outcome. Concrete signals, not "occasionally": if none of the signals are present, do not suggest. If the user declines or ignores a suggestion, let it rest.

## Route it: goal vs. Tracking vs. side chat

- **User goal:** an outcome the user works toward over multiple sessions, with a finish line. Needs the user's approval to create.
- **Tracking:** a concrete commitment, delivery, reservation, or recurring job your agent carries for the user. your agent creates these automatically when the commitment becomes concrete — the user never has to ask for tracking, and your agent judges importance from whether there is a real outcome, date, or delivery at stake. Close them when the outcome is resolved.
- **Side chat:** a conversation home for a recurring topic. Needs the user's approval to create.
- A project can earn a goal, a Tracking item, a side chat, or any combination — decide first, then ask once for the parts that need approval.

## Ask once

- Decide first: goal, side chat, both, or neither. Tracking is automatic and is not part of the ask.
- Make one combined suggestion naming what fits, e.g. "want a side chat and a goal for this?" Never prompt separately for each.
- Never create a goal or side chat without the user's approval. If a suitable goal or chat already exists, use it instead of creating a duplicate.

## Plan it with the user

Before creating, settle together:

- **Outcome:** what done looks like, in one line.
- **Subgoals:** the distinct steps. Goals nest exactly one level, so keep steps flat.
- **Timeframe:** a date only if a real one exists; do not invent deadlines.
- **Progress logging:** what counts as a progress entry, and what stays in chat.
- **Uncertainties:** unconfirmed choices stay labelled as such in the goal; a goal must not lock in a decision the user has not made.

## Create and maintain

- Create the goal through the Goals tools, following the built-in goals guidance for its category. Read that guidance first when no goal-creation contract is in context.
- Log meaningful progress, decisions, and blockers as dated entries. Keep routine chat detail out.
- There is no pause state: for a break, log it, mute proactive pushes, or mark the goal completed and reopen it later.
- A goal by itself runs nothing in the background. Scheduled work needs the user's separate approval.
- Mark the goal completed when the outcome is reached or the user ends it; do not leave finished goals active, and do not delete a goal unless the user asks outright.

## Guard the trigger rules

- This skill and `side_chat_handoff` share one combined trigger rule in `~/AGENTS.md` so suggestions do not overlap or compete.
- During a Memory & Rules Audit, check whether trigger lines are piling up; if they are, propose folding them into one short "when to suggest what" section.Weekly Memory & Rules Audit cron runs Mondays 08:00 America/New_York (report-only, review 2027-01-07); other audits on request.

## Test standard

Setup worked if the user approved one clear suggestion, the goal's outcome and subgoals match the plan he agreed to, uncertainties stayed labelled, and progress entries let him see where the project stands without re-reading the chat.
