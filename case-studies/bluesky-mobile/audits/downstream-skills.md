# Downstream skills on a mobile app

Diagnosed the installed copies against the Bluesky client (Expo / React Native on iOS, Android, and web; store builds in `eas.json`; OTA via expo-updates; native modules; Maestro in `__e2e__/`; 42 language codes). No `references/` folders. Not run.

## test-plan

Writes a test plan that turns every acceptance criterion into a case, then adds edge, error, permission, and regression checks.

**Mobile blind spots**

1. No platform matrix. Levels are Unit, Integration/API, End to end, and Manual (`.agents/skills/test-plan/SKILL.md:53-58`). The template has one "Environments and flags" line (`.agents/skills/test-plan/templates/test-plan.md:15`). The app is three clients (`pm/product/how-it-is-built.md:29`). Nightly Maestro uses an iPhone 17 on iOS 27.0 and a Pixel 6 on API 35 (`docs/testing.md:35-45`). Phone is portrait-only; iPad allows four orientations (`app.config.js:77-91`).

2. Regression ignores the device suite. It points at journeys and "existing test files from the tech impact" (`.agents/skills/test-plan/SKILL.md:77-79`). Flows are Maestro YAML, such as `__e2e__/flows/home-screen.yml:1`, included from `__e2e__/config.yml:1-2`, not Jest files.

3. "Permissions" means the wrong account or role (`.agents/skills/test-plan/SKILL.md:66-67`). "Old clients" means an API caller that ignores new fields (`.agents/skills/test-plan/SKILL.md:71`). The notification prompt is skipped on web and when the OS status is denied and cannot be asked again (`src/lib/notifications/notifications.ts:264-267`). An OTA updates only JavaScript; native modules need a store release (`docs/deploy-ota.md:12-13`) and reach only the targeted build (`docs/deploy-ota.md:39`).

**Inherited gaps.** The skill reads capability errors and journey failure sections. Notification errors were never captured (`pm/product/capabilities.md:249-250`). Journeys note web vs native auth once (`pm/product/journeys/follow-someone.md:34`). OTA is one glossary sentence and does not say native changes cannot ride it (`pm/product/how-it-is-built.md:86`).

**Smallest fix.** In step 4 and the template, require a platform matrix (iOS, Android, web, using the devices in `docs/testing.md`), a regression row naming matching `__e2e__/flows`, and a derived case when `modules/` or native config changes: the current store build does not get it until a new binary.

## release-notes

Writes user notes, internal enablement notes, and a changelog for stories whose code is in a git range, then hands off to product-map-refresh.

**Mobile blind spots**

1. One git range is the release (`.agents/skills/release-notes/SKILL.md:41-47`). `release_scope.py` only checks whether story files changed. Users get three ships: a store binary (`eas.json:96-103` submits iOS to App Store Connect and Android to the production track), a JavaScript OTA from `release-x.y.z` (`docs/deploy-ota.md:12-18`), and a separate web publish (`docs/deploy-ota.md:116-119`).

2. One user blurb (`.agents/skills/release-notes/templates/release.md:21-25`). Public notes live in `RELEASE-x.y.z.md`, and each OTA adds its own section (`docs/release-model.md:55-56`). "Platforms" is a parenthetical on a flag (`.agents/skills/release-notes/SKILL.md:76-77`, template line 30). There is no per-store note and no length field. This repo does not record store character caps, so the skill never asks the PM to apply them.

3. "Staged" means another dated section or a flag at n% (`.agents/skills/release-notes/SKILL.md:88-89`). Pre-store channels are the `testflight` profile versus `production` (`eas.json:52-79`) and Android `internal` versus `production` (`eas.json:102-108`). A wrong OTA build number deploys to nobody (`docs/deploy-ota.md:112-114`). Permission strings and background mode (`app.config.js:93-101`) are never raised as review risk.

**Inherited gaps.** The knowledge base defines OTA in one line (`pm/product/how-it-is-built.md:86`) and never mentions EAS, TestFlight, Play tracks, or `RELEASE-x.y.z.md`. Flags are documented (`pm/product/integrations.md:50-70`); the store pipeline is not.

**Smallest fix.** Add a "How it ships" table: store iOS, store Android, OTA (JavaScript only, bound to build numbers), and web. Split user copy by channel. Do not call a native change shipped until a store build exists. Ask the PM for each store's length cap.

## acceptance-check

Reads a diff and, for each acceptance criterion, reports whether the change appears to implement it and whether a test covers it.

**Mobile blind spots**

1. Maestro flows do not count as tests. `diff_map.py` marks tests only for `__tests__`, `test(s)`, or `*.test.*` (`.agents/skills/acceptance-check/scripts/diff_map.py:34`). YAML is config (line 37). `__e2e__/flows/home-screen.yml` cannot support "Done and tested" (`.agents/skills/acceptance-check/SKILL.md:62`). Nightly CI runs that suite on both platforms (`docs/testing.md:36-37`).

2. One verdict per criterion (`.agents/skills/acceptance-check/SKILL.md:57-67`). The trending widget has separate iOS and Android layouts (`app.config.js:330`, `app.config.js:340`). Logged-out routing differs: native shows the logged-out screen for every route; web only when the route sets `requireAuth` (`src/view/shell/createNativeStackNavigatorWithAuth.tsx:124`).

3. Native diffs look like UI. Swift and Kotlin match the UI kind (`.agents/skills/acceptance-check/scripts/diff_map.py:40`). Risks asked for are API, data, and flags (`.agents/skills/acceptance-check/SKILL.md:77-80`). A share or notification extension cannot ship over the air (`docs/deploy-ota.md:12-13`). Changing the share-sheet app list needs a native build (`app.config.js:51-53`).

