# Run 3 observations

Workspace: `.pilots/wikipedia-run3/`
Skills: `.agents/skills/pm-start`, `.agents/skills/product-map`

## Checkpoint 1

What I would show the PM (pm-start step 1, status report):

```
# PM status

No `pm/` folder yet.

## Next

- Set up pm/ (pm-start does this), then run product-map to build the knowledge base.
```

PM reply used: "Looks good, go ahead." Then pm-start asked the six setup questions. PM answers used: "Use the defaults." and "Yes, it is both of these repositories."

## Checkpoint 2

What I would show the PM (product-map step 3, profile and scope):

```
Product: Wikipedia - Official Wikipedia mobile apps that let people read, search, save, and edit Wikipedia, and donate.
Platforms: mobile
Audiences: readers, editors, donors
Capability areas (proposed):
- Onboarding and languages: first launch, language pick, feed preferences
- Home / Explore feed: daily cards, featured article, news, on this day
- Search: article search, history, semantic/interleaved search
- Article reading: article view, tabs, media, find in page, related
- Places: nearby articles on a map
- Saved and reading lists: save, organize, sync, share lists
- History: recently read articles
- Editing and suggested edits: edit articles, image recommendations, descriptions
- Talk pages: discussion pages and replies
- Watchlist: pages the user watches
- Account and login: create account, log in, temp accounts, profile
- Notifications: inbox and push
- Donations: donate, campaigns, reminders
- Activity and contributions: reading/editing stats
- Games: Wikipedia games (Which came first / On this day)
- Year in Review: yearly reading recap
- Settings, themes, widgets: appearance, home-screen widgets
- Offline reading: saved/cached articles without network
- Discover: interest-based discovery (iOS coordinators present)
Excluded paths: none (survey found no license-restricted areas)
Depth: standard (all pages, 3-5 journeys)
```

PM reply used: "Looks good, go ahead."

## Checkpoint 3

What I would show the PM (product-map step 5, page plan):

```
Pages I will write:
- pm/product/capabilities.md
- pm/product/journeys/find-and-read-article.md
- pm/product/journeys/save-and-sync-reading-list.md
- pm/product/journeys/edit-an-article.md
- pm/product/journeys/log-in-or-create-account.md
- pm/product/journeys/donate.md
- pm/product/data-model.md
- pm/product/integrations.md
- pm/product/platforms.md
- pm/product/how-it-is-built.md
- pm/product/domain-glossary.md
- pm/product/OVERVIEW.md
- pm/product/open-questions.md
- pm/product/_meta.yaml

Journeys (standard depth, 5):
1. Find and read an article — core job of the product
2. Save and sync a reading list — saved content across devices
3. Edit an article — contribution path
4. Log in or create an account — unlocks sync, watchlist, notifications
5. Donate — funding path

Left out of journeys (still covered in capabilities): Places, Games, Year in Review, Talk, Watchlist, Notifications, Widgets, Discover, Comic.
Noise skipped: UI tests, generated localizations, baseline profiles, Wikipedia Stickers, analytics/testkitchen internals except where the app already calls Test Kitchen.
```

PM reply used: "Looks good, go ahead."

## Observations

