# AGENTS.md — Instructions for AI Agents

## Mandatory Startup Protocol

Before doing anything else in this repo, read:

```text
.repo-state/AGENT_START_HERE.md
```

If that file is missing, stop and ask the user to restore the repo-state instructions. Do not start coding from memory.

Every new agent session must:

1. Run `git status -sb`.
2. Confirm the active branch.
3. Check existing branches and stashes for related work.
4. Work on `main` only if it is clean and aligned with `origin/main`.
5. Avoid creating a branch or worktree unless the task truly requires it.
6. If a branch/worktree is created, document its purpose and cleanup condition before ending.

If there are already branches in progress, inspect and reuse the relevant branch instead of creating another parallel branch. Do not delete, overwrite, reset, rebase, or merge existing branches without explicit user approval.

> **This file provides context and rules for any AI agent (Amp, Cursor, Copilot, Claude Code, etc.) working on this repository.**
> Read this file before making any changes.

## 🧠 Agent Memory

Before starting work, read `.agent/context-dump.md` for full project context, user preferences, standing instructions, and cross-project knowledge. This file is the persistent memory shared across all Amp surfaces (VS Code, CLI, etc.).

## Project Overview

- **Product:** vCard QR Code Generator — a free, privacy-first tool for creating vCard QR codes
- **Site:** https://www.vcardqrcodegenerator.com
- **Hosting:** Cloudflare Pages (static HTML/JS/CSS — no server-side rendering)
- **Payment:** Dodo Payments (NOT Stripe — all Stripe references have been removed)
- **Analytics:** GA4 (G-E90B41BNEH) + Simple Analytics
- **Ads:** Google AdSense (ca-pub-1206702185649949)
- **Consent:** GDPR / Google Consent Mode v2 via `/consent.js` (must load before any tracking scripts)

## ⚠️ FIRST THING: Read the Agent Coordination Board

Before doing ANY work, read **`data/agent-board.md`**. This is a shared message board where agents:
- Check territory ownership (who owns which files/directories)
- Read messages from other agents
- Claim tasks before starting them
- Log completed work

**You MUST update the board before committing:**
1. Add your completed work to the "Work Log" table
2. Post any messages for other agents in the "Messages" section
3. Check "Active Conflict Alerts" to avoid duplicate effort
4. Claim any new tasks in "Planned Work" before starting them

## Critical Rules

### 1. Git Hygiene — Multiple Agents May Be Working Simultaneously
- **NEVER use `git add -A` or `git add .`** — other agents or the user may have uncommitted changes
- Only stage files YOU personally created or modified
- If you see unexpected changes in the worktree, **ignore them** — do not revert or modify them
- **Always `git pull` before starting work** to get the latest agent-board.md and avoid conflicts

### 2. Purchase Power Parity (PPP) — Required on ALL Paid Features
- Every page with a paid feature or checkout **MUST** include PPP pricing
- Currently implemented on:
  - `bulk-qr-code.html` — Custom ipapi.co script with coupon codes (GLOBAL20–GLOBAL60)
  - `logo-qr-code.html` — Parity Deals CDN banner
- **When adding any new paid feature:** Copy the PPP script from `bulk-qr-code.html` (lines 96–210). It uses ipapi.co for country detection and shows a discount banner with coupon codes based on PPP index tiers (20%–60% off).

### 3. Privacy-First Architecture
- All QR code generation happens **client-side in the browser**
- Contact data must **never** be sent to any server
- Do not add server-side analytics, tracking pixels, or data collection beyond GA4 + consent

### 4. Cookie Consent
- `/consent.js` must be included on **every page** and must load **before** any tracking/analytics scripts
- This is required for GDPR / Google Consent Mode v2 compliance

### 5. SEO & Content
- All blog posts must include: Article JSON-LD schema, FAQPage JSON-LD schema, AdSense units (top + bottom), internal links, and a Pro CTA section
- Competitor "alternative" blog posts follow the template at `blog/qr-io-alternative/index.html`
- When adding new blog posts: update `sitemap.xml` AND `blog_index.json`
- All pages must have: title tag, meta description, canonical URL, Open Graph tags
- See `data/competitor-blog-schedule.md` for the competitor blog post queue

### 6. Tech Stack & Conventions
- Static HTML + Tailwind CSS (via CDN: `https://cdn.tailwindcss.com`) serves the **main marketing site** (`www.vcardqrcodegenerator.com`).
- The `vcard-qr-next/` directory is a separate Next.js project deployed as the **SaaS application** at `app.vcardqrcodegenerator.com`. 
- The Next.js SaaS app must NOT duplicate the static marketing site's pSEO or blog pages.
- The `p/` directory contains programmatic SEO (pSEO) pages on the static site — 30 job+city landing pages.
- Use existing code patterns — check neighboring files before adding new libraries.

