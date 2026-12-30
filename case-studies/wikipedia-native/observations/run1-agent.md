# Observations — Wikipedia product-map run 1

Facts from running `pm-start` then `product-map` on the Wikipedia mobile apps.

| # | Step | What happened | Choice made | Severity (low/medium/high) |
|---|------|---------------|-------------|----------------------------|
| 1 | pm-start §1 Check the state | Skill says run `pm_status.py` from the product repo root. Workspace `.pilots/wikipedia-run/` is not a git repo; it contains two git repos (`wikipedia-ios`, `apps-android-wikipedia`). `git rev-parse --show-toplevel` from the workspace returned the harness repo root. | Ran `python3 .agents/skills/pm-start/scripts/pm_status.py pm --repo .` from `.pilots/wikipedia-run/`. Report: no `pm/` folder yet. | high |
| 2 | pm-start §2 Set up pm/ | Skill default product name is “the repo name”. There is no single repo name. Folder name is `wikipedia-run`. The two READMEs call the product the Wikipedia iOS app and Wikipedia Android app. | Used product name `Wikipedia`. | medium |
| 3 | pm-start §2 Set up pm/ | CONVENTIONS.md says `pm/` lives at the root of the product repository. Neither app repo is the whole product. Putting `pm/` in one app would leave the other outside `--repo`. | Created `pm/` at `.pilots/wikipedia-run/pm/` so both apps sit under `--repo .`. | high |
| 4 | pm-start §2 Q5 platforms | Skill asks the agent to guess platforms from the repo before asking. Both trees are native mobile apps (Xcode project, Android Gradle app). | Default platforms `[mobile]`. PM said use the defaults. | low |
| 5 | pm-start §2 setup | PM said “Use the defaults.” Tracker default is none / markdown only; exclude_paths default is none. | `tracker.system: null`, `project_key: null`, `exclude_paths: []`. Audiences left empty for product-map. | low |
| 6 | pm-start §3 Route | PM first asked “Where do I start?” then “Map this product for me.” | Routed to `product-map` (installed). | low |
| 7 | pm-start Check your work | `check_pm.py pm --repo .` exited 1: `pm/product/_meta.yaml: missing; product-map must record source_commit`. pm-start creates `pm/` but not `_meta.yaml`; product-map writes that file later. | Continued into product-map without creating `_meta.yaml` early. | medium |
| 8 | product-map §2 Survey | Skill says `python3 survey.py . > /tmp/pm-survey.md`. Instructions for this run: do not write `/tmp`; use printed output. | Ran `survey.py .` from the workspace and used stdout. | low |
| 9 | product-map §2 Survey | Combined survey `Commit:` was `fe8bc0017135a39f6ab1d8aad19c38ac0823f315` (parent PM harness git), not either app. Per-app surveys reported iOS `d66122b86613ad694b1f0677ce4885c323b5efef` and Android `605cf785dcf36a1f429582e40fc72d99e2f35376`. | Recorded both app SHAs; treated the combined SHA as misleading. | high |
| 10 | product-map §2 Survey | Combined and per-app surveys listed feature-bearing folders such as `app`, `compose/components`, `views`, `Controllers`, `Widgets/Views`. They did not list Android packages named in `apps-android-wikipedia/AGENTS.md` (`feed/`, `page/`, `edit/`, `donate/`, `places/`, `talk/`, `watchlist/`, `readinglist/`, `search/`, `games/`, `yearinreview/`) or iOS `WMFData` data-controller folders (`Home`, `Saved Articles`, `Watchlist`, `Year In Review`, `Games`, `Donor Experience`). | Derived capability areas from AGENTS.md, package folders, and WMFData controllers, not from the survey’s feature-folder list. Also ran `survey.py` once per app because the skill assumes one repo. | high |
| 11 | product-map §2 Survey | Survey reported “Feature flags: none found”, “Mobile app signals: none found”, “Integration hints: none found”, “API specs: none found”. Android `AGENTS.md` documents A/B tests via `analytics/ABTest.kt`. iOS has `WMFData/.../Experiments`. Both apps call MediaWiki/Wikipedia APIs. | Did not treat “none found” as absence of flags, mobile wiring, or integrations. Investigated those in code. | high |
| 12 | product-map §2 Survey | Survey “License-restricted areas: none found”. Found `apps-android-wikipedia/repo.keystore` and `apps-android-wikipedia/app/google-services.json` by filename. Did not open them. Android `AGENTS.md` says the `fdroid` flavor excludes closed-source code in `src/extra`. | Proposed `exclude_paths` for the keystore and `google-services.json`. Skipped reading those files. | medium |
| 13 | product-map §2 Docs | Skill says read README, AGENTS.md/CLAUDE.md, and top-level `docs/`. Android has no top-level `docs/`; README points to an external wiki. iOS `docs/` includes `url_schemes.md`, `languages.md`, `process.md`, `ci.md`. | Read local README/AGENTS/CLAUDE and iOS `docs/`. Did not fetch external wiki pages (no network). | medium |
| 14 | product-map §4 Investigate | Skill: if the agent supports parallel subagents, give each one capability area. This run cannot start subagents. | Did the capability investigations in this session and noted that here. | low |
| 15 | product-map §2 Survey | `extract_mobile_app_signals` looks for Expo files (`app.json`, `app.config.*`) at repo root and for `ios/**/Info.plist` and `android/**/AndroidManifest.xml`. Native iOS plists live at `wikipedia-ios/Wikipedia/Wikipedia-Info.plist`; Android manifest is `apps-android-wikipedia/app/src/main/AndroidManifest.xml`. Combined survey printed “Mobile app signals: none found”. | Read native manifests and entitlements directly for `platforms.md`. | high |
| 16 | product-map §2 Survey | Combined survey scanned `.agents/skills` as part of the workspace (7619 files). Skill IGNORE_DIRS does not include `.agents`. | Treated `.agents/` as harness files, not product code. | low |
| 17 | product-map §3 Checkpoint | Skill says write confirmed values into `pm/config.yaml` after the PM confirms. Audiences were empty after pm-start. | After assumed “Looks good, go ahead.”, set `audiences: [readers, editors, donors]` and the two exclude_paths. | low |
| 18 | product-map §6 Write | `config.yaml` `platforms` is only `[mobile]`. Skill: include **Platform differences:** on capabilities only when `platforms` has more than one entry. The product still has two OS apps with different tabs, payments, and push. | Omitted the capability-page Platform differences line; recorded iOS vs Android differences on `platforms.md`. | medium |
| 19 | product-map §6 Write | `check_pm.py` citation regex does not allow spaces in paths. Many iOS paths contain spaces (`WMF Framework`, `Data Controllers`). | Cited those paths as the skill asks; also cited space-free paths so pages still have checker-visible citations. | medium |
| 20 | product-map §6 Write | `_meta.yaml` and page frontmatter have a single `source_commit`. Two git repos have two HEADs. | Put both SHAs in `_meta.yaml` `source_commit` as `ios:<sha> android:<sha>`. | medium |
| 21 | product-map §7 Audit | First `--strict` run: `product/OVERVIEW.md: no code citations; product pages must be grounded`. OVERVIEW cited folders (`wikipedia-ios/`) without file extensions, so the checker citation regex did not match. | Added file citations `wikipedia-ios/README.md` and `apps-android-wikipedia/README.md`. Recheck: 0 error(s), 0 warning(s). | medium |
| 22 | product-map §7 Audit | First `platforms.md` citation for iOS deployment target used `project.pbxproj:11575`, which is 17.6 on a non-Wikipedia target. Wikipedia app target also has `IPHONEOS_DEPLOYMENT_TARGET = 17.6` at line 12039. | Updated the citation to line 12039. | low |
| 23 | product-map §7 Audit | Spot-checked five citations: Android Search tab returns `HistoryFragment` (`NavTab.kt`); iOS tabs Home/Places/Saved/Activity/Search (`TabBarCoordinator.swift`); merchant id `merchant.com.adyen.wikimedia` (`Wikipedia-Info.plist`); Android `minSdk = 24`; offline string. All five files supported the sentences. Spot-checked five claims: UI label “Search Wikipedia”; `MAX_TABS = 100`; download-reading-list default `true`; password “at least 8 characters”; watch expiry never/1 week/1 month/3 months/6 months. All matched code. | No page downgrade needed after those checks. | low |
| 24 | product-map §8 Hand off | After mapping, `pm_status.py` reported “13 pages, 16 capabilities; current (built from `ios:d66122b8` on 2026-12-30)”. Status truncates `source_commit` to 12 characters, so the Android SHA is not shown. Freshness compares that string to `git rev-parse HEAD` of `--repo .`, which is the parent PM harness repo. | Left `_meta.yaml` as written. Status “current” is based on today’s `generated_at`, not on either app HEAD. | high |
| 25 | product-map investigate | Noticed in the product, not requested as its own page: F-Droid vs Play split for push and Google Pay; temporary accounts; 100-tab Android limit; reading-challenge widgets; semantic search experiments. | Captured F-Droid, temp accounts, tab limit, and semantic search on existing pages. Did not add a separate reading-challenge page. | low |
| 26 | product-map §2 Docs | Could not read Android’s external “App hacking” wiki or iOS MediaWiki team pages (no network). | Mapped from local code and local docs only. | medium |

