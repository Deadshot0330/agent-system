# Memory & Rules Audit

Use when Jesse asks for a memory/rules audit. The standing rule in `~/AGENTS.md` triggers it; this skill is the procedure.Weekly Memory & Rules Audit cron runs Mondays 08:00 America/New_York (report-only, review 2027-01-07); other audits on request.

## Inventory first

- Measure `~/MEMORY.md`, `~/AGENTS.md`, and `~/USER.md` (bytes and lines) and list custom skills with their category and `include_in_prompt` setting.
- Find the longest entries. A few project bullets taking a large share of `MEMORY.md` is the usual bloat pattern: layered history stacked in one bullet, with superseded states still readable as current.
- Check each fact has one home: durable facts and preferences in `~/MEMORY.md`, working rules in `~/AGENTS.md`, identity/communication profile in `~/USER.md` with a pointer instead of duplicated context. Flag duplicates and drift between files.

## Check for stale, contradictory, expiring

- Entries that contradict themselves or each other, including an old state and its replacement in the same bullet.
- Dated entries whose date has passed or is about to: launches, expiries, "current state" snapshots, blockers, and anything labelled temporary, pending, or unconfirmed.
- Rules duplicated across files, template text left in rules files, and skills using invented categories or an `include_in_prompt` setting that does not match how they are triggered.
- Label unconfirmed claims as unconfirmed. Verify size or state claims against the actual files; do not repeat a threshold or mechanism nobody has observed.

## Propose, then wait

- Present findings with proposed fixes grouped so Jesse can approve all or part. Change nothing before his approval.
- For expiring entries, prefer one refresh after the date passes over editing twice.
- Before trimming project history, verify it survives somewhere retrievable: dated daily memory notes, the relevant side chat seed, or a goal/reference file. If it does, trim to current state, boundaries, and a pointer. If it does not, propose where it moves first.
- If Jesse wants something forgotten rather than trimmed, route that through the forget workflow instead of manual deletion.

## Apply and verify

- Apply only the approved fixes. Fix the single wrong entry rather than resetting a file.
- Verify from fresh state: new file sizes, no leftover fragments of trimmed entries, rules still present in their one home, skills still discoverable.
- Report before/after sizes and anything deliberately left for a later date.
- Record the audit run and any candidate-status change only after fixes are approved, folded into an existing entry where possible rather than adding bloat mid-audit.

## Test standard

The audit worked if Jesse can approve fixes from the findings alone, every trimmed fact is either still retrievable or explicitly dropped with his OK, no file duplicates another's job, and the verified sizes show the bloat actually went down.
