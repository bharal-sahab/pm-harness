# Root-cause analysis: native iOS + Android product-map (run 1)

Harness v0.2.0. Inputs: friction log `.pilots/wikipedia-notes/run1/observations.md`, knowledge base `.pilots/wikipedia-run/pm/`, code under `.pilots/wikipedia/`, and the probe facts in the audit brief. This file proposes general harness fixes. It does not change the harness.

Citation recount on the written knowledge base (backticked paths under `pm/product/`): **109 iOS path citations, 220 Android** (about 2×). Unique files: 42 iOS, 66 Android. `check_pm.py` `CITE_RE` missed **35** native file citations whose paths contain a space or `+`. Two journeys (`login-and-edit.md`, `save-and-read-offline.md`) cite Android only. No capability has a **Platform differences:** line.

Fixes below are written for any native iOS and/or Android product: two repos side by side, one repo per OS, or both apps in one repo. They keep `mobile` as the umbrella so Expo, React Native, Flutter, web, and API products still work.

---

## Ranked gaps

### 1. Two repositories are treated as one product repo

**Priority:** high

**Gap:** `pm/` placement, survey commit, status freshness, and citation roots all assumed a single git repository, so the combined workspace reported the parent harness commit and later called the map “current” without checking either app HEAD.

**Cause:**
- `schemas/artifact-frontmatter.md` lines 3–5: “Every harness skill reads and writes files under one folder, `pm/`, at the root of the product repository.”
- `skills/pm-start/SKILL.md` §1 “Check the state” (lines 17–22): “Run from the product repo root” and `pm_status.py pm --repo .`
- `skills/pm-start/SKILL.md` question 1 (line 33): “Product name [the repo name]”
- `skills/product-map/SKILL.md` §2 (lines 52–60): “against the repo root” and “If the repo has no git metadata, pass `--commit <sha>`”
- `skills/product-map/scripts/survey.py` `git_commit` (lines 271–275): `git -C <dir> rev-parse HEAD`. Git walks up, so a non-repo folder that holds two clones inherits the parent repo’s HEAD.
- `scripts/pm_status.py` `knowledge_base` (lines 80–86, 107): one `git rev-parse HEAD` on `--repo`, one `source_commit` truncated with `sha[:12]`
- `skills/product-map-refresh/SKILL.md` §1 (lines 44–45): compare one `source_commit` to `git rev-parse HEAD`
- `skills/ask-the-product/SKILL.md` freshness check (lines 54–56): same single-commit compare
- `skills/release-notes/SKILL.md` (lines 45–47): `release_scope.py ... --repo . --from <previous-tag> --to <this-tag>`

