# Downstream skills: native iOS + Android paper review

Harness v0.2.0. Target shape: one product, two native apps (Swift/Xcode, Kotlin/Gradle), often two git repositories, sometimes one. Fixes must also keep working for web, API, and Expo/React Native products. Read-only review; no skill files were edited.

Pilot evidence (read-only): two app checkouts under `.pilots/wikipedia/`, knowledge base at `.pilots/wikipedia-run/pm/`. `_meta.yaml` records `source_commit: "ios:… android:…"`. Citations are prefixed with each checkout folder. `platforms.md` records store-only native apps, no over-the-air JavaScript updates, Android flavors including F-Droid, and iOS TestFlight-style lanes.

Shared contract used by almost every later skill: `pm/` lives at one product-repo root; `source_commit` is one SHA; `--repo .` is one git tree; citations are repo-relative to that root. Native products break that contract first. Per-skill notes below assume a shared fix unless they add something extra.

## Shared fix (do this once)

Add optional `pm/config.yaml` fields, defaulting to today’s single-repo behavior:

```yaml
repos:                          # omit for one repo; paths relative to the folder that holds pm/
  - {id: ios, path: ios-app, role: ios}
  - {id: android, path: android-app, role: android}
mobile_runtime: native          # native | expo | react-native | mixed
# omit mobile_runtime to infer: Expo/RN files => hybrid; Xcode + Gradle app modules and no JS bundler => native
```

Record `source_commit` as a string when there is one repo, or as a map `{ios: <sha>, android: <sha>}` when there are several. Teach `scripts/check_pm.py`, `scripts/pm_status.py`, and every skill script that takes `--repo` to resolve paths against each listed checkout (or against the parent folder that contains them). Keep `--repo .` and a string `source_commit` as the default so web, API, and Expo stay unchanged.

Files: `schemas/artifact-frontmatter.md`, `skills/pm-start/templates/config.yaml`, `skills/pm-start/templates/CONVENTIONS.md`, `scripts/check_pm.py`, `scripts/pm_status.py`, then `--sync` into vendored copies.

---

## pm-start

### What breaks or misleads

- Workflow §1: “Run from the product repo root” and `python3 …/pm_status.py pm --repo .`. Two native apps are often two git roots. A parent folder that holds both is frequently not a git repo, or is a third repo (the harness). Freshness then compares the map to the wrong `HEAD`.
- §2 Q1: “Product name [the repo name]”. There is no single repo name.
- §2 Q5: platforms are `web`, `mobile`, `api`, `platform`, `desktop`, `cli`. The guess is “Expo or React Native → include `mobile`”. Native Xcode/Gradle trees are not named, so the default can miss `mobile` or treat two native apps as one generic mobile surface.
- §2 and `templates/CONVENTIONS.md`: “`pm/` … at the root of the product repository.” Putting `pm/` in the iOS repo leaves Android citations outside `--repo`. Putting it in a parent folder makes `--repo .` the parent.
- Check your work: `check_pm.py pm --repo .` verifies `code_refs` against one tree.

### General fix

- After Q5, if the trees are native apps, ask whether the product is one repo or two, and record `repos` plus `mobile_runtime: native`.
- Run status and the checker with the config’s repo list, not a single `--repo .`.
- Default the product name from the folder that holds `pm/`, or from the two app names, when there is no single repo.
- In CONVENTIONS, say `pm/` lives at the product workspace root: the git root when there is one repo, or the folder that contains every listed checkout when there are several.

Files: `skills/pm-start/SKILL.md`, `skills/pm-start/templates/config.yaml`, `skills/pm-start/templates/CONVENTIONS.md`, `skills/pm-start/scripts/pm_status.py` (vendored).

**Priority: high**

---

## product-map-refresh (incl. `scripts/changed_pages.py`)

### What breaks or misleads

