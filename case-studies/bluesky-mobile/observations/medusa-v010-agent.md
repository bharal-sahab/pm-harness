# Observations

| # | Step | What happened | Choice made | Severity |
|---|------|---------------|-------------|----------|
| 1 | pm-start setup | No git metadata, so the repo name is the folder name `medusa-v010`. README titles the product Medusa. | Kept the setup default in the first `config.yaml`, then set `product_name: Medusa` after Checkpoint 1 confirmed the profile. | low |
| 2 | product-map survey | `survey.py` treats `exclude_paths: []` plus an inline comment as an exclude path. The report said excluded paths were the comment text. The bogus path matched no files, so the scan still covered the repo. | Rewrote `exclude_paths` as a block list with no inline comment so the parser reads real paths. Did not edit the script. | medium |
| 3 | product-map survey | Survey output was truncated by the tool at 20,000 characters. The skill says to redirect to `/tmp/pm-survey.md`. | Did not write `/tmp` (boundary). Re-ran the script and printed only the feature-folder section. | low |
| 4 | product-map survey | `LICENSE` files in the root and several packages matched the restrictive-license regex because they mention proprietary or commercial terms, but they list no paths and point at `ENTERPRISE-LICENSE.md`. The MIT text itself is not a restricted area. | Excluded only the paths named in `ENTERPRISE-LICENSE.md` (RBAC and SSO), not whole packages. | medium |
| 5 | product-map step 4 | The skill says to give each capability area to a parallel subagent. This session cannot start subagents. | Investigated each area in this session and wrote the pages here. | low |
| 6 | product-map survey | Integration hints (Algolia, Segment, OpenAI) come from env example files. The only `.env.example` files in the repo are under `www/` and `packages/design-system/`, not the commerce server. A search for `SEGMENT` in framework code hit a route-segment regex, not Segment the product. | Did not list Algolia, Segment, or OpenAI as product integrations. Listed providers whose code was read (Stripe, SendGrid, S3, PostHog, Postgres search, and the auth providers). | medium |
| 7 | product-map survey | The feature-folder list is capped at 120 entries and is mostly Admin component folders, so it does not name the commerce modules. | Derived capability areas from `packages/modules`, `packages/medusa/src/api`, and `packages/core/core-flows/src`. | low |
| 8 | product-map step 4 | `find` on `packages/medusa/src/api/auth` printed `packages/medusa/src/api/auth/[auth_provider]/user/route.ts`, which is an excluded SSO path. | Did not open that file. Accounts coverage uses the other auth routes and the email/password, GitHub, and Google providers. | low |
| 9 | product-map step 7 | "Draft orders do not reserve inventory" comes from a doc comment on `createOrdersWorkflow`, not from a runtime branch that was read. | Kept the claim and marked draft-order confidence medium on CAP-checkout. | low |

## Checkpoint 1

Product: Medusa - an open-source commerce platform. Merchants run a store from an admin dashboard and HTTP APIs; shoppers buy through a storefront that calls the Store API; developers extend modules, workflows, and plugins.

Platforms: web (Admin dashboard), api (Admin API and Store API), platform (commerce modules, framework, JS SDK), cli (`medusa` CLI and `create-medusa-app`)

Audiences: merchants, shoppers, developers

Capability areas (proposed):

1. Catalog - products, variants, options, categories, collections, tags, and types.
2. Pricing - prices, price lists, and currencies.
3. Inventory - stocked items, levels at locations, and reservations.
4. Cart - the shopper's cart and its line items.
5. Promotions - discounts and campaigns.
6. Customers - customer records, addresses, and groups.
7. Checkout and orders - turning a cart into an order, order edits, and draft orders.
8. Payments - collecting, authorizing, and capturing payment, including Stripe.
9. Fulfillment - shipping options, fulfillments, and shipments.
10. Tax and regions - regions, tax regions, and tax rates.
11. Returns and exchanges - returns, claims, exchanges, and refunds.
12. Store and sales channels - the store record, sales channels, and where products are sold.
13. Accounts and access - shopper and staff sign-in, invites, and API keys. Role-based access and single sign-on are out of scope.
14. Notifications - messages such as order email.
15. Search - finding products in the catalog.
16. Translations - locales and translated catalog content.

Excluded paths: every path listed in `ENTERPRISE-LICENSE.md` (RBAC and SSO / OIDC). Reason: the survey flagged them as proprietary Enterprise Edition materials, not covered by the MIT license. Package `LICENSE` files that only point at that notice were not excluded.

Depth: standard (all pages, 3-5 journeys)

Noise skipped: `www/` (documentation site), `integration-tests/` (tests), `packages/design-system/` (UI kit, summarized later), historical OpenAPI snapshots under `www/apps/api-reference/specs/versions/`.

Treating the reply as "Looks good, go ahead." Confirmed values written to `pm/config.yaml`.

## Checkpoint 2

Pages to write, in the skill's order:

- `pm/product/capabilities.md` — 16 capabilities, one per area confirmed in Checkpoint 1
- `pm/product/journeys/place-order.md` — shopper creates a cart, adds items, and places an order (revenue path)
- `pm/product/journeys/fulfill-order.md` — merchant creates a fulfillment and shipment
- `pm/product/journeys/publish-product.md` — merchant publishes a product shoppers can buy
- `pm/product/journeys/return-items.md` — merchant or shopper starts a return
- `pm/product/data-model.md`
- `pm/product/integrations.md`
- `pm/product/how-it-is-built.md`
- `pm/product/domain-glossary.md`
- `pm/product/OVERVIEW.md`
- `pm/product/open-questions.md`
- `pm/product/_meta.yaml`

Left out of the page set, recorded under `not_covered`: the documentation site (`www/`), integration tests, the design-system UI kit, Enterprise RBAC and SSO, the loyalty plugin, the draft-order plugin's screens (draft orders are only mentioned from the order model and `createOrdersWorkflow`), claims and exchanges beyond the return path, order edits, MFA rules, the index engine, and view configurations.

Depth stays standard: all pages, four journeys.

Treating the reply as "Looks good, go ahead."