The agent put `pm/` at the workspace that holds both clones (observations #1, #3, #9, #24). That was the only layout that kept both apps under `--repo .`. Status then compared a made-up combined SHA to the harness repo.

**Fix:**
- Add an optional `repos:` list to `schemas/config.yaml` (and the vendored `templates/config.yaml` copies): each entry is a path relative to the folder that contains `pm/`, plus a short id (`ios`, `android`, or the folder name). Omit `repos` when the product is one git repo (today’s default).
- In `schemas/artifact-frontmatter.md`, say `pm/` lives at the product root: the git repo when there is one, or the folder that contains every app repo when the product is split. Citations and `exclude_paths` are relative to that same root.
- `skills/pm-start/SKILL.md`: if the workspace is not itself a git repo but contains nested git repos, treat those as the product’s source trees; default the product name from the folder or from the PM, not from “the repo name”.
- `skills/product-map/scripts/survey.py`: if the surveyed directory is not a git toplevel, do not walk up. Discover nested git repos (and, in one repo, `*.xcodeproj` / Gradle app modules) and print one commit per source tree. Keep `--commit` for a tree with no git metadata.
- `scripts/pm_status.py`, `skills/product-map-refresh/SKILL.md`, `skills/product-map-refresh/scripts/changed_pages.py`, `skills/ask-the-product/SKILL.md`, `skills/release-notes/SKILL.md`: freshness and diffs run per recorded source tree. Status lists each tree’s SHA in full enough form to tell them apart.
- `skills/product-map/SKILL.md` §2: survey each source tree (or one combined survey that labels trees), then map the product.

Single-repo native apps and one-repo iOS+Android products keep `repos` unset and behave as today.

---

### 2. One `source_commit` field cannot record two HEADs

**Priority:** high

**Gap:** Page frontmatter stored only the iOS SHA, `_meta.yaml` stored a free-form `ios:… android:…` string, and status showed a 12-character prefix of that string, so Android freshness was invisible.

**Cause:**
- `schemas/artifact-frontmatter.md` optional field (line 76): “`source_commit` | Git commit the content was checked against.”
- `skills/product-map/templates/_meta.yaml` line 3: `source_commit: <sha>`
- Every page template (`OVERVIEW.md`, `capabilities.md`, `journey.md`, …) line 7: `source_commit: <sha>`
- `scripts/check_pm.py` lines 285–287: `_meta.yaml` must have a single `source_commit`
- `scripts/pm_status.py` line 107: `"source_commit": sha[:12]`
- `skills/product-map-refresh/SKILL.md` line 137: `source_commit: <new HEAD sha>`

Observations #20 and #24. Every written page has `source_commit: d66122b8…` (iOS only). `_meta.yaml` has the combined string.

**Fix:**
- Keep `source_commit` as the single-repo field.
- Add `source_commits:` (map of repo id → SHA) on `_meta.yaml` and, when useful, on pages. `check_pm.py` accepts either `source_commit` or `source_commits`.
- `pm_status.py` prints each id and SHA; it does not truncate a multi-repo value to 12 characters.
- Refresh and ask-the-product compare each recorded SHA to that tree’s HEAD.
- Templates stay valid for web/API/Expo: they still show `source_commit: <sha>`.

---

### 3. Survey native mobile signals only look in Expo/React Native folders

**Priority:** high

**Gap:** Combined and per-app surveys printed “Mobile app signals: none found”, so permissions, URL schemes, deployment target, min/target SDK, flavors, entitlements, Fastlane, and Xcode Cloud never entered the plan unless the agent ignored the survey.

**Cause:** `skills/product-map/scripts/survey.py` `extract_mobile_app_signals` (lines 164–268):
- Expo files only at repo root: `MOBILE_CONFIG_NAMES` (lines 90–92) and `repo / name` (lines 167–168)
- Native files only via `("ios/**/Info.plist", "android/**/AndroidManifest.xml")` (line 233)
- Filename must be exactly `Info.plist` (line 251: `path.name == "Info.plist"`)
- Extensions only under `ios/**/*` (lines 265–267)
- No read of `*.entitlements`, `project.pbxproj`, Gradle `minSdk` / `targetSdk` / `productFlavors` / `buildTypes`, `fastlane/Fastfile`, or `ci_scripts/`

Native iOS plists often sit next to the Xcode project and may be named `*-Info.plist`. Native Android manifests sit at `app/src/main/AndroidManifest.xml`, not under `android/`. Deployment target lives in `project.pbxproj` (`IPHONEOS_DEPLOYMENT_TARGET`). SDK levels and flavors live in `build.gradle` or `build.gradle.kts` (`minSdk` / `minSdkVersion`, `targetSdk` / `targetSdkVersion`).

Related skill text still points at the Expo layout:
- `skills/product-map/SKILL.md` §4 (lines 99–101): “Gradle files under `android/`” and “`ios/`, `android/`”
- `skills/product-map/references/platform-signals.md` Native column (line 32): “`android/app`”; Device row (line 42): “`minSdkVersion` / `targetSdkVersion`” (modern Gradle also uses `minSdk` / `targetSdk`)
- `skills/product-map-refresh/scripts/changed_pages.py` `PLATFORM_SIGNAL` (lines 40–44): `(^|/)(ios|android|modules|plugins)(/|$)` plus Expo config names. Native paths outside `ios/` and `android/` would not map to `platforms.md` on refresh.

The walk *does* notice `*.xcodeproj` and any `AndroidManifest.xml` as mobile markers (survey.py lines 292–294, 329–331), which is why “Mobile app signals” ran and then found nothing (observation #15).

**Fix:** In `survey.py` `extract_mobile_app_signals`, after the existing Expo root-file pass:
- Find `*Info.plist` and `AndroidManifest.xml` anywhere under the tree, skipping tests, `Pods`, and build output.
- Read `*.entitlements` for push, associated domains, app groups, and payments.
- Read `project.pbxproj` for `IPHONEOS_DEPLOYMENT_TARGET` on application targets.
- Read `build.gradle` and `build.gradle.kts` (Groovy and Kotlin DSL) for `minSdk`/`minSdkVersion`, `targetSdk`/`targetSdkVersion`, `productFlavors`, and `buildTypes`.
- Note `fastlane/Fastfile`, `ci_scripts/`, and store/release CI workflows.
- Keep the Expo/`ios/`/`android/` paths so React Native and Flutter stay covered.

Update `platform-signals.md` Native column and product-map §4 to name those files without requiring an `ios/` or `android/` prefix. Extend `changed_pages.py` `PLATFORM_SIGNAL` the same way (`*.xcodeproj`, `*.plist`, `*.entitlements`, `AndroidManifest.xml`, `build.gradle*`, `fastlane/`, `ci_scripts/`).

---

### 4. Feature-flag scanning ignores Swift and Kotlin

**Priority:** high

**Gap:** Surveys printed “Feature flags: none found” even though both apps ship experiment and A/B-test code, so switches were easy to under-map.

**Cause:**
- `survey.py` `FLAG_SCAN_EXTS` (line 88): only `.ts`, `.tsx`, `.js`, `.jsx`, `.mjs`, `.cjs`, `.vue`, `.svelte`
- `FLAG_CONTENT_SCAN` (lines 84–87): vendor names (`growthbook`, `launchdarkly`, `statsig`, …), not native experiment types
- Filename scan (lines 323–324): `feature-flag` / `featureflag` / `feature_flag` only
- Content scan is skipped unless the suffix is in `FLAG_SCAN_EXTS` (line 306)

Native apps usually roll their own experiment enums and A/B helpers. Vendor SDK names rarely appear. Observation #11.

**Fix:** Add `.swift`, `.kt`, `.kts`, `.java`, `.m`, `.mm` to `FLAG_SCAN_EXTS`. Broaden filename and content signals to generic native patterns (`Experiment`, `ABTest` / `A/B`, `FeatureFlag`, remote-config readers) without product-specific names. Keep the JS vendor list for web. Cap the list as today so large repos stay readable.

---

### 5. Feature-folder discovery is web-shaped

**Priority:** high

**Gap:** The survey’s “Feature-bearing folders” listed generic names (`app`, `views`, `Controllers`) and missed Android feature packages and iOS Swift-package feature folders, so capability areas had to be guessed from AGENTS.md.

**Cause:**
- `survey.py` `SIGNAL_DIRS` (lines 57–61): `routes`, `pages`, `app`, `screens`, `views`, `controllers`, `features`, `modules`, … A native feature package named for the job (`feed`, `donate`, `watchlist`) does not match unless the folder happens to be called `features` or `views`.
- Workspace packages (lines 352–354) are filled only from nested `package.json` `name` fields. `Package.swift` marks the iOS framework (lines 378–379) but does not list Swift packages as product modules. Gradle `include` modules are not listed either.
- `platform-signals.md` iOS data column (line 22): “`Models/`, `Services/`”. Many iOS apps put feature logic in a Swift package’s data-controller or use-case folders instead.

Observation #10. Android `AGENTS.md` documents feature packages; iOS architecture docs document feature-specific data controllers. The survey listed neither.

**Fix:**
- When mobile markers exist, also treat as feature-bearing: immediate child folders of the Android application module’s main Java/Kotlin source root (skip `ui`, `util`, `di`, and similar layers), and feature folders inside Swift packages (`Sources/<Package>/` children that are not `Models`/`Services` only).
- List Swift packages (`Package.swift` directories) and Gradle modules (`settings.gradle` / `settings.gradle.kts` `include`) under workspace packages, classified like JS packages.
- Extend `platform-signals.md` iOS/Android rows: feature packages, Swift packages, coordinators, Compose screens.
- Leave `SIGNAL_DIRS` in place for web/API.

---

### 6. `platforms: [mobile]` turns off per-capability OS differences

**Priority:** high

**Gap:** Capabilities never got a **Platform differences:** line, so iOS vs Android behavior (tabs, payments, push, limits) was easy to miss unless the reader opened `platforms.md`.

**Cause:**
- `skills/pm-start/SKILL.md` question 5 (lines 37–40): platforms are `web`, `mobile`, `api`, `platform`, `desktop`, `cli`. Native iOS and Android both collapse to `mobile`.
- `schemas/config.yaml` line 3 and `schemas/artifact-frontmatter.md` line 194: same list
- `skills/product-map/SKILL.md` writing rule (lines 152–153): “**Platform differences:** when `platforms` has more than one entry”
- `skills/product-map/templates/capabilities.md` line 33: “Only when the product has more than one platform in `pm/config.yaml`”
- `scripts/check_pm.py` `check_mobile_platforms` (lines 237–238): `platforms.md` is required when `mobile` is in the list; nothing requires capability-level OS differences

`config.yaml` in the run is `platforms: [mobile]` (one entry). Observation #18. `capabilities.md` has zero **Platform differences:** lines. Differences were parked on `platforms.md` only.

**Fix:**
- Keep `mobile` as the umbrella value (Expo, RN, Flutter, native).
- Optionally allow `ios` and `android` in the platforms list *in addition to* `mobile`, or record `surfaces: [ios, android]` in config. Do not require those values for Expo/RN, which already ship both OSes under `mobile`.
- Change the writing rule: include **Platform differences:** when the product has more than one user-facing surface. That includes `web`+`mobile`, and also two native apps (two source trees, or both an Xcode app and a Gradle app), even if config only says `mobile`.
- `check_pm.py`: if survey-equivalent signals show both iOS and Android (or config lists both), warn when capabilities lack the Platform differences line.
- `platform-signals.md` “Platform differences” Native cell currently says “`#if os(iOS)`, product flavors, `res/values-*`”. For two native apps, the difference is usually two codebases, not a compile flag. Say that.

---

### 7. No rule that both apps must be mapped to the same depth

**Priority:** high

**Gap:** The knowledge base cites Android about twice as often as iOS; login and offline-save journeys never cite iOS; several capabilities state Android limits and only name an iOS entry point.

**Cause:** no instruction exists.
- `skills/product-map/SKILL.md` never says that each shipping app must be investigated for each capability, or that a journey must cite every app that implements it.
- `templates/journey.md` and `templates/capabilities.md` do not ask for per-app citations.
- `templates/how-it-is-built.md` “Repository tour” assumes one repo.
- Audit step §7 spot-checks five citations and five claims, with no balance check.
- Survey feature folders and flag scans (gaps 4–5) made Android’s package layout easier to follow than iOS’s spaced folders and `+` filenames, which amplified the skew.

Evidence: 220 Android vs 109 iOS path citations; `login-and-edit.md` 0 iOS / 15 Android; `save-and-read-offline.md` 0 iOS / 11 Android; `data-model.md` is mostly Android entities; open questions 5 and 7 are iOS gaps left after the map.

**Fix:** In `skills/product-map/SKILL.md` §4 and §6, and in the capability and journey templates:
- When more than one app implements the product, investigate each capability on each app.
- Each capability’s “Where in the code” and each journey’s step table cite every app that implements that behavior, or say the app does not have it.
- `page_sources` lists folders from every app that the page used.
- §7 audit: if one app has far fewer citations than the other, treat that as a coverage gap and either fill it or lower confidence.
- `how-it-is-built.md`: when there are two apps, the tour has a column or subsection per app.

This does not change single-app or shared-codebase (Expo/RN) maps.

---

### 8. Citation checker ignores paths with spaces or `+`

**Priority:** medium

**Gap:** iOS citations that use spaces or `+` in the path were written as the skill asks, then silently skipped by the checker, so a missing or wrong file would not fail `--strict`.

**Cause:**
- Canonical `scripts/check_pm.py` line 49: `CITE_RE = re.compile(r"\`([A-Za-z0-9_.@\-\[\]]+(?:/[A-Za-z0-9_.@\-\[\]]+)+\.[A-Za-z0-9]+)(?::\d+(?:-\d+)?)?\`")`  
  Character class has no space and no `+`.
- Line 52: `TOP_CITE_RE` has the same restriction.
- `skills/product-map-refresh/scripts/changed_pages.py` imports that `CITE_RE` (line 32), so refresh also misses those citations.
- Skill citation format (`skills/product-map/SKILL.md` lines 22–24 and `references/writing-for-pms.md` lines 38–39) asks for a backticked repo-relative path and does not warn that some real paths will not be checked.

Observation #19. Recount: 35 native file citations with a space or `+` failed `CITE_RE`. Many of the remaining iOS cites only survived because a second, space-free path sat on the same page. Folder-only cites (`wikipedia-ios/`) also failed the “must be grounded” check until README files were added (observation #21).

**Fix:** Widen `CITE_RE` (and `TOP_CITE_RE` if needed) in canonical `scripts/check_pm.py` so a path segment may contain spaces, `+`, and other characters that appear in real source trees, while still requiring a slash, a file extension, and surrounding backticks. Keep rejecting prose like `order.placed`. Run `python3 scripts/validate.py --sync` so every vendored copy matches. Optionally teach the checker to treat a backticked path that exists on disk as a citation even if the regex is unsure. Do not tell agents to rewrite native paths into space-free aliases.

---

### 9. Release wording assumes over-the-air updates

**Priority:** medium

**Gap:** The platforms template and Expo-heavy checklist frame updates as OTA/JS channels, so a native store-release product is described by what it lacks (“no over-the-air JS update”) instead of how store builds actually ship.

**Cause:**
- `skills/product-map/templates/platforms.md` lines 23–25: “How builds reach users: app stores, over-the-air (Expo Updates, CodePush, etc.), web deploys, CI/release docs, and `eas.json` or pipeline config.”
- `skills/product-map/references/platform-signals.md` Releases row (line 34): Expo column is `eas.json` / `expo-updates`; Native column is “Xcode archive settings, Play Console tracks, Fastlane `Fastfile`” and does not mention Xcode Cloud (`ci_scripts/`) or GitHub release workflows.
- Survey never lists Fastlane or `ci_scripts/` (gap 3), so the agent had to find them by hand.

The written `platforms.md` Releases section did find Fastlane, then added “No over-the-air JS update system was found; these are native store apps.” That sentence is a template echo, not a PM fact.

**Fix:**
- Rewrite the platforms template Releases prompt: store tracks, TestFlight / Play tracks, Fastlane, CI (including Xcode Cloud `ci_scripts/`), and OTA *only if the repo has an OTA tool*.
- In `platform-signals.md`, give native iOS/Android the same density as Expo: Fastlane, `ci_scripts/`, store workflows, flavor/scheme → track mapping.
- Survey lists those files (gap 3).
- Expo products still see `eas.json` and updates config.

---

### 10. Integration hints only come from `.env` examples

**Priority:** medium

**Gap:** Surveys printed “Integration hints: none found” and “API specs: none found”, so first-party HTTP APIs, push, and payments were invisible at survey time.

**Cause:**
- `survey.py` integrations (lines 384–393): only `.env*` example files and `INTEGRATION_HINTS` keys (`STRIPE`, `SENTRY`, …)
- API specs (line 319): OpenAPI/GraphQL/proto only
- Native apps usually have no `.env.example`. Clients, Info.plist merchant ids, entitlements, and Gradle Play Services plugins are the integration surface.

Observation #11. The agent later filled `integrations.md` from code, but the survey steered the checkpoint toward “none”.

**Fix:** When mobile markers exist, add integration hints from entitlements, `google-services` Gradle plugins, URLSession/Retrofit/OkHttp client files (by name), and well-known payment/push frameworks. Keep `.env` scanning for web/API. Do not require OpenAPI for a client-only app; say “client app; APIs live on the server” when no spec is in tree.

---

### 11. Sensitive-file detection is license-text only

**Priority:** medium

**Gap:** The survey reported “License-restricted areas: none found”, so signing keys and service config files were proposed as excludes only because the agent searched filenames.

**Cause:** `survey.py` license pass (lines 396–410, 464–467): reads LICENSE/README/NOTICE text and looks for restrictive wording. It does not flag `*.keystore`, `google-services.json`, `GoogleService-Info.plist`, or `*.mobileprovision` by filename. Observation #12.

**Fix:** In `survey.py`, list those filenames (and `*.jks`, `*.p12`) under a “Secrets and signing files” heading and tell product-map to propose them as `exclude_paths`. Keep the license-text scan. Do not open the files.

---

### 12. Docs step assumes a top-level `docs/` folder

**Priority:** low

**Gap:** One app had no local `docs/` tree; product docs lived on an external wiki the run could not fetch, so that app was mapped from code and AGENTS.md only.

**Cause:** `skills/product-map/SKILL.md` §2 (lines 62–66): read README, AGENTS.md/CLAUDE.md, and “Top-level `docs/` or paths those files list.” No instruction for docs that live only on an external wiki, or for per-app `docs/` when two repos sit in one workspace. Observation #13 and #26.

**Fix:** Read `docs/` in each source tree. If README points at an external doc and the agent has no network, record that in `open-questions.md` and `not_covered` instead of treating local README as complete.

---

### 13. Survey walks installed harness skills

**Priority:** low

**Gap:** The combined survey counted `.agents/skills` as product files (7619 files), which inflates size and can add noise to language and folder lists.

**Cause:** `survey.py` `IGNORE_DIRS` (lines 26–30) skips `.git`, `node_modules`, `Pods`, `.gradle`, `DerivedData`, `.pilots`, … and does not skip `.agents`, `.claude`, or other skill install folders. Observation #16.

**Fix:** Add `.agents`, `.claude`, `.cursor`, and similar skill/install dirs to `IGNORE_DIRS`. Product code is unchanged.

---

### 14. pm-start “check your work” fails before product-map writes `_meta.yaml`

**Priority:** low

**Gap:** After setup, `check_pm.py` exited 1 because `_meta.yaml` was missing, even though pm-start is not the skill that writes it.

**Cause:** `skills/pm-start/SKILL.md` § Check your work (lines 110–113) runs `check_pm.py`. `scripts/check_pm.py` lines 279–282 error if `pm/product/` exists or… actually: if `(pm_dir / "product").is_dir()` and `_meta.yaml` is missing. pm-start creates `pm/` and config, not `_meta.yaml`. Observation #7.

This is not native-specific, but it made the native run look broken at the front door.

**Fix:** pm-start’s check should allow a missing `_meta.yaml` until product-map has run, or pm-start should not create `pm/product/` until then. `check_pm.py` can warn instead of error when `product/` has no pages yet.

---

## What the run still got right (so fixes stay scoped)

The agent overrode several survey lies: it read native manifests, Fastlane, entitlements, experiments, and both HEADs. `platforms.md` has the required sections. Spot-checked claims matched code. The weak spots that remain for a PM are structural: freshness across two repos, OS differences on capabilities, iOS under-coverage, unchecked iOS citations, and a survey that cannot see a native app’s own config.

## Files to change (summary)

| Area | Files |
|------|--------|
| Multi-repo layout, citations, commits | `schemas/artifact-frontmatter.md`, `schemas/config.yaml`, `skills/pm-start/SKILL.md`, `skills/product-map/SKILL.md`, `skills/product-map/templates/_meta.yaml`, page templates’ `source_commit` line, `scripts/check_pm.py`, `scripts/pm_status.py`, `skills/product-map-refresh/SKILL.md`, `skills/product-map-refresh/scripts/changed_pages.py`, `skills/ask-the-product/SKILL.md`, `skills/release-notes/SKILL.md` |
| Survey native signals, flags, folders, secrets, ignore dirs | `skills/product-map/scripts/survey.py` |
| Platform model and OS differences | `skills/pm-start/SKILL.md`, `schemas/config.yaml`, `skills/product-map/SKILL.md`, `skills/product-map/templates/capabilities.md`, `scripts/check_pm.py` |
| Native investigation and release wording | `skills/product-map/references/platform-signals.md`, `skills/product-map/templates/platforms.md`, `skills/product-map/SKILL.md` §4 |
| Parity | `skills/product-map/SKILL.md`, capability/journey/`how-it-is-built` templates |
| Citation charset | `scripts/check_pm.py` then `python3 scripts/validate.py --sync` |

Do not put product-specific file names, folder names, or features into skill text.
