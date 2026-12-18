---
name: live_market_budgeting
description: "Price Path of Exile 2 trade buy lists against verified currency holdings"
---

# Live Market Budgeting

Built for Path of Exile 2 trade (exalted/chaos/divine, gold fees, Instant Buyout) — not general marketing or retail shopping. The budgeting rules generalize to any live player market, but PoE2 is the home case.

## Verify holdings before pricing the plan

- Take the user's stated counts as ground truth. A count the user gives beats any reading of icons, stacks, or thumbnails in a screenshot.

- Ask for the count when a screenshot is the only source and any stack identity or size is ambiguous. Never infer that a stack is a high-value currency from its icon alone.

- Restate the holdings you are budgeting against, in each currency, before the buy list. A wrong holdings line is then visible before money moves.

## Convert every currency before ranking

- Convert every price and every holding into one base currency at a current rate before comparing, ranking, or totaling.

- Treat a price of one unit of an alternate currency as unpriced until converted. One unit of a scarce currency can cost more than a large stack of the base currency.

- Exclude or flag listings priced in a currency the user does not hold when converting first would cost more than the base-currency listings.

## Price from selectable listings, not averages

- Base each buy or defer call on currently selectable listings for the exact variant, roll range, and level or condition the user needs. Filter to the purchase mode the user accepts, such as instant buyout over seller-contact listings.

- Label guide prices, averages, and percentile estimates as planning estimates. Never let an estimate carry a buy, defer, or affordability verdict on its own.

- Check the next few listings above the floor, not only the cheapest. A lone floor copy that sells fast does not support a budget built on its price.

- Recheck a specific listing before sending the user to buy it when time has passed or the market is moving. Report a sold listing as sold and name the current replacement price.

## Recompute after every step

- Recompute the remaining budget after each purchase, sale, or conversion, and restate it before the next recommendation. Do not carry a starting total through a multi-item session.

- Flip a buy or defer call openly when a live price contradicts the estimate behind it. Name the old estimate, the live price, and what changes in the order.

- Keep a buffer for the remaining items instead of spending to zero on early ones. Say what the buffer is meant to cover.

- Work in the market tab or tool the user already has open when they point you at it, and reuse that tab for follow-up searches instead of opening duplicates.

## Present the plan

- Show holdings, conversion rates, each item at its live converted price, the total, and the remainder in one place. The user should be able to check the arithmetic at a glance.

- Separate what is verified live from what is still estimated, and say when each live price was checked.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Sell or convert holdings the plan does not need before buying, when that closes a budget gap without a worse exchange rate than buying directly.

- Relax one filter at a time, such as a roll threshold, when the exact variant has no affordable live copies. Show the price drop each relaxation buys so the user chooses the tradeoff.