## Checkpoint 1

Product: Wikipedia - official iOS and Android apps for reading, exploring, saving, editing, and contributing to Wikipedia, plus donations and on-device extras (widgets, notifications).
Platforms: mobile (native iOS app in `wikipedia-ios/`, native Android app in `apps-android-wikipedia/`)
Audiences: readers (including logged-out), editors/contributors, donors, logged-in users who watch pages or get notifications
Capability areas (proposed):
- Reading: open articles, follow links, view media, switch article language
- Search and discovery: search, Explore/Home feed, Places, random article, On this day
- Saved and history: reading lists, saved pages, recently read, article tabs
- Editing and contributions: edit articles, suggested edits, diffs, user contributions, image recommendations
- Talk pages: article and user discussion
- Account: log in, create account, temporary accounts
- Watchlist and notifications: watch pages, inbox, push
- Donations: donate and donation reminders
- Games and year-end: Wiki games, Year in Review, reading challenge
- Widgets and entry points: home-screen widgets, shortcuts, URL schemes / app links
- Settings, languages, and onboarding: appearance, languages, first-run, preferences
- Activity: activity tab / reading stats
Excluded paths: `apps-android-wikipedia/repo.keystore` (signing keystore), `apps-android-wikipedia/app/google-services.json` (Firebase/Google services config). Survey listed no license-restricted areas. Noise to skip: UI tests, fixtures, generated namespace JSON, `analytics/testkitchen` (Android AGENTS.md: not yet integrated).
Depth: standard (all pages, 3-5 journeys)

