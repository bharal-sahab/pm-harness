# Why the Bluesky map under-covers the mobile app

The knowledge base names iOS, Android, and web, then describes one product. Release channels, OS permissions, deep links, offline behavior, app lifecycle, device storage, minimum OS, and store rules are missing. Native modules are one row; `_meta.yaml` marks their internals not covered. Paths are under `.pilots/bluesky/.agents/skills/`.

## 1. Survey script

Ran `python3 .agents/skills/product-map/scripts/survey.py .` from the app root. Printed platform guess: `api, mobile, platform, web` (commit `9747031`).

**Collects and prints.** Swift (28) and Kotlin (30) via `LANG_BY_EXT` (`product-map/scripts/survey.py:29-36`, printed `269`). `expo` and `react-native` set `mobile` (`40`, `175-179`). `go.mod` adds `api` (`194-196`). Eight or more packages add `platform` (`211-212`). Printed at `261`. Package names (`271`) include native modules, unlabeled; feature folders print at `272`.

**Collects, does not print.** `mobile_markers`: `.xcodeproj` dirs (`134-136`) and `AndroidManifest.xml` (`159-161`), stored at `250`. Eight manifests, all under `modules/*/android/`; no committed Xcode project. `env_keys` (`215-220`, stored `251`): 18 keys, including GrowthBook, Bitdrift, metrics, geolocation, live-events, app-config, and release version. `to_markdown` (`264-281`) has no section for markers, env keys, or manifests (reads: names, manifests, licenses, env examples, `7-8`).

**Misses entirely.** `app.config.js` and `eas.json` are not manifest names (`145-147`). Those files hold the URL scheme, associated domains, intent filters, camera and notification usage strings, background remote-notification mode, iOS deployment target 16.4, the OTA URL, share/notification/clip plugins, build channels, and store submit. Suffixes are only a language (`142-144`): 111 `.web.*`, 20 `.native.*`, 10 `.ios.*`, 11 `.android.*`. `Info.plist` and `.entitlements` are not markers. `plugins/`, `__e2e__/`, and `src/locale/` are not signal names. No search for offline, lifecycle, or on-device storage. Lexicon JSON is not an API spec (`149-150`).

**Observations (script code).**

- **4 confirmed.** `load_config_excludes` (`78-81`) treats `exclude_paths: []` plus the template comment (`templates/config.yaml:10`) as a path. `strip("[]")` leaves the comment. Reproduced: `# repo-relative paths the harness must not read`. `walk` (`103`) skips only an equal path, so no real folder was skipped.
- **6 confirmed.** Markdown prints `integration_hints` only (`276`), labeled from `INTEGRATION_HINTS` (`59-68`, match `221-223`). Only Sentry hits. Other env keys stay unprinted.
- **7 confirmed.** `RESTRICTIVE` (`69`) and the filename test (`157-158`) open license-named files and look for enterprise, commercial, proprietary, BUSL, SSPL, or Elastic License wording. `ASSETS.md` and `README.md` are never opened. Report: none found.
- **8 confirmed.** Exact directory name in `SIGNAL_DIRS` (`54-58`, `132-133`). `workflows`, `modules`, and `app` match, so `.github/workflows` and Android `java/.../modules` trees are listed. `src/view/com` and `src/view/shell` exist and are absent. `src/view/screens` is listed (`screens`). Cap `[:120]` is at `246`. This run returned 53, so the cap did not drop the shell. The name test did.
- **10 confirmed.** Filename test (`153-154`): `feature-flag`, `featureflag`, or `feature_flag`. Directory test (`137-138`) omits the underscore form. Printed: `src/logger/sentry/featureFlags.ts` and its test. `src/analytics/features/types.ts` does not match.

## 2. Instructions

`SKILL.md:64-71` uses the survey and `platform-signals.md` to pick a type and a flat platform list. Areas come from folders, modules, routes, and screens (`67-68`). Investigate names screens (`91`), notifications (`99`), and "permissions that change behavior" (`100`).

The only mobile checklist is never assigned to a page:

> Mobile specifics to capture: app-store release process, offline behavior, push notifications, deep links, platform differences (iOS vs Android), minimum OS versions.

(`references/platform-signals.md:26-27`). The Expo row (`21`) points at `src/screens` and `navigation/`, not `app.config.js` or `eas.json`.

Closest line per topic:

