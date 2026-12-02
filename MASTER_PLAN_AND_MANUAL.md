# Csepmester Web Studio — Master Plan & Manual

## Identity & Accounts

| Item | Value |
|------|-------|
| Agency | Csepmester |
| GitHub | [Csepmester](https://github.com/Csepmester) |
| Repository | `Csepmester/client-sites` |
| Contact email (current) | `csepmester.web@gmail.com` |
| Contact email (future) | `hello@csepmester.com` (migrate after domain/email setup) |
| Live preview URL pattern | `https://csepmester.github.io/client-sites/clients/<slug>/` |

## Target Market

- **Geography:** International English-speaking local businesses in **US, UK, CA, AU**.
- **Ideal lead:** Local business with no website, active contact details (phone/email/social), and clear service offering.
- **Prospecting rule:** Never fabricate business details. Use verified public information only.

## Repository Layout

```
/
├── index.html                  # Studio preview server landing page (noindex,nofollow)
├── pipeline.csv                # Lead/deal tracking
├── MASTER_PLAN_AND_MANUAL.md   # This document
└── clients/
    ├── .gitkeep
    └── <slug>/
        ├── index.html          # Static single-file client preview
        ├── brief.json          # Business brief / build inputs
        ├── outreach.md         # Cold email draft + mailto link
        └── handoff.md          # Created by /launch-client
```

## Pipeline

`pipeline.csv` columns:

```
date,slug,business_name,niche,city,email,phone,preview_url,status,revenue_usd
```

**Status values (suggested):** `lead`, `approved-build`, `preview-ready`, `approved-publish`, `live`, `emailed-draft`, `sent-verified`, `replied`, `won`, `lost`.

Do not mark outreach as sent without user verification.

## 6-Layer Monetization

| Layer | Offer | Price (USD) | Notes |
|------:|-------|-------------:|-------|
| 1 | Website build + 30-day warranty | $390–$550 | Static single-file preview/site; scope fixed up front |
| 2 | Care Plan | $39–$49/mo | Hosting touch-ups, small updates, basic support |
| 3 | Domain & email setup | $75 | One-time setup; supports migration to `hello@csepmester.com` |
| 4 | Google Business Profile tune-up | $120 | One-time optimization |
| 5 | Checkout / booking setup | +$100–$150 | Add Stripe Payment Links, Calendly, Square, or Fresha as appropriate |
| 6 | Edits / extra page | $45 edit / $150 extra page | Post-delivery changes outside warranty/scope |

**Shopify note:** If a prospect needs **20+ SKUs**, recommend Shopify instead of a static site; quote **$1,200+**.

## Commands / Workflow

### Prospecting

1. Identify niche + city in US/UK/CA/AU.
2. Use `.opencode/skills/webpage-seller/scripts/find_leads.py <niche> <city>` for Overpass-based candidates (no website tag, has contact).
3. Manually verify leads before presenting: real business, no active website, accurate contact details, appropriate fit.
4. **[APPROVAL GATE 1]** Show a table of qualified leads + proposed visual style & CTA. Wait for explicit user approval before building.

### Build

1. **[APPROVAL GATE 2]** Build only approved leads.
2. Create `clients/<slug>/index.html` (static single file) + `clients/<slug>/brief.json`.
3. Requirements: Tailwind CDN, Google Fonts, no API keys/secrets/eval/unsafe innerHTML, `rel="noopener noreferrer"` on external links, Stripe Payment Links / Calendly / Square / Fresha when selling/booking applies.
4. Run local browser check. Wait for explicit user approval after check.

### Publish & Outreach

1. **[APPROVAL GATE 3]** Push to GitHub Pages preview URL: `https://csepmester.github.io/client-sites/clients/<slug>/`.
2. Write `<90`-word cold email in `clients/<slug>/outreach.md` with a `mailto:` link.
3. Update `pipeline.csv`.
4. Wait for user verification before marking outreach as sent.

### `/launch-client <slug> <domain.com>`

Use when a client approves launch on their own domain.

- Update `canonical` and `og:url` in `clients/<slug>/index.html` to the client domain.
- Create `clients/<slug>/handoff.md` containing:
  - **5-minute Cloudflare Pages setup** checklist.
  - **6-layer pricing** summary (all layers above).
- Confirm preview/live URLs and handoff details with user.

### `/edit-client <slug> <instructions>`

Use for post-build or post-launch changes.

- Apply requested edits to `clients/<slug>/index.html` (and related files if needed).
- Keep safety constraints: no secrets, no eval, no unsafe innerHTML, external links use `rel="noopener noreferrer"`.
- Re-check locally/browser as appropriate.
- Update `pipeline.csv` status/notes/revenue if the edit affects delivery or billing.
- For billable work outside warranty/scope, quote: **$45 edit / $150 extra page**.

## Upgrade / Upsell Prompt

Use this after a preview is approved or a lead replies positively:

> "Your preview is live. If you want to go live on your own domain, I can handle launch and setup for **$390–$550** (includes 30-day warranty). Most clients also add the **$39–$49/mo Care Plan** so updates and support are covered. If needed, I can also take care of **domain/email setup ($75)**, **Google Business Profile tune-up ($120)**, and **checkout/booking setup (+$100–$150)**. After launch, small edits are **$45** and extra pages are **$150**. Want me to launch this on your domain?"

## Safety & Quality Rules

- **3 human approval gates are mandatory** — never skip.
- No secrets/API keys in client files.
- No `eval`, no unsafe `innerHTML`.
- External links: `rel="noopener noreferrer"`.
- Verify business facts before publishing or emailing.
- Do not mark outreach sent without user verification.
- Prefer static, fast, accessible pages; check mobile layout before approval.