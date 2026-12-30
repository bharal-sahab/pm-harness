# Observations — Wikipedia run 2

Facts logged while running `pm-start` then `product-map` on the two-app Wikipedia mobile product.

## Checkpoint 1

Where do I start?

# PM status

No `pm/` folder yet.

## Next

- Set up pm/ (pm-start does this), then run product-map to build the knowledge base.

Setup questions (defaults offered):

1. Product name [the repo name]
2. Tracker: Jira, Linear, or none [none: markdown only]
3. Tracker project or team key, if any
4. Folders the harness must not read [none]
5. Platforms. Guess from the repos: `mobile` (native iOS Swift app and native Android Kotlin app)
6. One repository or several side by side? [one repository]

PM: Use the defaults. Yes, it is both of these repositories.

## Checkpoint 2

Map this product for me.

`product-map` is installed. Following it next.

## Checkpoint 3

Product: Wikipedia - official mobile apps for reading, searching, saving, and contributing to Wikipedia on iOS and Android.
Platforms: mobile
Audiences: readers, editors, donors
Capability areas (proposed):
- Home / Explore feed: daily Wikipedia content, featured article, news, on this day, personalization
- Search: find articles, recent searches, semantic search experiments
- Article reading: open a page, table of contents, themes, tabs, media, share
- Saved pages and reading lists: bookmark, lists, offline, sync when logged in
- History: recently read articles
- Places: nearby articles on a map
- Editing and suggested edits: edit articles, image tags, descriptions
- Talk pages: article and user discussion
- Account: log in, create account, temporary accounts
- Watchlist: pages the user follows
- Notifications: inbox and push
- Donate: in-app fundraising
- Games: On This Day and related games
- Year in Review: yearly reading and editing recap
- Settings, languages, appearance
- Widgets and shortcuts
- Onboarding
- Activity and contributions
Excluded paths: none (survey reported no license-restricted areas)
Depth: standard (all pages, 3-5 journeys)

## Checkpoint 4

Pages I will write:
- `pm/product/capabilities.md`
- `pm/product/journeys/find-and-read-article.md`
- `pm/product/journeys/save-to-reading-list.md`
- `pm/product/journeys/edit-an-article.md`
- `pm/product/journeys/log-in.md`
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
1. Find and read an article — core job of both apps
2. Save an article to a reading list — offline and sync
3. Edit an article — contribution path
4. Log in — unlocks watchlist, sync, notifications
5. Donate — fundraising path

Left out of deep write-up (named in capabilities, not separate journeys): games, Year in Review, widgets, talk pages, Places, notifications, onboarding. Skip: UI tests, baseline profiles, `analytics/testkitchen` (AGENTS.md says it is not yet in the app), generated localization dumps.

## Checkpoint 5

Hand off (product-map §8). The PM was not available live.

Wrote 13 product pages under `pm/product/` (overview, 18 capabilities, five journeys, glossary, data model, integrations, platforms, how it is built, open questions, `_meta.yaml`) plus `pm/CONVENTIONS.md` and `pm/config.yaml`.

Suggested reading order: OVERVIEW, capabilities, find-and-read-article, domain-glossary.

Three open questions to take to engineering:
1. What exact message does iOS show when an unsaved article fails to load?
2. iOS URL scheme docs list `wikipedia://history` as reading history, but the router maps `action=history` to article revision history. Which links do widgets and Shortcuts actually send?
3. After a successful iOS login, does the app immediately sync reading lists the way Android does?

Next skills: `ask-the-product` for questions; `prd` or `research-plan` to start an initiative.

Check: `python3 .agents/skills/product-map/scripts/check_pm.py pm --repo . --strict` → 0 error(s), 0 warning(s).

## Friction log

