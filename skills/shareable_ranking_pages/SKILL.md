---
name: shareable_ranking_pages
description: "Keep shareable pages, recaps, images, and links on one verified version"
---

# Shareable Pages and Handoff Files

## Freeze one canonical version

- Name the single canonical version before editing. Treat the chat summary, the page, any image or screenshot and the public link as separate copies that can each be stale.

- List every correction or reversal since the last delivered version before applying new ones. State each reversal plainly in the delivery instead of letting the new version silently contradict an earlier claim.

- Check the full set of rows or entries, not only the ones being changed. Confirm nothing is missing, duplicated, left unranked by accident or carrying a score from an older pass.

- Keep every label consistent everywhere it appears. Use the same category names, score labels and tier labels in the summary, the page headings, the chips and the detail panels.

- Mark estimated scores as estimates wherever they are shown. Flag unconfirmed entries as unconfirmed rather than giving them the same precision as sourced ones.

## Read sources completely before claiming a gap

- Inspect source images, tables and linked detail pages before saying information is missing. Text extraction alone can miss content that only appears in an image.

- Separate sourced values from derived or estimated ones. Say which figures were calculated or inferred and never present a derived value as published data.

- Check eligibility and availability constraints before recommending an option. Confirm the option can actually occur for the case at hand instead of assuming a general pool applies.

- Give a short decision rule for unfamiliar options the user may meet live. Cover what to take, what to skip and the one check that separates them.

## Edit without regressions

- Record the features that must survive the edit before starting a style, mobile or cleanup pass. Include copy and import actions, search, filters and any control the user relies on.

- Keep the requested scope. Do not add trackers, personal details or extra sections to a page meant for sharing, and remove fluff instead of restating the same verdict in several places.

- Verify the edited page at a mobile width as well as desktop. Check alignment of score and rank columns, tap target size and whether heavy blur, shadow or animation effects cause lag.

- Recheck the must-survive features after the pass. Restore any control the cleanup removed before delivering.

## Verify and deliver one version

- Compare the final chat summary against the final page row by row for the entries discussed. Fix any place where the summary and the page disagree before sending either.

- Say explicitly whether the public link serves the new version or the previous one. Editing a page does not update its shared link, so re-share when the user wants the link current and confirm the state either way.

- Deliver a short change list with the link. Name what changed, what was reversed and what remains unconfirmed.

## Supersede handoff copies cleanly

- Apply this section whenever a file meant for someone else is patched or revised after an earlier copy was shown, attached or sent. The copy on disk, the copy the user attached elsewhere and the copy the recipient already holds are three separate versions until reconciled.

- Verify the patch in the exact outgoing file before claiming it landed. Read back or diff the changed lines in that file, since a correct edit in one copy does not prove the attached or sent copy carries it.

- Re-attach the current files in the same message that announces the revision. Never tell the user to fetch them from a folder or path, and name which earlier version they supersede.

- Check whether the stale copy was already sent or installed before calling the handoff done. When it was, give the user a short replacement message saying to use the new files instead and to recheck anything installed from the old ones, especially where the old copy said overwrite and the new one says merge or preserve local changes.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask an independent reviewer or a second source to check the ranking before delivery when the stakes are a launch decision. Outside review catches stale rows and missed changes that self review repeats.

- Keep one living page and update it in place rather than creating a new page per revision. A single artifact makes version drift visible instead of multiplying copies.
