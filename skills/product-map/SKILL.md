---
name: product-map
description: Scans a product codebase (web, mobile, API, or platform) and writes a plain-language product knowledge base under pm/product - overview, capability map, user journeys, glossary, data model, integrations, and architecture - with every claim cited to code. Use when a PM is new to a product or repo, asks "how does this product work", wants to onboard onto or map a codebase, or when pm/product does not exist yet.
license: Apache-2.0
metadata:
  harness: pm-harness
  version: "0.3.0"
---

# Product Map

Turn a codebase into a product knowledge base that a product manager can read without
engineering help, and that every other harness skill reuses as context.

The output is a set of markdown pages in `pm/product/`. They describe **what the product
does today, for whom, and where in the code that lives**. They do not describe how to
write code.

## Non-negotiables

- **Read-only on product code.** Only write inside `pm/`.
- **Cite everything.** Every statement about behavior ends with a backticked, repo-relative
  path, e.g. `packages/core/core-flows/src/cart/workflows/complete-cart.ts`. Add `:line` when
  a specific line proves the point. When `pm/config.yaml` lists `repos`, cite paths relative
  to the folder that holds `pm/`, so they start with the checkout folder (for example
  `ios-app/Sources/Login/LoginView.swift`).
- **Unknown beats wrong.** If the code does not answer it, write it in `open-questions.md`.
- **Respect `exclude_paths`** in `pm/config.yaml`. Never open, quote, or describe them.
- **Plain language.** Follow [references/writing-for-pms.md](references/writing-for-pms.md).

## Workflow

Copy this checklist into your reply and keep it updated:

```
Product map progress:
- [ ] 1. Set up pm/ and config
- [ ] 2. Survey the repository
- [ ] 3. Checkpoint: confirm profile and scope with the PM
- [ ] 4. Investigate each capability area
- [ ] 5. Checkpoint: confirm page plan
- [ ] 6. Write pages
- [ ] 7. Audit and fix
- [ ] 8. Hand off
```

### 1. Set up `pm/` and config

- If `pm/CONVENTIONS.md` is missing, copy [templates/CONVENTIONS.md](templates/CONVENTIONS.md) there.
- If `pm/config.yaml` is missing, create it from [templates/config.yaml](templates/config.yaml).
- If `pm/product/_meta.yaml` already exists, stop and suggest the `product-map-refresh`
  skill instead, unless the PM explicitly wants a full rebuild.

### 2. Survey the repository

Run the survey script from this skill's folder against the repo root:

```bash
python3 <this-skill-dir>/scripts/survey.py . > /tmp/pm-survey.md
```

If the repo has no git metadata, pass `--commit <sha>` when the PM knows it.

When `pm/config.yaml` lists `repos`, map every listed checkout. Run the survey script once
per checkout (`python3 <this-skill-dir>/scripts/survey.py <path>`). Read each checkout's
README, `AGENTS.md` or `CLAUDE.md`, and `docs/`.

Before you decide capability areas, read the repo's own guidance and docs:

- `README` and any onboarding doc it points to.
- `AGENTS.md` or `CLAUDE.md` if present (how agents and contributors are told to navigate the repo).
- Top-level `docs/` or paths those files list.

Use the survey plus [references/platform-signals.md](references/platform-signals.md) to decide:

- **Product type and platforms**: web app, mobile app, API, platform/SDK, or a mix.
- **Audiences**: who uses each surface (e.g. shoppers, merchants, developers, admins).
- **Capability areas**: 6 to 20 business areas (e.g. Catalog, Checkout, Payments).
  Derive them from domain folders, modules, routes, and screens, not from tech layers.
- **License-restricted or sensitive paths**: anything the survey flags under
  "License-restricted areas", plus secrets or customer data. Propose them as `exclude_paths`.
- **Noise to skip**: docs sites, generated code, fixtures, and example apps unless they are the product.

### 3. Checkpoint: confirm profile and scope

Show the PM a short profile and wait for confirmation before investigating:

```
Product: <name> - <one sentence>
Platforms: <web / mobile / api / platform>
Audiences: <list>
Capability areas (proposed): <list with one line each>
Excluded paths: <list and reason>
Depth: quick (overview, capabilities, glossary) | standard (all pages, 3-5 journeys) | deep (all pages, 6-10 journeys)
```

Default depth is **standard**. Write the confirmed values into `pm/config.yaml`.

### 4. Investigate each capability area

When `pm/config.yaml` `platforms` includes **mobile**, investigate the **platform layer once**
for the whole app (not per capability). Read app manifests and native wiring, then capture
findings for `platforms.md` using [references/platform-signals.md](references/platform-signals.md):

- Config: `app.config.*`, `app.json`, `eas.json`, `pubspec.yaml`, `Info.plist`,
  `AndroidManifest.xml`, Gradle files (`build.gradle`, `build.gradle.kts`).
- Native modules and extensions: Xcode and Gradle app trees, `ios/`, `android/`, `modules/`, `plugins/`, and similar folders.
- Platform-specific code: files or folders suffixed with `.ios`, `.android`, `.web`, or `.native`.

For a native iOS or Android app (Swift/Xcode or Kotlin/Gradle), also follow the native
section of [references/platform-signals.md](references/platform-signals.md). Native files
may sit at the app root, not only under `ios/` or `android/`.