| # | Step | What happened | Choice made | Severity (low/medium/high) |
|---|------|---------------|-------------|----------------------------|
| 1 | pm-start §1 | Status script is documented as `python3 .../pm_status.py pm --repo .`. Workspace is not a git repo; two checkouts sit beside it. | Ran from workspace folder `wikipedia-run3` with `--repo .`. | low |
| 2 | pm-start §2 Q1 | Default product name is "the repo name". Workspace folder is `wikipedia-run3`; checkouts are `wikipedia-ios` and `apps-android-wikipedia`. | Set `product_name: Wikipedia` from both READMEs. | medium |
| 3 | pm-start §2 Q5 | Skill asks to guess platforms before asking. Two native mobile apps. | Guessed and set `platforms: [mobile]`. | low |
| 4 | pm-start §2 Q6 | Default is one repository. PM said the product is both repositories. | Put `pm/` in the workspace folder beside the checkouts; filled `repos:` with ids `ios`/`android`, paths `wikipedia-ios`/`apps-android-wikipedia`. | low |
| 5 | pm-start §2 | pm-start copies `pm-start/templates/CONVENTIONS.md`; product-map step 1 copies `product-map/templates/CONVENTIONS.md` if missing. | Copied pm-start template first; product-map found CONVENTIONS.md already present. | low |
| 6 | product-map §2 | Skill says `survey.py . > /tmp/pm-survey.md`. Task says use printed output instead of `/tmp`. Multi-repo rule says run once per checkout. | Ran `survey.py wikipedia-ios` and `survey.py apps-android-wikipedia`; used printed output. Did not write `/tmp`. | low |
| 7 | product-map §2 | iOS survey listed URL schemes and permissions from `Wikipedia/Alpha-Info.plist` and `Wikipedia/Experimental-Info.plist`, not `Wikipedia/Wikipedia-Info.plist`. | Read production `Wikipedia-Info.plist` during platform investigation. | medium |
| 8 | product-map §2 | iOS survey listed two deployment targets: 16.6 and 17.6. Production Wikipedia target uses 17.6; 16.6 appears on a UITests-related config. | Recorded 17.6 as the production iOS deployment target. | medium |
| 9 | product-map §2 | Android survey listed product flavors from `analytics/testkitchen/build.gradle` as well as `app/build.gradle`. AGENTS.md says testkitchen is not yet integrated with the app. App code imports `TestKitchenAdapter`. | Treated `app` as the product; noted Test Kitchen call sites; logged the AGENTS.md mismatch as an open question. | medium |
| 10 | product-map §2 | Android has no `docs/` folder. README points to an external wiki. | Used README, AGENTS.md, CLAUDE.md only. | low |
| 11 | product-map §2 | iOS `docs/` exists (`url_schemes.md`, `ci.md`, `process.md`, `languages.md`, `web_dev.md`, `localization.md`, `periphery.md`). Survey "Existing docs" listed README/AGENTS/CLAUDE and a few other READMEs, not the `docs/` files. | Read `docs/` as the skill requires, even though survey omitted them. | medium |
| 12 | product-map §4 | Skill suggests parallel subagents for capability areas. This agent was instructed not to spawn additional subagents. | Did the investigations myself. | low |
| 13 | product-map templates | `_meta.yaml` and page templates show `source_commit: <sha>`. CONVENTIONS and product-map step 6 say use `source_commits` when `repos` is set. | Recorded `source_commits` with one sha per repo on `_meta.yaml` and product pages. | low |
| 14 | Android nav | Search tab (`NavTab.SEARCH`) constructs `HistoryFragment`, not a dedicated search fragment. | Recorded as product behavior on capabilities, journeys, platforms, and glossary. | low |
| 15 | product-map §6 | Capability template asks for **Platform differences** when `platforms` has more than one entry. `config.yaml` has only `mobile`, but the product is a two-app product. | Filled Platform differences and iOS/Android lines because the two-app rule applies. | low |
| 16 | product-map §6 | iOS history data controller lives in folder `Data Controllers/History ` (trailing space in the folder name). | Cited the real path including the trailing space. | low |
| 17 | product-map §6 | Core Data model files are named `contents` with no extension. `check_pm.py` citation regex requires a file extension. | Cited `.xccurrentversion` files instead of `contents`. | medium |
| 18 | product-map §7 | First `--strict` run: 0 errors, 2 warnings. Unprefixed `Wikipedia/Wikipedia-Info.plist` and backticked `release-candidate/YYYY.MM.DD` were treated as citations relative to the workspace. | Prefixed the plist path; rephrased the branch name so it was not a fake path. Second run: 0 errors, 0 warnings. | medium |
| 19 | product-map §7 | Citation counts: about 281 `wikipedia-ios/` matches and 267 `apps-android-wikipedia/` matches across product pages. | Treated the ranges as comparable; no coverage fill needed. | low |
| 20 | product-map platforms | iOS checkout has no `fastlane/metadata`. Android has store listing copy under `fastlane/metadata/android/`. | Wrote `Not found` equivalent: no iOS metadata folder; cited Android title file. | low |
| 21 | product-map platforms | `ArticleData.xcdatamodeld/.xccurrentversion` is an empty plist. Wikipedia and WMFData current-version files are populated. | Cited Wikipedia 8 and WMFData 10 current-version files; also cited ArticleData 2 model contents path in data-model. | low |
| 22 | Product not asked by skill | iOS profile Comic row is hidden unless developer setting `enableComic` is on. | Did not add a capability; recorded in platforms parity table and open questions. | low |
| 23 | Product not asked by skill | Android has a read-aloud lead-section A/B test. No `ReadAloud` match in iOS Swift sources. | Recorded as a platform difference (`not in this app` on iOS). | low |
| 24 | Product not asked by skill | Android donation reminder is hardcoded to country `NL`, max 2 prompts, until 2026-11-09. | Captured under donations because it changes user-visible behavior. | low |
| 25 | pm-start Check your work | pm-start says run `check_pm.py` after setup. Setup finished before product pages existed. | Ran pm-start `check_pm.py` after product-map pages were written: 0 errors, 0 warnings. | low |
| 26 | product-map §8 | Skill says tell the PM the handoff. PM is not available live. | Wrote the handoff text under Checkpoint 4 in this file. | low |

## Checkpoint 4

What I would show the PM (product-map step 8, hand off):

```
Wrote pm/product: OVERVIEW, capabilities (20), five journeys, data-model, integrations, platforms, how-it-is-built, domain-glossary, open-questions, _meta.yaml.

Reading order: OVERVIEW, capabilities, Find and read an article, glossary.

Three open questions for engineering:
1. What exact iOS copy appears for an edit conflict?
2. Does iOS enforce an 8-character password minimum on create account?
3. Does iOS skip reading-list sync for temporary accounts?

Next skills: ask-the-product for questions; prd or research-plan to start an initiative.
```

PM reply used: "Looks good, go ahead."

