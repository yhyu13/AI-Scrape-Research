# Website-Building Agent Skills

A curated index of `SKILL.md`-format agent skills that help AI coding agents build websites and frontend UIs. Every entry is verified against its primary source (the GitHub repo / official docs page that owns the skill) and carries a source URL, author/platform, install command, and a note on why it matters for website building.

## Method

Sourced by (1) fetching the primary repos directly — Anthropic's `anthropics/skills`, Vercel Labs' `vercel-labs/agent-skills`, `vercel-labs/next-skills` (now migrated into `vercel/next.js`), and the official shadcn/ui docs — and (2) cross-checking candidate skills found in directories (`agenticskills.io`, `finfin/awesome-frontend-skills`, `VoltAgent/awesome-agent-skills`, `kodustech/awesome-agent-skills`) against their owning GitHub repos via the GitHub API. Roundup sites were used only as pointers; the "Source" URL on every entry is the primary repo/page.

---

## Design / UI

**frontend-design** — Pushes the agent toward a distinctive, opinionated visual identity (deliberate palette/typography/layout, one justified aesthetic risk) instead of the generic "AI slop" cream-background/serif look.
- Source: https://github.com/anthropics/skills/tree/main/skills/frontend-design
- Author: Anthropic (official)
- Install: `npx skills add anthropics/skills --skill frontend-design`
- Significance: Directly attacks the single biggest failure mode of AI-generated websites — templated, same-looking output — by encoding a design-lead process (brainstorm → token system → wireframe → self-critique).

**web-artifacts-builder** — Scripts the full React 18 + TypeScript + Vite + Tailwind + shadcn/ui setup and bundles the result into a single self-contained HTML file.
- Source: https://github.com/anthropics/skills/tree/main/skills/web-artifacts-builder
- Author: Anthropic (official)
- Install: `npx skills add anthropics/skills --skill web-artifacts-builder`
- Significance: Collapses 30+ minutes of scaffolding into two commands, producing stateful multi-component UIs (dashboards, wizards) that ship as one shareable artifact.

**web-design-guidelines** — Audits UI code against 100+ web-interface rules across accessibility, forms, animation, typography, images, performance, dark mode, and touch.
- Source: https://github.com/vercel-labs/agent-skills/tree/main/skills/web-design-guidelines
- Author: Vercel Labs (official)
- Install: `npx skills add vercel-labs/agent-skills --skill web-design-guidelines`
- Significance: A QA gate for website building — catches a11y violations, missing focus states, layout thrashing, and i18n mistakes before they ship.

**ui-ux-pro-max** — Design-intelligence reference: 50+ UI styles, 161 color combinations, 57 font pairings, 99 UX principles, and 25 chart types, queryable by design-system/domain/stack.
- Source: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- Author: nextlevelbuilder
- Install: `npx skills add nextlevelbuilder/ui-ux-pro-max-skill`
- Significance: A large structured design vocabulary the agent can pull from to make concrete, non-default styling choices on demand.

**frontend-design (Impeccable)** — A hardened fork of Anthropic's frontend-design that adds curated anti-patterns across typography, color, layout, and motion.
- Source: https://github.com/pbakaus/impeccable
- Author: Paul Bakaus (pbakaus)
- Install: `npx skills add pbakaus/impeccable --skill frontend-design`
- Significance: Layers concrete "what not to do" rules on top of the design-lead process, giving the agent sharper self-critique for production-grade UI.

---

## React / Next.js Framework Best Practices

**react-best-practices** — React and Next.js performance optimization guidelines from Vercel Engineering: 40+ rules across 8 impact-prioritized categories (waterfall elimination, bundle size, server-side perf, re-render optimization, etc.).
- Source: https://github.com/vercel-labs/agent-skills/tree/main/skills/react-best-practices
- Author: Vercel Labs (official)
- Install: `npx skills add vercel-labs/agent-skills --skill react-best-practices`
- Significance: The canonical performance rulebook for React/Next.js sites; the highest-signal guardrail against slow client bundles and data-fetching waterfalls.

