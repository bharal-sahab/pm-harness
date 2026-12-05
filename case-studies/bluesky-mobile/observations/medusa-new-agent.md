# Product-map run observations

Product repo: `.pilots/medusa-new/`
Commit passed to scripts: `2cfefbd370fd133e629b8d545a28460af5ffd01b`
PM answers used: setup defaults; standard depth; each checkpoint treated as "Looks good, go ahead."

| # | Step | What happened | Choice made | Severity (low/medium/high) |
|---|------|---------------|-------------|----------------------------|
| 1 | pm-start Q1 product name | Default is "the repo name". Folder is `medusa-new`. No git remote. README title is Medusa. | Used product name `Medusa`. | low |
| 2 | pm-start Q5 platforms | Default is a guess before the survey. README and `packages/` show an admin dashboard, Store and Admin APIs, a commerce framework, and CLI packages. No React Native or Expo. | Set `platforms` to `web`, `api`, `platform`, `cli`. Left `audiences` empty until the product-map checkpoint. Tracker none. `exclude_paths` empty. `depth` `standard`. | low |
| 3 | product-map survey | Feature-bearing folders are capped at 40 and were Admin `components` folders, so they did not list commerce modules. | Derived capability areas from `packages/modules` and `packages/medusa/src/api` route names. | low |
| 4 | product-map survey licenses | Survey flagged MIT `LICENSE` files with no paths, and `README.md` as listing `packages/medusa`. `ENTERPRISE-LICENSE.md` lists real RBAC and SSO paths. | Excluded only the Enterprise Materials paths. Did not exclude `packages/medusa` or other MIT packages. | medium |
| 5 | product-map step 4 | The skill says to give each capability area to a parallel subagent when the agent supports that. This run was told not to spawn subagents. | Investigated the areas in this session and wrote the pages here. | low |
| 6 | product-map step 2 | The skill says to write the survey to `/tmp/pm-survey.md`. | Used the script's printed output. Did not write `/tmp`. | low |
| 7 | product-map survey integrations | Integration hints (Algolia, Segment, OpenAI) come from `www/` docs-site env files, not the commerce server. | Treated those as documentation-site config. Mapped Stripe, SendGrid, S3, Postgres search, PostHog, and auth providers from `packages/modules/providers`. | medium |
| 8 | scripts and git | The repo has no git metadata. The survey falls back to `git rev-parse` when `--commit` is omitted. | Passed `--commit 2cfefbd370fd133e629b8d545a28460af5ffd01b`. Did not run git. | low |
| 9 | product-map step 7 audit | The store-name citation pointed at `store.ts:7` (the id field). The default name is line 8. The empty-cart message is line 43, not the `if` on line 40. | Corrected those citations. Re-ran the strict check: 0 errors, 0 warnings. | low |

## Checkpoint 1

Shown after `pm_status.py` (no `pm/` folder) and the five setup questions. The PM had already said "Use the defaults."

**Status:** No `pm/` folder yet. Next: set up `pm/`, then run product-map.

**Setup confirmed:**

| Question | Default used |
|----------|----------------|
| Product name | Medusa (README name; folder is `medusa-new`) |
| Tracker | none: markdown only |
| Tracker project or team key | none |
| Folders the harness must not read | none |
| Platforms | web, api, platform, cli |

**Next skill:** `product-map`, because the PM asked to map the product.

Assumed reply: "Looks good, go ahead."

## Checkpoint 2

Product-map profile, shown before the capability investigation. Survey platform guess was `api, cli, platform, web` (same set as the setup guess).

```
Product: Medusa - open-source commerce platform: merchants run an Admin dashboard, shoppers buy through a separate storefront that calls the Store API, and developers extend modules, workflows, and providers.
Platforms: web, api, platform, cli
Audiences: merchants, shoppers, developers
Capability areas (proposed):
- Catalog: products, variants, categories, collections
- Pricing: prices and price lists
- Inventory: stock, reservations, locations
- Cart and checkout: cart through placing an order
- Orders: lifecycle, edits, returns, claims, exchanges
- Payments: sessions, capture, refund
- Promotions: codes, automatic discounts, campaigns
- Customers: guest and account records, groups
- Fulfillment: shipping options and shipments
- Tax: tax regions and rates
- Store setup: store, regions, currencies, sales channels
- Access: email/GitHub/Google sign-in, staff users, API keys (RBAC and SSO excluded)
- Notifications, search, and files
Excluded paths: Enterprise RBAC and SSO paths named in ENTERPRISE-LICENSE.md. Not the MIT LICENSE false positives and not packages/medusa.
Depth: standard (all pages, 4 journeys)
```

Noise skipped: `www/` docs site, `integration-tests`, generated OpenAPI version snapshots, design-system internals.

Assumed reply: "Looks good, go ahead." Confirmed values were written to `pm/config.yaml` (`audiences` and `exclude_paths`).

## Checkpoint 3

Page plan, shown before writing.

Pages: `capabilities.md`, journeys `shopper-checkout`, `publish-product`, `fulfill-order`, `shopper-return`, `data-model.md`, `integrations.md`, `how-it-is-built.md`, `domain-glossary.md`, `OVERVIEW.md`, `open-questions.md`, `_meta.yaml`.

No `platforms.md` (mobile is not a platform).

Left out: Enterprise RBAC and SSO, the docs site, integration tests, draft-order and loyalty plugins (named only), exchange and claim screen flows, infrastructure module internals, the shopper storefront (not in this repo).

Assumed reply: "Looks good, go ahead."

## Audit notes

Strict check after the citation fix: `0 error(s), 0 warning(s)`.

Five citations opened and kept: `events.ts:151` (`order.canceled`), `events.ts:187` (`order.fulfillment_created`), `create-products.ts:83` (missing options), `en.json:3190` (publishable key hint), `store.ts:8` (`Medusa Store`).

Five claim strings found in code: UI label `Publish` (`en.json:120`), nav label `Products` (`en.json:2608`), default store name `Medusa Store`, message `Cannot complete a cart with no items`, message `Some variant does not have the required inventory`. Stripe `capture` comment says the default is false (`payment-stripe/src/types/index.ts:13`).