**Inherited gaps.** The knowledge base lists neither `__e2e__` flows nor platform file pairs. Sharing is embeds and an outbound flag, not the share extension (`pm/product/capabilities.md:465`).

**Smallest fix.** Classify `__e2e__/**/*.yml` as tests, report which of `*.ios.*`, `*.android.*`, and `*.web.*` the diff touched, and flag `modules/` or native `app.config.js` changes as store-only, not OTA.

## design-brief

Writes a design brief from the journey and the UI code, including states, copy, components, and accessibility.

**Mobile blind spots**

The skill already asks for deep links and push (`.agents/skills/design-brief/SKILL.md:60-65`), offline and interrupted sessions (line 75), right-to-left text (lines 73-75), and touch targets (line 87). Three gaps remain.

1. One flow, not three shells. The current flow asks for "the route, page, or screen file" (`.agents/skills/design-brief/SKILL.md:54`). Widths are `gtPhone` 500, `gtMobile` 800, and `gtTablet` 1300, and a native tablet has no right rail (`src/alf/README.md:50-61`). iOS sets `supportsTablet: true`, portrait-only on phone (`app.config.js:77-91`). Right-to-left is off until layouts are QA'd (`app.config.js:300-303`); the RTL row would not discover that.

2. The screen list's examples are email, push, admin, and support (`.agents/skills/design-brief/SKILL.md:65`). The app also has an App Clip for starter packs (`modules/BlueskyClip/README.md:3`), a share extension (`modules/Share-with-Bluesky/README.md:3-7`), a notification extension that runs while the app is closed (`modules/BlueskyNSE/README.md:3-12`), and a Trending Topics widget (`app.config.js:318-340`).

3. "Permission denied" is one cell (`.agents/skills/design-brief/templates/design.md:58`). The binary carries system prompt copy for camera, photos, location, and contacts (`app.config.js:96-101`, `app.config.js:575-588`). The notification prompt never runs on web (`src/lib/notifications/notifications.ts:265`).

**Inherited gaps.** The brief uses `how-it-is-built.md` to find UI (skill line 30). Native modules are one row (`pm/product/how-it-is-built.md:44`) and their internals are not mapped (`pm/product/_meta.yaml:90`). Sharing omits the inbound share sheet (`pm/product/capabilities.md:465`). Breakpoints are absent, so a journey-led brief designs one phone screen.

**Smallest fix.** Add a Surfaces checklist: iOS phone, iOS tablet, Android, web at the three widths, plus App Clip, share extension, notification extension, and widget, and mark which can change only in a store build.

## product-map-refresh

Updates only the knowledge-base pages a git diff touched, and writes a changelog.

**Mobile blind spots**

1. Shipping files are noise. Any root file other than `package.json` is noise (`.agents/skills/product-map-refresh/scripts/changed_pages.py:48-49`), so `app.config.js` and `eas.json` never map to a page. `app.config.js` holds the OTA URL and runtime policy (`app.config.js:70-72`, `app.config.js:244-246`), App Clip domains (`app.config.js:27-31`), tablet support, permission strings, and extensions. Markdown is noise too (script line 47; skill line 66), so `docs/deploy-ota.md` never refreshes the map even though `how-it-is-built` lists `docs` as a source (`pm/product/_meta.yaml:46-54`).

2. Locales stay unmapped. `src/locale` is not in `page_sources` (`pm/product/_meta.yaml:22-88`). User-visible examples are fields, screens, errors, and emails (`.agents/skills/product-map-refresh/SKILL.md:80`), and new areas may be parked in `not_covered` (skill line 89). Translation catalogs are already there (`pm/product/_meta.yaml:95`) while the app ships 42 language codes (`src/locale/languages.ts:7-50`) via Crowdin (`docs/localization.md:7`).

3. Native modules can change without the map growing. `modules/` maps to `how-it-is-built` (`pm/product/_meta.yaml:54`), but that page is one row (`pm/product/how-it-is-built.md:44`) and plumbing goes to `not_covered` (skill lines 87-89). Skill line 66 says tests are already filtered, so Maestro changes are dropped even though `__e2e__` is not in the script's noise list.

**Inherited gaps.** The map already omits native internals, translations, and any store-vs-OTA procedure beyond the glossary line (`pm/product/how-it-is-built.md:86`, `pm/product/_meta.yaml:90-95`). A refresh cannot see `app.config.js`, `eas.json`, or `docs/deploy-ota.md`, so those gaps survive every release.

**Smallest fix.** Stop treating `app.config.js`, `eas.json`, `docs/deploy-ota.md`, `docs/release-model.md`, and `docs/testing.md` as noise, and map them to `how-it-is-built`. When `src/locale/` or `modules/` changes, update those sections instead of adding another `not_covered` line.

## Summary

| Skill | Top blind spot | Severity | Smallest fix |
|-------|----------------|----------|--------------|
| test-plan | No iOS / Android / web matrix, and regression ignores `__e2e__` | High | Require a platform matrix and a Maestro regression row |
| release-notes | One git range and one note for store, OTA, and web | High | Shipping table plus per-channel user copy |
| acceptance-check | Maestro YAML is not a test; native diffs look like UI | High | Classify `__e2e__` as tests and flag store-only diffs |
| design-brief | One screen flow; misses tablet widths and extensions | Medium | Surfaces checklist: platforms, widths, clip, share, widget, NSE |
| product-map-refresh | `app.config.js`, `eas.json`, and release docs are noise | High | Map those files onto how-it-is-built |