**Next.js skills (next-best-practices / next-cache-components)** — Next.js conventions and cache-component workflow skills, now maintained inside the framework repo so they stay version-matched (previously `vercel-labs/next-skills`).
- Source: https://github.com/vercel/next.js/tree/canary/skills
- Author: Vercel / Next.js team (official)
- Install: `npx skills add vercel/next.js` (e.g. `--skill next-cache-components-optimizer`)
- Significance: Notable migration — `next-best-practices` is no longer a standalone skill (its knowledge now ships via bundled docs + auto-generated `AGENTS.md`/`CLAUDE.md` in Next.js 16.3+), a signal for how framework teams are moving skill knowledge into the toolchain.

**composition-patterns** — React composition patterns that scale: compound components, state lifting, internal composition — avoiding boolean-prop proliferation and prop drilling.
- Source: https://github.com/vercel-labs/agent-skills/tree/main/skills/composition-patterns
- Author: Vercel Labs (official)
- Install: `npx skills add vercel-labs/agent-skills --skill composition-patterns`
- Significance: Teaches the component-API design that keeps a growing site's component library clean and reusable.

**react-view-transitions** — Implements smooth native-feeling animations with React's View Transition API (`<ViewTransition>`, `addTransitionType`, shared-element transitions, Next.js `transitionTypes` on `next/link`).
- Source: https://github.com/vercel-labs/agent-skills/tree/main/skills/react-view-transitions
- Author: Vercel Labs (official)
- Install: `npx skills add vercel-labs/agent-skills --skill react-view-transitions`
- Significance: The reference guide for page-transition polish and list-to-detail morphing in App Router apps.

**react-doctor** — Scans a React codebase for security, performance, correctness, and architecture issues, outputting a 0–100 score with actionable diagnostics.
- Source: https://github.com/millionco/react-doctor
- Author: Million (millionco)
- Install: `npx skills add millionco/react-doctor --skill react-doctor`
- Significance: A concrete, score-based health check for React websites — useful as a pre-ship audit step.

**frontend-ui-engineering** — Component architecture, design systems, state management, responsive design, and WCAG 2.1 AA accessibility; auto-triggers when building or modifying user-facing interfaces.
- Source: https://github.com/addyosmani/agent-skills
- Author: Addy Osmani (addyosmani)
- Install: `npx skills add addyosmani/agent-skills --skill frontend-ui-engineering`
- Significance: A broad, senior-engineer-level frontend playbook from a leading web-performance figure; good default context for any UI-building task.

---

## Component Libraries