- Preflight: “Read `source_commit` from `_meta.yaml` and run `git rev-parse HEAD`. If they match, say the map is current and stop.” One SHA, one `HEAD`. A map string such as `ios:<sha> android:<sha>` never equals `HEAD`. A parent `HEAD` is the wrong commit.
- §2 command: `changed_pages.py pm --repo .`. The script runs `git -C <repo> diff --name-status` once (`git_changes`). It cannot diff two checkouts.
- §3: `git diff <source_commit> HEAD -- <file>` and `git log --oneline <source_commit>..HEAD -- <path>`. Same single-range assumption.
- §6: `source_commit: <new HEAD sha>` and changelog “`<old short sha>` to `<new short sha>` (`<n>` commits)”. One range cannot describe two apps that move independently.
- “Running after a release”: “compare against the release tag or merge commit … `--to <tag>`”. iOS and Android tags and dates usually differ. One tag is not “the” release.
- `changed_pages.py` noise: `NOISE` includes `/test/` and `/tests/`, so Android `src/test` is dropped, but `src/androidTest` is not. iOS folders such as `*UnitTests/` and `*UITests/` and files `*Tests.swift` are not dropped. Test-only churn then looks like product change. `not_covered` in a native map often lists UI tests; the script still treats those paths as relevant if they change.
- `PLATFORM_SIGNAL` matches `(^|/)(ios|android|modules|plugins)(/|$)` plus Expo files. On Expo/RN, `ios/` and `android/` are native shells, so mapping them to `platforms.md` is right. On a native monorepo, `ios/` and `android/` *are* the apps, so capability diffs get parked on `platforms.md`. On two checkouts whose folder names are not exactly `ios` or `android`, native project files (`*.xcodeproj`, `*.gradle`, entitlements, `fastlane/`) are not treated as platform signals.
- `is_noise`: a one-segment path other than `package.json` is noise. Native roots (`Podfile`, `Package.swift`, `build.gradle`, `settings.gradle`) disappear from the refresh.
- `is_catch_all`: a one-folder `page_sources` entry with no slash (`ios`, `android`, or a checkout folder name) “matches everything; never decisive.” Native maps often point a page at one app root. Those sources then never select files.

### General fix

- Diff each configured repo from its own recorded SHA to its own `HEAD` or tag. Prefix changed paths with the checkout folder when `pm/` sits above the repos, matching how citations are stored.
- Stop when every recorded SHA matches that repo’s `HEAD`. Write `source_commit` back as a string or a map, same shape as before.
- Changelog heading: one line per repo (`ios <old>..<new>`, `android <old>..<new>`), or the single SHA pair when there is one repo.
- After a release, accept `--to` per repo, or two tags.
- Noise: treat `*Tests.swift`, `*UITests/**`, `*UnitTests/**`, `src/test/**`, `src/androidTest/**`, `*Test.kt`, `*Tests.kt`, `*Test.java` as tests. Keep existing JS/TS/Go/Python patterns.
- Platform signals: if `mobile_runtime` is `expo` or `react-native`, keep today’s `ios/` `android/` `modules/` `plugins/` rule. If it is `native`, map Xcode/Gradle/manifest/entitlement/Fastlane/store-metadata files to `platforms.md`, and map Swift/Kotlin/UI sources through `page_sources` like any other product code.
- Do not treat native root build files as noise. Keep dropping `package.json` siblings that are docs or lockfiles.
- Catch-all: a one-segment folder that is a listed repo path, or that contains an app target (`*.xcodeproj`, `app/build.gradle`), is a real source, not a catch-all.

Files: `skills/product-map-refresh/SKILL.md`, `skills/product-map-refresh/scripts/changed_pages.py`, `skills/product-map-refresh/templates/changelog.md`.

**Priority: high**

---

## acceptance-check (incl. `scripts/diff_map.py`)

### What breaks or misleads

