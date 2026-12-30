---
name: test-plan
description: Writes a test plan for an initiative in pm/initiatives/<slug>/test-plan.md, turning every story acceptance criterion into test cases and adding the edge cases, error states, permission checks, and regression areas the code reveals, then checks that every criterion is covered. Use when a PM or QA wants a test plan, test cases, QA scenarios, a regression checklist, or UAT script for a feature before or during development.
license: Apache-2.0
metadata:
  harness: pm-harness
  version: "0.2.0"
---

# Test Plan

Give QA, engineers, and the PM one shared list of what must be true before the work
ships. Acceptance criteria say what the PM asked for; the code says what else can break.
This skill uses both.

## Non-negotiables

- **Only write inside `pm/`.** Do not write test code; engineers own automated tests.
- **Every acceptance criterion has at least one test case**, referenced as
  `STORY-<slug>-<nnn>/AC<n>`. The coverage script checks this.
- **Cite where extra cases come from**: a code path, an error in the knowledge base, or a
  risk in the tech impact.
- **Concrete data.** "A code that expired yesterday", not "an invalid code".

## Workflow

```
Test plan progress:
- [ ] 1. Read the inputs
- [ ] 2. Cases from acceptance criteria
- [ ] 3. Cases the code reveals
- [ ] 4. Regression and non-functional checks
- [ ] 5. Write and check coverage
```

### 1. Read the inputs

- `stories/*.md`: every acceptance criterion (skip superseded stories).
- `prd.md`: edge cases, non-goals (to mark out of scope), rollout and feature flags.
- `tech-impact.md`: risks, consumers, and existing tests near the change.
- `pm/product/`: the capability's "Errors users can hit" and the journeys' "What can go
  wrong" for the affected capabilities.
- `design.md`: screens and states (empty, loading, error, success).

### 2. Cases from acceptance criteria

Write at least one case per criterion. A criterion with several "Then" lines may need
more than one case. Each case: ID (`TC-01`), the criteria it covers, the level, the
preconditions and data, the steps, and the expected result.

Pick the cheapest level that proves the behavior:

If the product is a two-app product (`pm/config.yaml` `repos` lists at least one entry with
`platform: ios` and at least one with `platform: android`), treat iOS and Android as separate
surfaces. For every acceptance criterion both apps must meet, write at least one case per app
(same `STORY-…/ACn` reference; say **Platform: iOS** or **Platform: Android** in the steps, or
use a Platform column in the table). When a criterion applies to only one app, cover that app and
mark the other **n/a** with a one-line reason (for example the feature is absent on that app per
`platforms.md`).

| Level | Use for |
|-------|---------|
| Unit | One rule or calculation |
| Integration / API | Behavior through an API, with a real database |
| End to end | A full user journey across screens |
| Manual | Visual checks, copy, exploratory testing, anything not worth automating |

### 3. Cases the code reveals

Add the cases a PM would not think of. Look for:

- **Errors** in the affected capabilities that the stories do not mention.
- **Boundaries**: limits, minimums, maximums, empty lists, exactly at a threshold.
- **Permissions**: who must *not* be able to do this (logged out, another customer,
  a role without access). Check the auth code for the touched routes.
- **State**: what happens when the same action runs twice, out of order, or in two tabs.
- **Data variety**: currencies, languages, time zones, very long text, special characters.
- **Feature flag**: behavior with the flag on, and that nothing changes with it off.
- **Old clients**: if an API changes, a client that ignores the new fields still works.

Tag these cases `derived` and cite their source.

### 4. Regression and non-functional checks

When `pm/config.yaml` `platforms` includes `mobile`, read `pm/product/platforms.md` and
add to the plan:

- **Platform matrix** (table in the template): iOS and Android at minimum and latest supported
  OS versions, phone and tablet form factors, and web. Pull versions and devices from
  **Device and OS support** and **Surfaces** in `platforms.md`, or from the repo's testing
  docs when the map is thin.
- **Mobile-derived cases** (`derived`, cite `platforms.md` or code): permission-denied
  states (**Permissions**), push and deep-link entry points (**Push notifications**,
  **Links into the app**), backgrounding and offline (**App lifecycle and offline**), and
  how the change ships (**Releases and updates** — store binary vs over-the-air JavaScript
  vs web deploy).
- **Device regression rows**: list each existing end-to-end flow file the repo already has
  (for example YAML under `__e2e__/`, `e2e/`, or `.maestro/`, or Detox `*.e2e.*`) as its
  own regression row. If native config or `modules/` changed, add a case that the current
  store build does not get the change until a new binary ships.

If the product is a two-app product (`pm/config.yaml` `repos` lists an iOS repo and an Android
repo), extend the platform matrix and regression sections as follows:

- **Per-app matrix:** build from `platforms.md` with one row per shipping app (iOS and Android
  at minimum). Do not add a web row unless `platforms` includes `web`. When **Store and
  regional rules** or build flavors in `platforms.md` describe variants (for example a second
  Android flavor), add a row per variant and note which store each build ships to (App Store,
  TestFlight or equivalent, Play production, Play testing tracks, F-Droid or other).
- **How it ships:** add cases for the path the product uses: beta or internal build, store review,
  and production rollout (including staged percent when the team uses it). Mention over-the-air
  JavaScript updates only when `platforms.md` says the apps use them.
- **Native automation:** for device regression rows, search each app checkout for native tests —
  on iOS, `*Tests.swift`, `*UITests/`, and `.xctestplan`; on Android, `src/test/` (unit) and
  `src/androidTest/` (on-device). List each suite as its own regression row with paths under the
  checkout folder (for example `ios-app/…/LoginUITests.swift`). Keep Maestro, Detox, and YAML
  end-to-end files when the repo has them; prefer these native locations over web-only `e2e/`
  folders when the product ships as native apps.
- **Store builds:** when app source, resources, or project files change, add a case that users on
  the current store binary do not get the change until a new build is submitted and approved.

- **Regression areas**: the journeys in `pm/product/journeys/` that pass through the
  touched capabilities, and the consumers listed in the tech impact. List what to re-check,
  and point to existing test files from the tech impact.
- **Non-functional**: only the ones that matter here, from the PRD's guardrail metrics
  and the tech impact's risks (performance on a hot path, security, accessibility, and so on).
- **Exploratory charters**: two or three time-boxed missions for a human tester, for
  example "Explore applying and removing codes while editing the cart, looking for
  totals that do not match".

### 5. Write and check coverage

Write `pm/initiatives/<slug>/test-plan.md` from [templates/test-plan.md](templates/test-plan.md).
Frontmatter: `id: TP-<slug>`, `type: test-plan`, `derived_from` with the PRD, the tech
impact, and the epics.

```bash
python3 <this-skill-dir>/scripts/ac_coverage.py pm/initiatives/<slug>
python3 <this-skill-dir>/scripts/check_pm.py pm --repo .
```

Fix every error. Update the initiative README row. Tell the PM the number of cases, how
many come from the code rather than the stories, and the top regression risk. Suggest
`acceptance-check` once there is a pull request.