**shadcn** — Official skill that gives the agent project-aware shadcn/ui knowledge: reads `components.json`, runs `shadcn info --json`, and enforces composition rules (FieldGroup forms, semantic colors, base-specific APIs).
- Source: https://ui.shadcn.com/docs/skills
- Author: shadcn (official; source at https://github.com/shadcn-ui/ui/tree/main/skills/shadcn)
- Install: `npx skills add shadcn/ui` (or `pnpm dlx skills add shadcn/ui`)
- Significance: The model for a first-party component-library skill — project detection + context injection + pattern enforcement so generated code is correct on the first try.

**shadcn-skills** — Two community skills: discover 1,500+ existing ecosystem components before building custom, and review custom components against shadcn design patterns and theme styles (Vega, Nova, Maia, Lyra, Mira).
- Source: https://github.com/mattbx/shadcn-skills
- Author: mattbx
- Install: `npx skills add mattbx/shadcn-skills --skill shadcn-component-discovery`
- Significance: Prevents reinventing components that already exist and enforces visual consistency across shadcn themes.

**tailwind-design-system** — Tailwind v4 CSS-first design-system construction: `@theme` config, CVA components, compound components, dark mode, native CSS animations.
- Source: https://github.com/wshobson/agents
- Author: wshobson
- Install: `npx skills add wshobson/agents --skill tailwind-design-system`
- Significance: Bridges Tailwind utility work into a maintainable, token-driven design system — the backbone of any multi-page site.

---

## Testing / Debugging for Web

**webapp-testing** — Tests local web apps with Python Playwright; includes a `with_server.py` helper and a reconnaissance-then-action pattern.
- Source: https://github.com/anthropics/skills/tree/main/skills/webapp-testing
- Author: Anthropic (official)
- Install: `npx skills add anthropics/skills --skill webapp-testing`
- Significance: The official pattern for having the agent actually drive and verify a website it built, rather than just emit code.

**agent-browser** — Fast, persistent browser automation CLI with 15+ command categories (navigation, snapshots, interactions, extraction, screenshots, JS eval); headless, headed, or remote cloud browsers.
- Source: https://github.com/vercel-labs/agent-browser
- Author: Vercel Labs (official)
- Install: `npx skills add vercel-labs/agent-browser --skill agent-browser`
- Significance: A persistent-browser substrate that lets an agent inspect and interact with a running site during development and debugging.

**playwright-best-practices** — Playwright E2E, component, API, visual-regression, and accessibility testing best practices.
- Source: https://github.com/currents-dev/playwright-best-practices-skill
- Author: Currents.dev
- Install: `npx skills add currents-dev/playwright-best-practices-skill`
- Significance: Best-practice guidance for writing robust browser tests that cover a site's critical flows and a11y.

**web-quality** — Optimizes web quality based on Lighthouse and Core Web Vitals (performance, WCAG 2.2 accessibility, SEO, best practices; 150+ audit rules), supporting React, Vue, Angular, Svelte, Next.js, Nuxt, and Astro.
- Source: https://github.com/addyosmani/web-quality-skills
- Author: Addy Osmani (addyosmani)
- Install: `npx skills add addyosmani/web-quality-skills`
- Significance: A framework-agnostic, metric-driven quality bar (CWV + Lighthouse) for shipping fast, accessible sites.

**chrome-devtools** — Expert-level browser automation and debugging via the Chrome DevTools Protocol: navigation, interaction, console/network inspection, JS evaluation, performance tracing, and Core Web Vitals analysis.
- Source: https://github.com/github/awesome-copilot
- Author: GitHub (github/awesome-copilot community)
- Install: `npx skills add github/awesome-copilot --skill chrome-devtools`
- Significance: Gives the agent deep CDP access for real-time debugging and perf profiling of a running frontend.

---

## Deployment

**vercel-deploy-claimable** — Deploys an app/site to Vercel instantly from conversation, auto-detecting 40+ frameworks; returns a live preview URL and a claim URL to transfer ownership.
- Source: https://github.com/vercel-labs/agent-skills/tree/main/skills/vercel-deploy-claimable
- Author: Vercel Labs (official)
- Install: `npx skills add vercel-labs/agent-skills --skill vercel-deploy-claimable`
- Significance: Closes the loop from "build a website" to "ship a live URL" without leaving the agent conversation.

**vercel-optimize** — Audits a Vercel project for cost, performance, reliability, caching, function usage, and billing opportunities, investigating only the routes/files its metrics point to.
- Source: https://github.com/vercel-labs/agent-skills/tree/main/skills/vercel-optimize
- Author: Vercel Labs (official)
- Install: `npx skills add vercel-labs/agent-skills --skill vercel-optimize`
- Significance: Post-deploy cost/perf optimization — the operational companion to the build-time skills above.

---

## Other Frameworks (breadth)

**vue-best-practices** — Vue development best practices.
- Source: https://github.com/hyf0/vue-skills
- Author: hyf0
- Install: `npx skills add hyf0/vue-skills --skill vue-best-practices`
- Significance: A go-to for Vue 3 sites; also see Anthony Fu's `antfu/skills` (vue, vueuse-functions, nuxt, vite) for the Vue ecosystem.

**svelte-code-writer** — Official Svelte code generation skill maintained by the Svelte team.
- Source: https://github.com/sveltejs/ai-tools
- Author: Svelte team (official)
- Install: `npx skills add sveltejs/ai-tools --skill svelte-code-writer`
- Significance: First-party guidance for generating idiomatic Svelte 5 / SvelteKit code.

**angular skills** — Official Angular skills (standalone components, signals, forms, routing, HTTP, DI). Note: `analogjs/angular-skills` is deprecated in favor of this repo.
- Source: https://github.com/angular/skills
- Author: Angular team (official)
- Install: `npx skills add angular/skills`
- Significance: Confirms first-party skill adoption across the three big frameworks (React/Next.js, Svelte, Angular).