- §1: “compare against the base branch (`--base main`)” and one PR diff. A story that must land in two apps often has two PRs, two bases, and two hosts. Checking one PR marks the other app’s `code_refs` as “Stories whose `code_refs` were not touched.”
- §2: `diff_map.py … --diff-file pr.diff` or `git diff base...head` in one `--repo`.
- §4 Store release: “if the diff map lists files under **Needs store release** … Over-the-air updates cover JavaScript only.”
- `diff_map.py` `STORE_RELEASE` matches Expo/RN native shells (`ios/`, `android/`, `modules/`, `plugins/`, `app.config.*`, `eas.json`) plus `Info.plist` and `AndroidManifest.xml`. A native Swift or Kotlin change (`*.swift`, `*.kt`, layouts, assets, Gradle, `pbxproj`) does **not** match, so the report can say no store release is needed. In a native app every shipped code change needs a new binary. There is no over-the-air path.
- Template `acceptance-report.md`: “None — OTA or server-only”. Wrong default for native.
- Test kind regex: `__tests__`, `tests?`, `*.spec.*`, `*.test.*`, `_test.*`. Android `src/test` matches `tests?`. `src/androidTest` does not. `*Tests.swift`, `*UITests.swift`, and folders `*UITests/` do not. Those files then classify as `ui` because `.swift` and `.kt` are in the UI regex. “Done and tested” can miss real XCTest/XCUITest/Espresso coverage, or treat a test file as a screen change.
- `gh pr diff` assumes GitHub. Native teams also use other hosts; the skill already allows a saved `.diff`, which is enough if the text says so.

### General fix

- Allow more than one diff: `--diff-file` repeated, or `--repo` per checkout with `--base`/`--head` per repo. Judge each criterion against the union. A criterion is missing only if no in-scope diff implements it. Report per app: done on iOS, not started on Android.
- When `mobile_runtime` is `native`, every changed app file (source, resources, manifests, project files) is **Needs store release**. Keep the current `STORE_RELEASE` split for Expo/RN (native shell vs JS that can ship over the air). When `mixed`, apply each rule to the matching tree.
- Extend the test regex with XCTest/XCUITest and Android unit/instrumented paths named above. Classify those as `test` before the `.swift`/`.kt` UI rule.
- Template store-release line: “needs a new store binary” for native; keep the OTA wording for hybrid.

Files: `skills/acceptance-check/SKILL.md`, `skills/acceptance-check/scripts/diff_map.py`, `skills/acceptance-check/templates/acceptance-report.md`.

**Priority: high**

---

## release-notes (incl. `scripts/release_scope.py`)

### What breaks or misleads

- §1: “Ask the PM for the release range (previous tag or commit, and this one)” and `release_scope.py … --repo . --from <previous-tag> --to <this-tag>`. One repo, one tag pair. iOS App Store  and Android Play/F-Droid versions are independent.
- `release_scope.py` `changed_files`: `git -C repo diff --name-only from to`. Stories whose `code_refs` live in the other checkout look “done but code not in this release.”
- §4: “Group user-facing copy by channel (App Store / Play store release, over-the-air JavaScript update, web deploy).” Native apps have no OTA JS channel. The same paragraph does mention store listings and character limits, then still talks as if OTA is a peer channel.
- Template `release.md` **How it reaches users**: rows are iOS App Store, Google Play, Over-the-air (JS), Web deploy. Missing: TestFlight, Play internal/closed/open testing, F-Droid (and other Android stores), phased/staged rollout percentages, “binary submitted but not yet live.”
- §5: “For staged rollouts, add a new dated section” and “set the initiative README stage to Released.” If iOS is live and Android is still in review, or Play is at 10%, the initiative is not fully released. Marking stories `done` from one store hides the other app.
- §6 hand-off: `product-map-refresh` “`--since <previous-tag> --to <this-tag>`”. Same one-range problem.
- Internal notes mention flags. Native store releases also need “who has the binary”: testers, phased percent, F-Droid vs Play feature gaps (closed-source bits).

### General fix

- Ask for a release range **per app/repo**. Run `release_scope.py` once per repo (or teach it `repos`) and merge the flags. A story is in *this* announcement only if its code is in the store build being announced.
- When `mobile_runtime` is `native`, drop the OTA row. Add rows the map’s **Releases and updates** actually uses: TestFlight (or equivalent iOS testing), App Store (including phased release), Play testing tracks, Play production (including staged rollout), F-Droid or other Android stores when the product ships there. Keep OTA and web rows for Expo/RN and web.
- Do not set the initiative to Released, and do not mark a cross-app story done, until every in-scope store build that story needs is live (or the PM records a deliberate one-platform ship).
- Hand off refresh with per-repo `--since`/`--to`.

