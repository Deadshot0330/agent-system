---
name: ui_toolkit
description: "Select a lean UI and UX toolkit for Muse web builds"
---

# UI Toolkit

## Choose the smallest useful stack

- Start from the artifact stack that already works. Prefer lightweight custom HTML and CSS for one-off pages when it gives the same result with less weight.

- Add a library only for a concrete need such as accessible dialogs, complex animation, drag and drop, charts, or a command menu. Do not install a full toolkit by default.

- Keep the visual direction modern and readable. Use glass surfaces sparingly, tasteful card movement, and background motion that stops when idle.

- Respect reduced motion. Keep tap targets comfortable, text readable, and layouts fluid from phones to wide monitors.

## Core tools

- Use Tailwind CSS for responsive layout when the build already uses a utility CSS workflow.

- Use Radix UI primitives for accessible interactive components. Use shadcn/ui patterns when the build uses React and needs customizable ready-made components.

- Use Lucide for consistent icons. Do not use emoji as interface icons.

- Use Motion for layout and interaction animation when CSS transitions are not enough.

- Use Floating UI for tooltips, popovers, and other positioned overlays.

- Use Sonner for toast notifications in React builds.

## Situational tools

- Use Excalidraw for hand-drawn style wireframes and early layout exploration.

- Use Magic UI selectively for animated accents such as glowing borders. Avoid stacking several decorative effects on one page.

- Use cmdk when the product truly needs a searchable command menu.

- Use Embla Carousel for swipeable galleries.

- Use dnd kit for drag and drop card reordering.

- Use Recharts for interactive charts in React builds.

- Use Storybook only for a reusable component library or a large app with many component states. Skip it for most one-off Muse pages.

- Verify UI UX Pro Max before relying on it. Treat automated design-system output as a draft and check contrast, spacing, typography, and component states by hand.

## Test the result

- Use axe-core to find accessibility issues. Fix keyboard focus, labels, contrast, and dialog behavior before delivery.

- Use Playwright to test important flows across browser engines and viewport sizes when the build setup supports it.

- Check mobile scroll performance. Reduce backdrop blur, layered shadows, and continuous animation on repeated cards when they cause lag.

- Verify the core click path after every cleanup pass. Confirm search, filters, panels, copy actions, and other must-survive controls still work.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Prototype the layout and interaction model before adding animation. Motion should clarify state changes rather than decorate every element.

- Reuse the existing page system when updating a site. Change one layer at a time so visual regressions are easy to isolate.

## Websites

- Use the source post at https://x.com/okapi_fukugyo/status/2128270720874758226 only as the original tool list. Verify each library from its own repository before installing or recommending it.

- Check UI UX Pro Max at https://github.com/nextlevelbuilder/ui-ux-pro-max-skill, Excalidraw at https://github.com/excalidraw/excalidraw, shadcn/ui at https://github.com/shadcn-ui/ui, and Radix UI at https://github.com/radix-ui/primitives.

- Check Tailwind CSS at https://github.com/tailwindlabs/tailwindcss, Lucide at https://github.com/lucide-icons/lucide, Motion at https://github.com/motiondivision/motion, and Magic UI at https://github.com/magicuidesign/magicui.

- Check Floating UI at https://github.com/floating-ui/floating-ui, cmdk at https://github.com/dip/cmdk, Sonner at https://github.com/emilkowalski/sonner, and Embla Carousel at https://github.com/davidjerleke/embla-carousel.

- Check dnd kit at https://github.com/clauderic/dnd-kit, Recharts at https://github.com/recharts/recharts, Storybook at https://github.com/storybookjs/storybook, axe-core at https://github.com/dequelabs/axe-core, and Playwright at https://github.com/microsoft/playwright.