| # | Step | What happened | Choice made | Severity (low/medium/high) |
|---|------|---------------|-------------|----------------------------|
| 1 | pm-start §2 Q1 | Default product name is "the repo name", but the workspace is `wikipedia-run2` and there are two checkouts (`wikipedia-ios`, `apps-android-wikipedia`). | Used product name `Wikipedia`. | medium |
| 2 | pm-start §1 | `pm_status.py pm --repo .` was run from the workspace folder that holds both checkouts. There is no git repo at that folder; git lives inside each checkout. | Ran from the workspace as the skill says for multi-repo products. | low |
| 3 | product-map §2 | Skill says `python3 survey.py . > /tmp/pm-survey.md`. User instruction: do not write `/tmp`; use printed output. | Ran survey once per checkout and used stdout. | low |
| 4 | product-map §2 survey iOS | Feature-bearing folders listed only 5 paths (`Widget/Models`, `WMFComponents/.../Components`, `WMFData/.../Models`, `Widgets/Views`, `Wikipedia/Code/Controllers`). Most of `Wikipedia/Code/` is a flat file list, so Explore, Saved, Places, Edit, Talk, Donate, Games did not appear as folders. Feature flags: none found. Mobile app signals: none found. | Used README schemes, `docs/`, AGENTS.md, and directory listings instead of the survey folder list. | high |
| 5 | product-map §2 survey Android | Feature-bearing folders listed `app`, `app/schemas`, compose components, events, feed/view, views. AGENTS.md lists ~20 product packages (`feed/`, `page/`, `edit/`, `places/`, `donate/`, `games/`, `watchlist/`, …) that the survey did not name. Feature flags: none found. Mobile app signals: none found. No `docs/` folder. | Used AGENTS.md package list and `app/src/main/java/org/wikipedia/` listing. | high |
| 6 | product-map §2 | Android README points documentation to an external wiki. Skill says read `docs/`; that folder is absent. | Read README, AGENTS.md, CLAUDE.md only. | low |
| 7 | product-map §4 | Skill suggests parallel subagents per capability. This agent cannot start them. | Did the investigations in this session. | low |
| 8 | pm-start / product-map §1 | Both skills can create `pm/`. After pm-start, `pm/CONVENTIONS.md` and `pm/config.yaml` already existed. | Left those files; product-map filled audiences and wrote `pm/product/`. | low |
| 9 | product-map templates | `templates/_meta.yaml` shows `source_commit: <sha>`. Skill body says record `source_commits` with one sha per repo when `repos` is listed. | Wrote `source_commits` for `ios` and `android`. | medium |
| 10 | product-map §7 | First `--strict` run: 0 errors, 1 warning: `product/open-questions.md` cited `docs/url_schemes.md` without the checkout prefix. | Prefixed the path with `wikipedia-ios/`. Re-run: 0 errors, 0 warnings. | medium |
| 11 | product-map §6 / §7 | Journey step tables cited one app per step. Skill: every journey step cites both apps or states that one app lacks the feature. | Added the other app's citation on each step during audit. | medium |
| 12 | product-map §2 survey | Both surveys reported no feature flags. Code has remote-config switches such as `visualEditorEnabled` and `yirMinAppVersion`. | Read remote-config files and cited those switches on the pages. | high |
| 13 | product-map §6 | Article tab limits differ: iOS default 500 (`WMFArticleTabsDataController.tabsMax`); Android `MAX_TABS` 100. Skill did not name tab limits. | Recorded both numbers on the find-and-read journey and data-model. | low |
| 14 | product-map §6 | `wikipedia-ios/docs/url_schemes.md` lists `wikipedia://history` as History. `Router.swift` maps wiki `action=history` to article revision history. | Put the mismatch in `open-questions.md`. | low |
| 15 | pm-start Check your work | Skill says run `check_pm.py` after setup. It was run after product-map, not immediately after `pm/` was created. | Ran pm-start `check_pm.py` at the end: 0 error(s), 0 warning(s). | low |
| 16 | product-map §7 audit | Android `LoginActivity` sets reading-list sync on and calls `manualSyncWithForce` after login. iOS login success is `loginSuccessCompletion`; list sync after iOS login was not found in the files opened. | Stated the gap on the save journey and added open question 9. | low |
| 17 | product-map §2 | Android repo has `settings.gradle.kts`. A first look for `settings.gradle` found nothing. | Used `settings.gradle.kts`. | low |
| 18 | product-map §2 | iOS `fastlane/metadata` was not present in this checkout. | Used `fastlane/Fastfile` and `docs/ci.md` for release notes. | low |
| 19 | product-map §7 audit | `data-model.md` cited `ReadingListsController.swift:858` for both 100 lists and 5000 entries. Line 858 is the 5000 default; the 100-list default is line 872. | Cited both lines and Android `Constants.kt`. | medium |
| 20 | product-map §3, §5, §8 | Checkpoints and handoff assume a live PM. The PM was not available. | Wrote each checkpoint into this file and continued as if the PM said "Looks good, go ahead." | low |
| 21 | product-map §6 | iOS default article-tab max is 500; Android is 100. Places is a root tab on iOS and a More-menu item on Android. Games: iOS has Which Came First; Android has a Games hub and On this day game. | Recorded these on `platforms.md` and related pages. | low |
| 22 | product-map §7 | Citation counts after audit: about 210 `wikipedia-ios/` citations and about 198 `apps-android-wikipedia/` citations. | Treated the counts as the same range. | low |