Files: `skills/release-notes/SKILL.md`, `skills/release-notes/scripts/release_scope.py`, `skills/release-notes/templates/release.md`.

**Priority: high**

---

## test-plan (incl. `scripts/ac_coverage.py`)

### What breaks or misleads

- §4: “iOS and Android at minimum and latest supported OS versions, phone and tablet form factors, **and web**.” A native-only product is told to add a web row. The template matrix has iOS, Android, and Web, with no row for a second Android store flavor when behavior differs (push, payments, Play services).
- “how the change ships (**Releases and updates** — store binary vs over-the-air JavaScript vs web deploy).” Native is store binary only, and often TestFlight / Play tracks before production.
- “Device regression rows”: “YAML under `__e2e__/`, `e2e/`, or `.maestro/`, or Detox `*.e2e.*`”. Native suites are XCTest/XCUITest (`*Tests.swift`, `*UITests`, `.xctestplan`) and Android `src/test` / `src/androidTest`. Those files are invisible to the example list, so the plan under-counts existing automation.
- “If native config or `modules/` changed” is Expo/RN language. Native store-build delay applies to any app code change.
- Level table and “two tabs” / “touched routes” are web/API. Fine as extras; they do not replace on-device cases.
- `ac_coverage.py` only checks that each `STORY-…/ACn` appears once. It cannot see that a criterion was tested on one app only. The skill never asks for a case per app when both apps must change.

### General fix

- Build the matrix from `platforms.md`: one block per shipping app, min and latest OS, phone and tablet. Add web only when `platforms` includes `web`. Add a flavor/store row when **Store and regional rules** says a build differs (for example an F-Droid-style flavor).
- Shipping cases: TestFlight or Play testing track, then production, including staged rollout. Mention OTA only for hybrid runtimes.
- Regression: list existing native test files and plans as well as Maestro/Detox/YAML e2e.
- When a story’s `code_refs` or the PRD name both apps, require at least one case per app (same AC id, platform in the Steps or a Platform column). Optionally extend `ac_coverage.py` to warn when `platforms` includes mobile and a criterion has no case tagged for a listed app. Keep the current one-reference rule as the error, so web plans stay valid.

Files: `skills/test-plan/SKILL.md`, `skills/test-plan/templates/test-plan.md`, `skills/test-plan/scripts/ac_coverage.py`.

**Priority: high** (matrix, native tests, per-app cases); coverage-script warning can be **medium**.

---

## design-brief

### What breaks or misleads

- Inputs: “where the UI code lives (web app, mobile app, admin dashboard…)”. Singular “mobile app.”
- §2: “If the repository has no UI … the storefront lives in another repo”. Two native UIs can live in two repos; the brief still needs both current flows.
- §4 Surfaces checklist: iOS phone/tablet, Android phone/tablet, Web, widgets/extensions. No column for “same on both apps” vs “platform-specific,” and no note that the two apps can ship on different dates.
- §6 Components: search `components/`, `ui/`, `design-system/`. Native reuse is SwiftUI/UIKit views, Compose, XML layouts, and shared app frameworks, often with different names per app.
- Accessibility: “Keyboard path” is listed first. Native briefs need VoiceOver and TalkBack as the default path; hardware keyboard is secondary.
- Template has no parity section. Designers can produce one flow that neither app can match, or two unrelated flows.

### General fix

- Read UI in every listed app. Draw the current flow per app when the journeys or **Platform differences** disagree; otherwise one flow with per-app citations.
- Surfaces checklist: add **Parity** (shared / iOS-only / Android-only) and **Store build only?** per row. Drop the Web row when the product has no web surface.
- Component search: also look for native design-system folders, `*.swift` view types, Compose packages, and layout XML. Keep the web folder examples.
- Add a short **Parity and sequencing** note: what must look and behave the same, what may follow platform convention, and whether one app can ship first.

Files: `skills/design-brief/SKILL.md`, `skills/design-brief/templates/design.md`.