PM reply assumed: "Looks good, go ahead."

## Checkpoint 2

Pages to write:
- `pm/product/capabilities.md`
- `pm/product/journeys/read-article.md`
- `pm/product/journeys/search-and-open.md`
- `pm/product/journeys/save-and-read-offline.md`
- `pm/product/journeys/login-and-edit.md`
- `pm/product/journeys/donate.md`
- `pm/product/data-model.md`
- `pm/product/integrations.md`
- `pm/product/platforms.md`
- `pm/product/how-it-is-built.md`
- `pm/product/domain-glossary.md`
- `pm/product/OVERVIEW.md`
- `pm/product/open-questions.md`
- `pm/product/_meta.yaml`

Journeys (standard depth, 5):
- Read an article: core job of both apps
- Search and open: how readers find a page
- Save and read offline: reading lists and downloads
- Log in and edit: contribution path
- Donate: fundraising path (Apple Pay / Google Pay)

Leave out:
- UI tests, fixtures, generated namespace JSON
- `analytics/testkitchen` (Android AGENTS.md: not yet integrated)
- Full analytics event catalog
- Developer-only schemes beyond a short note
- External wiki docs (no network)

PM reply assumed: "Looks good, go ahead."

## Yardstick correction (after Run 1 judging, before any harness change)

Q05 key point 2 said TestFlight builds go to internal testers only. The Fastfile has
internal-only lanes (`internal_beta`, `alpha`) and external lanes (`external_beta`, `beta`,
`distribute_external: true`, lines 215-280). The drafter read only lines 49-83. The baseline
map was right; the golden question was wrong. Key point 2 now reads "some lanes go to internal
testers only, others to external testers with beta review", evidence adds Fastfile:215-280.
Q05 re-judged with the corrected question (judge-fix/). Run 2 uses the corrected file.