- Platform differences, push, deep links, offline, minimum OS: `platform-signals.md:26-27`.
- Release: "app-store release process" in that sentence. No line mentions EAS, TestFlight, or OTA.
- Permissions: `SKILL.md:100`, grouped with flags and config (a behavior switch, not usage strings).
- Native modules and extensions: `SKILL.md:159-160` says skip framework internals and summarize each in one paragraph in `how-it-is-built.md`. `platform-signals.md:43` calls `plugins/`, `extensions/`, and `widgets/` "extension points customers build on," which misreads this app's `plugins/`.
- Lifecycle, device storage, store and compliance: no line. Nearest writing-guide rows are feature flag (`references/writing-for-pms.md:28`) and cache (`33`).

## 3. Templates

| Template | Sections |
|---|---|
| `OVERVIEW.md` | In one paragraph; Who uses it; Platforms and surfaces; Capability map; Key journeys; How it is built; Reading paths; Coverage |
| `capabilities.md` | Summary; What it does; Who; Rules and limits; Errors; Switches; Related; Where in the code; Confidence |
| `journey.md` | The flow; Step by step; Business rules; What can go wrong; Events and notifications; Open questions |
| `data-model.md` | Map; Entities; Where the data lives |
| `integrations.md` | Third-party services; Public interfaces; Feature flags and configuration; Events |
| `how-it-is-built.md` | The big picture; Building blocks; Repository tour; What makes changes easy or hard; Technical terms |
| `domain-glossary.md` | Term table; Easily confused |
| `open-questions.md` | Question table |
| `_meta.yaml` | source commit, `page_sources`, `not_covered` |
| `config.yaml` | name, `platforms`, `audiences`, `depth`, tracker, `exclude_paths` |
| `CONVENTIONS.md` | Layout, frontmatter, writing rules |

- **Platform differences.** One line per surface (`templates/OVERVIEW.md:24-26`) and a Surface column (`templates/capabilities.md:17-19`).
- **Push.** `templates/journey.md:43-45` can name an event, not token registration or a notification extension.
- **OS permissions.** `templates/capabilities.md:39` (Switches), with flags.
- **Device storage.** `templates/data-model.md:33-34` asks for databases, caches, search indexes, and third-party systems of record.
- **Native modules.** A building-blocks row (`templates/how-it-is-built.md:25-28`), which is the one-line note this run wrote.
- **Release and update, deep links, offline and lifecycle, minimum OS, store and compliance.** No section.

`templates/config.yaml:3` stores one token from `web, mobile, api, platform, desktop, cli`.

## 4. Checker

`product-map/scripts/check_pm.py` (same file in `pm-start`) checks frontmatter, ids, links, and citations. Nothing mentions platform, mobile, iOS, or Android.

`CITE_RE` (`49`) counts a backtick path only with a `/` and a file extension (optional `:line`). `README.md`, `AGENTS.md`, `ASSETS.md`, `app.config.js`, `eas.json`, and `.env.example` do not count. One such citation satisfies a product page (`291-292`), including under `--strict`. The architecture page says `AGENTS.md` is not a citation because it has no slash. A mobile-blind map still passes. The checker strips YAML comments (`104-114`), so observation 4 is survey-only.

## 5. pm-start

Setup asks product name, tracker, tracker key, and unread folders (`pm-start/SKILL.md:31-36`). It does not ask which surfaces ship. Line 41 leaves `platforms` and `audiences` empty for `product-map`. `pm_status.py:70-116` never reads `platforms`.

## Root causes

| Gap | Root cause | Evidence | Severity |
|---|---|---|---|
| Permissions, deep links, min OS 16.4, OTA URL, and store channels never enter the survey | script | `survey.py:145-147`; `survey.py:264-281` omits `mobile_markers` and `env_keys` | high |
| `.ios` / `.android` / `.web` / `.native` splits are invisible; `src/view/shell` is not a feature folder | script | `survey.py:142-144`; `survey.py:54-58`; `survey.py:132-133` | high |
| Mobile checklist is never assigned to a page; native modules are one paragraph | instruction | `platform-signals.md:26-27`; `SKILL.md:64-71`; `SKILL.md:159-160` | high |
| No section owns release, OS permissions, deep links, offline and lifecycle, device storage, min OS, or store rules; `mobile` is one token | template | `templates/OVERVIEW.md:24-26`; `templates/data-model.md:33-34`; `templates/capabilities.md:39`; `templates/config.yaml:3` | high |
| One nested citation passes, including a page that never cites `app.config.js` or `eas.json` | checker | `check_pm.py:49`; `check_pm.py:291-292` | medium |
| Setup never asks for surfaces; status never shows `platforms` | instruction | `pm-start/SKILL.md:31-41`; `pm_status.py:70-116` | medium |
| Platform-specific switches are found only when the filename says feature-flag | script | `survey.py:137-138`; `survey.py:153-154` | medium |
| Env services other than Sentry are collected, then dropped on print | script | `survey.py:59-68`; `survey.py:276` | medium |