**Priority: medium**

---

## tech-impact

### What breaks or misleads

- Non-negotiable: “Cite every finding with a backticked, repo-relative path.” Relative to which repo when there are two?
- Template `source_commit: <sha checked against>`. One SHA.
- §3 impact table: “One row per surface.” A reader-facing change is often two implementations. One “User interface” row hides a second codebase, a second size, and a second risk.
- “Who else depends on it?” already warns that old mobile versions stay installed. It does not say the other native app is a separate consumer of the same API, with its own release train.
- §4 Sequencing: “Typical order: data, then logic, then API, then UI.” Native apps often have no first-party API in-repo. The real sequence is often API/backend (if any), then one app, then the other, with a parity gap in between.
- Existing tests: “search … under test folders” and template `` `path/to/test.spec.ts` ``. Native tests sit in `*Tests` / `*UITests` targets and `src/test` / `src/androidTest`.
- Checklist UI search: `` `rg -l … --type tsx` ``. Swift and Kotlin need their own file types. Sizing “L” includes “work across many surfaces or teams” but not “same change in two app repos.”

### General fix

- Cite paths the same way the knowledge base does (workspace-relative when there are several checkouts). Record `source_commit` as a string or a per-repo map.
- Impact table: when two app codebases exist, split user-interface (and on-device data) rows by app. Give each a size. Overall size is the larger of the two, raised if they must ship together.
- Sequencing: say which app can land first, what users see during the gap, and whether a remote flag can hide the unfinished side. Keep the data → API → UI order for products that have that stack.
- Existing tests: search XCTest/XCUITest and Android unit/instrumented trees as well as `test/` folders. Change the template example to a generic `<path/to/test file>`.
- Checklist: add `--glob '*.swift'` / `--glob '*.kt'` (and layout/strings files) beside the `tsx` example. Add a sizing line: two native implementations of one requirement is at least M, often L.

Files: `skills/tech-impact/SKILL.md`, `skills/tech-impact/templates/tech-impact.md`, `skills/tech-impact/references/impact-checklist.md`.

**Priority: high**

---

## status-update (incl. `scripts/initiative_facts.py`)

### What breaks or misleads

- Portfolio path: `pm_status.py pm --repo . --json`. Freshness is one `HEAD` (see shared `pm_status.py` below). A two-repo product can look current or stale for the wrong reason, and the next-skill line ignores that one app has moved.
- `initiative_facts.py` only reads `pm/` files. That part works if `pm/` is in one place. It does not know which app a story or acceptance report covers, so a status can say “acceptance passed” after an iOS-only PR.
- Template **Where it stands**: one stage, one story count. Native work often has “iOS in TestFlight, Android not started” or “Play staged at 20%.”
- Skill never asks for per-app or per-store state. Stakeholders hear one date.

### General fix

- Portfolio status uses the multi-repo freshness report.
- When stories or acceptance reports carry app-scoped `code_refs`, group progress by app in the facts output (path prefix or an optional story field `apps: [ios, android]`). Default remains a flat list for single-codebase products.
- Template: optional **By app / store** table (build, testing track, production, staged percent). Omit it when there is one shipping surface.

Files: `skills/status-update/SKILL.md`, `skills/status-update/scripts/initiative_facts.py`, `skills/status-update/templates/status-update.md`, `skills/status-update/scripts/pm_status.py` (vendored).

**Priority: medium** (high if counted with `pm_status.py` freshness)

---

## ask-the-product

### What breaks or misleads

- Freshness: “Compare `source_commit` … with the current commit (`git rev-parse HEAD`). If they differ, run `git diff --name-only <source_commit> HEAD -- <files you plan to cite>`.” One repo. Cited files may live in two checkouts. A compound `source_commit` never matches `HEAD`.
- FAQ template: “at commit `<short sha>`”. One SHA.
- The skill answers “how the product behaves today” as one behavior. Native products often differ by app, OS version, and Android store flavor. Nothing tells the agent to say “on iOS … on Android …” when **Platform differences** or the code disagree.
- Citations “repo-relative” with no rule for a workspace that holds two clones.

