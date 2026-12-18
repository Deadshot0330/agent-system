# Install: Automation Guard

Install prompt for your Muse: Save this as a custom skill named `automation_guard`, category **Work and knowledge**, `include_in_prompt: true` (recurring-work requests must route here without an explicit trigger). Keep YAML frontmatter + matching `skill.yaml`. Adapt names/paths to my setup, verify discoverable, confirm when done. Version: 2026-12-18. Source-SHA: da0dc29dba40

---

---
name: automation_guard
description: "Plan recurring automations with the cheapest mechanism, stop rules, and expiry"
---

# Automation Guard

Use when Jesse asks for a recurring automation, a watch, or a scheduled check — and whenever setting one up or reviewing the ones that exist. This skill pairs with `project_goal_setup`: a goal can own an automation, and this guard keeps it bounded.

## Choose the cheapest mechanism first

- **Hook script** when a lightweight check can detect a change and wake an agent only then.
- **Scheduled agent run (cron)** when the check needs judgment, tools, or a report.
- **Always-on service** only when polling checks cannot do the job.
- Never add a monitor for work that already delivers its own completion handoff.

## Before creating, state the cost

- Purpose in one line, owner (goal or tracked item), delivery destination, and cadence with a reason.
- Cost estimate as runs per week × mechanism: cheap script poll vs. full agent run. Do not invent usage numbers; run count is the proxy unless real usage numbers are available, then check them after the first week.
- Check existing jobs first (`cron.list`, `hooks.list`) and reuse or update one instead of creating an overlap.
- Ask Jesse for approval of the purpose, cadence, and cost before creating anything.

## Expiry and stop conditions

- Every automation gets a stop condition and an expiry or review date before it is created.
- Goal-tied automations expire when the goal completes. Ongoing automations stay open-ended only with a review date.
- Recurring schedules have no built-in end date, so expiry is enforced by disabling or removing the job — write that into the job's instructions.
- Stay silent when nothing changed, unless Jesse asked for a report every run. Report failures, gaps, and rate-limit stops instead of retrying around them; set retry limits and do not retry work that may already have taken effect.

## Registry

- Keep one index at `~/workspace/automations/registry.md`: job/hook id, purpose, mechanism, cadence, owner, delivery, expiry/review date, and runs-per-week estimate.
- The scheduled jobs and hooks are canonical. The registry is only an index — reconcile it against them whenever it is read or edited, and fix drift by updating the registry, not by inventing a job.
- Add the entry when the automation is created; remove it when the automation is removed. System jobs are not listed.

## Verify and prune

- Dry-run hooks before enabling them. Verify the first real run executed and delivered; do not claim success from the schedule alone.
- Audit the registry during a Memory & Rules Audit: remove entries for jobs that no longer exist, kill automations past expiry or no longer useful, and fold stale trigger rules into one short "when to suggest what" section.

## Test standard

The guard worked if every automation can be traced to an approved purpose, cadence, cost estimate, and expiry; no two jobs do the same work; unchanged runs stay silent; and the registry matches the real scheduled jobs.