A **two-app product** is one whose `repos` list has at least one entry with `platform: ios`
and at least one with `platform: android`. For a two-app product, investigate the platform
layer in each app's own checkout, and investigate each capability on each app. Read each
app's own code; do not describe one app from the other's code.

For each capability area, trace from the outside in:

1. **Entry points**: the routes, screens, API endpoints, CLI commands, or jobs that expose it.
2. **Business logic**: the services/workflows they call. Note rules, limits, validations,
   and what happens on failure.
3. **Data**: the entities and statuses involved (enums are gold: they list real states).
4. **Errors**: every error a user can hit along the path. Search the entry point and the
   logic it calls for thrown errors and validation messages, and record each one with its
   trigger. PMs ask "what happens if..." more than anything else; these answer it.
5. **Side effects**: events, notifications, emails, webhooks, third-party calls.
6. **Switches**: feature flags, config options, permissions that change behavior.

Breadth before depth: skim every area before going deep on any one. If your agent supports
parallel subagents, give each one a single capability area and ask it to return notes with
file citations; then write the pages yourself so the voice stays consistent.

Rate each finding: **High** (you read the code path end to end), **Medium** (read part of it
or inferred from names and types), **Low** (guess from structure; also add an open question).

### 5. Checkpoint: confirm page plan

List the pages you will write, the journeys you picked (the 3-10 flows that matter most to
users or revenue), and anything you will leave out. Wait for confirmation.

### 6. Write pages

Write in this order, using the templates:

| Page | Template |
|------|----------|
| `pm/product/capabilities.md` | [templates/capabilities.md](templates/capabilities.md) |
| `pm/product/journeys/<slug>.md` | [templates/journey.md](templates/journey.md) |
| `pm/product/data-model.md` | [templates/data-model.md](templates/data-model.md) |
| `pm/product/integrations.md` | [templates/integrations.md](templates/integrations.md) |
| `pm/product/platforms.md` (only when `platforms` includes `mobile`) | [templates/platforms.md](templates/platforms.md) |
| `pm/product/how-it-is-built.md` | [templates/how-it-is-built.md](templates/how-it-is-built.md) |
| `pm/product/domain-glossary.md` | [templates/domain-glossary.md](templates/domain-glossary.md) |
| `pm/product/OVERVIEW.md` (write last; it is the hub) | [templates/OVERVIEW.md](templates/OVERVIEW.md) |
| `pm/product/open-questions.md` | [templates/open-questions.md](templates/open-questions.md) |
| `pm/product/_meta.yaml` | [templates/_meta.yaml](templates/_meta.yaml) |

Rules while writing:

- Capability IDs are `CAP-<slug>` and never change once published; other skills link to them.
- Every journey includes at least one mermaid diagram and a "What can go wrong" section.
- Every capability has an "Errors users can hit" table built from step 4. If the area has
  no user-facing errors, say so explicitly.
- Every capability includes **Rules and limits:** (defaults, limits, who can do what, what
  cannot be undone, cited) and **Platform differences:** when `platforms` has more than one
  entry, or when the product is a two-app product (`None found.` is fine).
- Link pages to each other with relative links so the knowledge base is navigable.
- In `_meta.yaml`, record `page_sources`: for each page, the folders it was built from.
  The `product-map-refresh` skill uses this to update only the pages affected by a change.
- When `repos` is listed, record one sha per repo in `_meta.yaml` `source_commits` (run
  `git -C <path> rev-parse HEAD` in each checkout). Prefix `page_sources` folders with the
  checkout folder.
- For a two-app product, `platforms.md` `## Platform differences` holds a parity table:
  one row per user-facing feature, columns for iOS and Android. Each cell says what that
  app does (or `not in this app`) with a citation into that app's repo.
- For a two-app product, give both apps the same depth. Every capability, journey step,
  and data rule cites both apps or states plainly that one app lacks it. Read each app's
  own code; do not describe one app from the other's code.

### 7. Audit and fix

```bash
python3 <this-skill-dir>/scripts/check_pm.py pm --repo . --strict
```

Fix every error. Then pick five random citations, open each file, and confirm it really
supports the sentence that cites it. Fix or downgrade confidence for any that do not.

Also spot-check **five specific claims** by searching the codebase for the exact strings you
wrote: at least one UI label users see, one number or limit, and one default. If the code
does not match, fix the page or move the gap to `open-questions.md`.

For a two-app product, also check that citations into each repo are in the same range. If
one app has far fewer, treat that as a coverage gap: fill it from that app's code, or say
the app lacks the feature.

### 8. Hand off

Tell the PM, in a few sentences: what was written, the suggested reading order
(OVERVIEW, capabilities, the top journey, glossary), the three most important open
questions to take to engineering, and the next skills to try (`ask-the-product` for
questions, `prd` or `research-plan` to start an initiative).

## Large repositories

- Map the product, not the repo. A monorepo with 100 packages may have 12 capability areas.
- Skip framework internals unless they change what users experience; summarize them in
  `how-it-is-built.md` in one paragraph each.
- Prefer enums, route files, API specs, and workflow definitions over implementation files.
  They describe behavior densely.
- Time-box each area. Record what you skipped in `_meta.yaml` under `not_covered`.