### 7. Browser Automation Standard
- For any browser automation (Playwright, MCP browser tools, scripted UI checks), use **Microsoft Edge** by default.
- Required browser/channel flag when available: `--browser msedge`
- Do not default to Chrome profiles for sign-in dependent tasks unless the user explicitly asks for Chrome.

### 8. Pricing References
- Free static generator: $0, no account.
- Logo QR Code: **$4.99 one-time** (not a subscription)
- Bulk QR Code: one-time batches at $9 (up to 50 codes), $19 (up to 500 codes), $29 (unlimited); branded batches at $11.99 / $24.99 / $39.99.
- Dynamic QR plans: $5/mo (up to 5 codes), $9/mo (up to 50 codes), $19/mo (unlimited codes).
- Source of truth: `pricing.md`. Keep it in step with `workers/router.js`, `bulk-qr-code.html`, and `vcard-qr-next/src/app/dashboard/DashboardClient.tsx`.
- Never reference Stripe — payment is through **Dodo Payments**

### 9. Payment and Cloudflare Debugging
- Static logo checkout currently has a same-domain Worker route at `/payment/create-checkout`. If direct Dodo checkout creation fails, the Worker may use the existing legacy checkout Worker as a compatibility fallback.
- Do **not** treat checkout changes as verified from local tests alone. Verify the live endpoint creates a Dodo checkout session and that `/payment/verify` fails closed for unpaid/fake IDs.
- For root-cause analysis of Dodo checkout failures, get one of these before changing production logic:
  - Dodo dashboard/API access that can inspect checkout/payment failures, product IDs, and API key scope.
  - Cloudflare Worker tail/log access for the production Worker.
- Cloudflare `wrangler tail` can fail if the logged-in token lacks account membership/user-detail access. If that happens, ask the user to re-auth Wrangler or provide an API token with Workers Tail read access.
- Never commit Dodo API keys, Cloudflare tokens, webhook secrets, or customer payment data. Use Wrangler/GitHub secrets only.

### 10. Escalation Policy (Standing)
- For critical remediation jobs assigned by Codex, the execution agent has a maximum of **3 attempts**.
- An attempt counts when the execution agent posts `DONE ...` and Codex verification fails.
- On the **3rd failed verification**, the execution agent must stop editing implementation files and move to standby.
- Codex automatically takes over execution and verification **without waiting for additional user confirmation**.
- The execution agent may resume only after Codex posts an explicit handback message in `data/agent-board.md`.

## Key Files & Directories

| Path | Purpose |
|------|---------|
| `tasks.md` | Master task list with standing instructions — read this first |
| `data/agent-board.md` | **Agent coordination board — read before doing ANY work** |
| `blog/` | Blog posts (each in its own folder with `index.html`) |
| `blog_index.json` | Blog post metadata for the listing page |
| `sitemap.xml` | Sitemap — update when adding new pages |
| `data/competitor-blog-schedule.md` | 32-competitor blog post schedule |
| `data/backlink-strategy.md` | SEO backlink strategy |
| `data/content-gap-analysis.md` | GSC content gap analysis |
| `bulk-qr-code.html` | Bulk vCard QR code generator (has PPP reference implementation) |
| `logo-qr-code.html` | Logo QR code generator (paid feature) |
| `p/` | Programmatic SEO pages (30 job+city pages) |
| `consent.js` | GDPR cookie consent script |
| `workers/` | Cloudflare Workers (F5Bot monitor, etc.) |
| `ideas/pod-quirkyquotemakr/` | **QuirkyQuoteMakr POD project** — has its own AGENTS.md, status tracker, and marketing playbook |

## 🛒 QuirkyQuoteMakr (POD Project)

A separate Print-on-Demand brand lives under `ideas/pod-quirkyquotemakr/`. If the user asks about the POD project, QuirkyQuoteMakr, design uploads, Redbubble, or "where are we on POD":

1. **Read `ideas/pod-quirkyquotemakr/AGENTS.md`** first — it has full instructions
2. **Read `ideas/pod-quirkyquotemakr/POD_STATUS_TRACKER.md`** — single source of truth for schedule and progress
3. Report current week, completed items, overdue items, and next steps

## 🔌 Continuity Keywords

To ensure smooth handoffs between different AI agents (like Amp and Antigravity), use the following triggers:

- **"Flipping the Switch"**: Refers to the launch of the `app.vcardqrcodegenerator.com` subdomain Next.js SaaS app and linking it from the static site. (Note: We are NOT migrating the static root site to Next.js anymore due to SEO risks).
- **"Run pSEO Engine"**: Refers to generating or updating the programmatic SEO pages (comparison pages, city/job landing pages) using the dynamic engine inside the Next.js app.

Read `vcard-qr-next/data/pseo_engine_guide.md` for full technical details before executing these requests.