### General fix

- Freshness: for each cited file, diff in the repo that owns that path, from that repo’s recorded SHA. If the map is stale on one app only, re-verify citations in that app.
- FAQ: record the commit per repo when there are several.
- If the answer depends on the app or store flavor, say so in the short answer and cite both sides. Keep a single answer when the behavior is shared.
- Citation paths follow the knowledge-base convention (one repo root, or workspace-relative prefixes).

Files: `skills/ask-the-product/SKILL.md`, `skills/ask-the-product/templates/faq.md`.

**Priority: high**

---

## Shared `scripts/pm_status.py`

### What breaks or misleads

- Usage: `pm_status.py [pm-dir] [--repo DIR]`. One `--repo`.
- `knowledge_base`: `git rev-parse HEAD`, `rev-list --count {sha}..HEAD`, `diff --name-only sha HEAD`. `source_commit` is truncated to 12 characters (`sha[:12]`), so a two-SHA string shows only the first token.
- If git fails (parent folder is not a repo, or the SHA is not in that repo), `behind` stays `None` and staleness falls back to “older than 30 days.” A map built today then reports **current** even when both apps have moved. That is the failure mode a PM sees in `pm-start` and portfolio `status-update`.
- Recommendations: “Run product-map-refresh: the knowledge base is N commits behind.” No per-repo count.
- Lifecycle: `acceptance` → “release-notes once acceptance passes”; `release.md` → “Released”. One acceptance folder and one `release.md` can exist while the other app is unbuilt.

### General fix

- Read `repos` from `pm/config.yaml` when present. For each repo, compare that repo’s recorded SHA to its `HEAD` and sum or list commits and files behind. Render `ios: N commits, android: M commits` (or the single-repo line today).
- If a recorded SHA cannot be resolved, report **unknown**, not current.
- Do not truncate a map-shaped `source_commit` to 12 characters; show each short SHA.
- Next-skill hints stay as they are for one surface. When config lists two apps, append “confirm both apps” on acceptance and release stages if artifacts are not marked per app. Keep this a hint, not a new lifecycle.

Files: `scripts/pm_status.py`, then sync to `skills/pm-start/scripts/pm_status.py` and `skills/status-update/scripts/pm_status.py`.

**Priority: high**

---

## What already works

- `initiative_facts.py` is git-free and can support two-repo products once `pm/` has a home.
- `ac_coverage.py` is platform-neutral; the gap is missing per-app cases in the plan, not the script’s AC parser.
- Mobile sections already exist on test-plan, design-brief, release-notes, and acceptance-check. They are written for Expo/RN plus stores (OTA vs native shell). Native needs the same sections with different defaults, not a second harness.
- `diff_map.py` already classifies `.swift` and `.kt` as UI, which is closer than the test and store-release rules.

## Ranked findings

| Priority | Finding |
|----------|---------|
| High | One git repo, one `source_commit`, one `--repo .` (`pm-start`, refresh, ask-the-product, release-notes, acceptance-check, `pm_status.py`) |
| High | `pm_status.py` reports the map current when git cannot compare SHAs |
| High | `STORE_RELEASE` misses native Swift/Kotlin; skills talk about OTA JavaScript |
| High | XCTest/XCUITest and `src/androidTest` not counted as tests; iOS test churn treated as product change |
| High | Release range, notes channels, and “Released” assume one tag and ignore TestFlight, Play tracks, F-Droid, phased rollout |
| High | Test-plan matrix and e2e examples miss two native apps, flavors, and native test files |
| High | tech-impact sizes and sequences one UI surface, one SHA |
| Medium | design-brief has no parity or two-timeline note; component search is web folders |
| Medium | status updates have no per-app or per-store progress |
| Medium | refresh `PLATFORM_SIGNAL` and catch-all `page_sources` misfire on native `ios/` `android/` trees and checkout roots |
| Medium | ask-the-product can answer as if both apps behave the same |
| Low | `ac_coverage.py` does not warn when an AC is covered on only one app |
| Low | tech-impact checklist search is TypeScript-first |
