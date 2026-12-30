---
id: PROD-capabilities
type: product-page
title: Wikipedia capabilities
status: draft
updated: 2026-12-30
source_commits:
  ios: d66122b86613ad694b1f0677ce4885c323b5efef
  android: 605cf785dcf36a1f429582e40fc72d99e2f35376
---

# Capabilities

Each capability is something a user can accomplish. IDs are stable: other artifacts
(PRDs, stories, test plans) reference them.

## Summary

| ID | Capability | Audience | Surface | Confidence |
|----|------------|----------|---------|------------|
| CAP-onboarding | First launch and languages | readers | iOS and Android apps | High |
| CAP-home-feed | Home / Explore feed | readers | iOS and Android apps | High |
| CAP-search | Search articles | readers | iOS and Android apps | High |
| CAP-article-reading | Read articles and tabs | readers | iOS and Android apps | High |
| CAP-places | Nearby articles on a map | readers | iOS tab; Android Places screen | High |
| CAP-saved | Save articles and reading lists | readers | iOS and Android apps | High |
| CAP-history | Recently read articles | readers | iOS and Android apps | High |
| CAP-editing | Edit articles and descriptions | editors | iOS and Android apps | High |
| CAP-suggested-edits | Suggested edits and image tasks | editors | iOS and Android apps | Medium |
| CAP-talk | Talk pages | editors | iOS and Android apps | Medium |
| CAP-watchlist | Watch pages | editors | iOS and Android apps | High |
| CAP-account | Log in, create account, temp accounts | readers, editors | iOS and Android apps | High |
| CAP-notifications | Inbox and push | readers, editors | iOS and Android apps | High |
| CAP-donations | Donate and campaigns | donors | iOS and Android apps | High |
| CAP-activity | Activity and contributions | readers, editors | iOS and Android apps | Medium |
| CAP-games | Wikipedia games | readers | iOS and Android apps | High |
| CAP-year-in-review | Year in Review | readers | iOS and Android apps | High |
| CAP-settings | Settings, themes, widgets | readers | iOS and Android apps | High |
| CAP-offline | Offline and cached reading | readers | iOS and Android apps | Medium |
| CAP-discover | Discover / For You interests | readers | iOS and Android apps | Medium |

## Onboarding and languages

### CAP-onboarding: First launch and languages

**What it does:** On first launch the reader picks Wikipedia languages and, on iOS, feed personalization steps. Later they can add or change languages in settings.

**Who uses it:** readers, through the iOS and Android apps.

**Rules and limits:**
- iOS onboarding steps include intro, data privacy, languages, personalization intro, interests, and feed preference `wikipedia-ios/WMFComponents/Sources/WMFComponents/Components/App Onboarding/WMFAppOnboardingViewModel.swift`.
- iOS onboarding uses the primary app language, defaulting to English if none is set `wikipedia-ios/Wikipedia/Code/AppOnboardingCoordinator.swift`.
- Android first launch is `InitialOnboardingActivity`, which can open the languages screen `apps-android-wikipedia/app/src/main/java/org/wikipedia/onboarding/InitialOnboardingActivity.kt`.
- Android needs at least two languages to unlock translation `apps-android-wikipedia/app/src/main/java/org/wikipedia/Constants.kt:47`.
- Language variants are stored in `wikipedia-ios/Wikipedia/Code/wikipedia-language-variants.json`; missing variants do not appear in the language picker `wikipedia-ios/docs/languages.md`.

**Platform differences:** iOS onboarding is a multi-step SwiftUI flow. Android onboarding is a Compose activity that focuses on languages and later personalization.

**iOS / Android:**
- iOS: `AppOnboardingCoordinator` presents `WMFAppOnboardingView` `wikipedia-ios/Wikipedia/Code/AppOnboardingCoordinator.swift`.
- Android: `InitialOnboardingActivity` `apps-android-wikipedia/app/src/main/java/org/wikipedia/onboarding/InitialOnboardingActivity.kt`.

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Language variant missing from the mapping file | Onboarding may fail to suggest a variant | `wikipedia-ios/docs/languages.md` |

**Switches:** none found for skipping onboarding in production code. UI-test launch overrides exist behind a compile flag `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:881`.

**Related:** [find and read](journeys/find-and-read-article.md), data: Language in [data-model.md](data-model.md)

**Where in the code:** `wikipedia-ios/Wikipedia/Code/AppOnboardingCoordinator.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/onboarding/InitialOnboardingActivity.kt`

**Confidence:** High - read onboarding entry points in both apps.

## Home / Explore feed

### CAP-home-feed: Home / Explore feed

**What it does:** The Home tab shows daily Wikipedia content: featured articles, news, on this day, and personalized For You modules.

**Who uses it:** readers, through the Home tab.

**Rules and limits:**
- iOS Home is the first tab (`WMFAppTabType.main`) `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:15`.
- Android Home is `NavTab.HOME` and loads `HomeFragment` `apps-android-wikipedia/app/src/main/java/org/wikipedia/navtab/NavTab.kt`.
- iOS shows the home screen on launch after 24 hours away `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:24`.
- Android For You includes Discover prompts and interest-based modules `apps-android-wikipedia/app/src/main/java/org/wikipedia/feed/ForYouContentTab.kt`.

**Platform differences:** iOS tabs are Home, Places, Saved, Activity, Search. Android tabs are Home, Saved, Search (history), Activity, More. Places is a tab on iOS and a separate screen on Android.

**iOS / Android:**
- iOS: `HomeCoordinator` `wikipedia-ios/Wikipedia/Code/HomeCoordinator.swift`.
- Android: `HomeFragment` `apps-android-wikipedia/app/src/main/java/org/wikipedia/feed/HomeFragment.kt`.

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Feed request fails | Feed cards do not load; exact copy not fully traced | `apps-android-wikipedia/app/src/main/java/org/wikipedia/feed/HomeViewModel.kt` |

**Switches:** Home feed settings coordinators on iOS; Android For You module settings `wikipedia-ios/Wikipedia/Code/HomeFeedSettingsCoordinator.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/homefeed/ForYouModulesScreen.kt`.

**Related:** [find and read](journeys/find-and-read-article.md)

**Where in the code:** `wikipedia-ios/Wikipedia/Code/HomeCoordinator.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/feed/HomeFragment.kt`

**Confidence:** High - tab entry points read in both apps.

## Search

### CAP-search: Search articles

**What it does:** Readers type a query and open matching articles. Both apps can mix classic (lexical) search with semantic search when remote config allows it.

**Who uses it:** readers, through the Search tab (iOS) or Search activity (Android).

**Rules and limits:**
- iOS Search is a root tab `wikipedia-ios/Wikipedia/Code/SearchTabCoordinator.swift`.
- Android bottom-nav Search currently opens `HistoryFragment`; dedicated search is `SearchActivity` `apps-android-wikipedia/app/src/main/java/org/wikipedia/navtab/NavTab.kt`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/search/SearchActivity.kt`.
- iOS semantic search stays off unless developer settings or `iosv1.semanticSearchEnabledv2` is on `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Developer Settings/WMFDeveloperSettingsDataController.swift:519`.
- Android interleaved semantic search defaults: list length 10, debounce 500 ms, timeout 5000 ms, enrollment 0 `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/RemoteConfig.kt:85`.
- iOS interleaved defaults match those numbers `wikipedia-ios/WMFData/Sources/WMFData/Models/Developer Settings/WMFFeatureConfigResponse.swift:187`.

**Platform differences:** iOS Search is a tab. Android's Search tab shows history; search itself is a separate activity.

**iOS / Android:**
- iOS: `SearchTabCoordinator` and `WMFArticleSearchDataController` `wikipedia-ios/Wikipedia/Code/SearchTabCoordinator.swift`, `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Shared/WMFArticleSearchDataController.swift`.
- Android: `SearchActivity` / `SearchResultsViewModel` `apps-android-wikipedia/app/src/main/java/org/wikipedia/search/SearchActivity.kt`.

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Semantic request times out | Reader gets the lexical list (iOS interleaved timeout 5000 ms) | `wikipedia-ios/WMFData/Sources/WMFData/Models/Developer Settings/WMFFeatureConfigResponse.swift:179` |

**Switches:** semantic search remote flags and A/B tests `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Semantic Search/WMFSemanticSearchDataController.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/search/interleave/InterleaveSearchAbTest.kt`.

**Related:** [find and read](journeys/find-and-read-article.md)

**Where in the code:** `wikipedia-ios/Wikipedia/Code/SearchTabCoordinator.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/search/SearchActivity.kt`

**Confidence:** High - entry points and remote-config defaults read.

## Article reading

### CAP-article-reading: Read articles and tabs

**What it does:** Readers open an article, follow links, use tabs, view media, and find text in the page. Article HTML comes from the Page Content Service plus local CSS/JS on iOS.

**Who uses it:** readers, through the article view.

**Rules and limits:**
- iOS article screen is `ArticleViewController`; tabs are stored in WMFData `wikipedia-ios/Wikipedia/Code/ArticleViewController.swift`, `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Article Tabs/WMFArticleTabsDataController.swift`.
- iOS cannot delete the last article tab unless a dynamic-tabs experiment allows it `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Article Tabs/WMFArticleTabsDataController.swift:578`.
- Android article screen is `PageActivity` / `PageFragment` `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/PageActivity.kt`.
- Android keeps at most 100 tabs. When the list is over 100, the app removes the tab at index 0 `apps-android-wikipedia/app/src/main/java/org/wikipedia/Constants.kt:46`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/PageFragment.kt:607`.
- iOS article view uses Page Content Service mobile HTML plus files in `Wikipedia/assets` `wikipedia-ios/docs/web_dev.md`.

**Platform differences:** Both apps support article tabs. Android hard-caps tabs at 100. iOS last-tab deletion is gated by an experiment flag.

**iOS / Android:**
- iOS: `ArticleCoordinator` and article tabs `wikipedia-ios/Wikipedia/Code/ArticleCoordinator.swift`.
- Android: `PageActivity` `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/PageActivity.kt`.

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Article fails to load | Article view enters an error state | `wikipedia-ios/Wikipedia/Code/ArticleViewController.swift:18` |

**Switches:** Android read-aloud lead section A/B test `apps-android-wikipedia/app/src/main/java/org/wikipedia/feed/readaloud/ReadAloudLeadSectionABTest.kt`. iOS read-aloud not found in this checkout.

**Related:** [find and read](journeys/find-and-read-article.md), data: Article / Page in [data-model.md](data-model.md)

**Where in the code:** `wikipedia-ios/Wikipedia/Code/ArticleViewController.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/PageFragment.kt`

**Confidence:** High - article entry points and tab limits read.

## Places

### CAP-places: Nearby articles on a map

**What it does:** Readers see Wikipedia articles near a location on a map and can open them.

**Who uses it:** readers.

**Rules and limits:**
- iOS Places is a root tab `wikipedia-ios/Wikipedia/Code/PlacesCoordinator.swift`.
- iOS asks for location the first time Places appears if not already authorized `wikipedia-ios/Wikipedia/Code/PlacesViewController.swift:240`.
- Android Places is `PlacesActivity` with MapLibre `apps-android-wikipedia/app/src/main/java/org/wikipedia/places/PlacesActivity.kt`.
- Android requests fine and coarse location; if both are denied it shows "Location permission is required to see your location on the map. Please try again." `apps-android-wikipedia/app/src/main/java/org/wikipedia/places/PlacesFragment.kt:134`, `apps-android-wikipedia/app/src/main/res/values/strings.xml:1911`.

**Platform differences:** Places is a tab on iOS. On Android it is not a bottom tab; it is opened as its own activity (including from shortcuts).

**iOS / Android:**
- iOS: `PlacesViewController` `wikipedia-ios/Wikipedia/Code/PlacesViewController.swift`.
- Android: `PlacesFragment` `apps-android-wikipedia/app/src/main/java/org/wikipedia/places/PlacesFragment.kt`.

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Location permission denied on Android | "Location permission is required to see your location on the map. Please try again." | `apps-android-wikipedia/app/src/main/res/values/strings.xml:1911` |
| Location not authorized on iOS | App prompts once, then searches the current map region | `wikipedia-ios/Wikipedia/Code/PlacesViewController.swift:240` |

**Switches:** location permission.

**Related:** [platforms.md](platforms.md)

**Where in the code:** `wikipedia-ios/Wikipedia/Code/PlacesViewController.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/places/PlacesFragment.kt`

**Confidence:** High - Places entry points and permission handling read.

## Saved and reading lists

### CAP-saved: Save articles and reading lists

**What it does:** Readers save articles, organize them into lists, download them for offline use, and optionally sync lists to a Wikipedia account.

**Who uses it:** readers, through the Saved tab.

**Rules and limits:**
- Default max is 100 lists and 5000 articles per list on both apps `wikipedia-ios/Wikipedia/Code/ReadingListsController.swift:860`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/Constants.kt:44`.
- Android shows "Can't add to this list. You've reached the limit of %2$d articles per list for \"%1$s\"." `apps-android-wikipedia/app/src/main/res/values/strings.xml:683`.
- iOS sync errors include list-limit and entry-limit messages `wikipedia-ios/WMF Framework/ReadingListsAPIController.swift:29`.
- The default list cannot be deleted `wikipedia-ios/WMF Framework/ReadingListsAPIController.swift:20`.
- Android sync is skipped if the user is logged out, on a temporary account, sync is off, or remote config disables sync `apps-android-wikipedia/app/src/main/java/org/wikipedia/readinglist/sync/ReadingListSyncAdapter.kt:46`.
- iOS saved-article downloads are limited to 12 articles per minute `wikipedia-ios/Wikipedia/Code/SavedArticlesFetcher.swift:62`.
- Lists can be shared as a Special:ReadingLists link `wikipedia-ios/Wikipedia/Code/ShareReadingListCoordinator.swift`.

**Platform differences:** Limits match. Android remote config can disable reading-list sync. iOS asks on logout whether to keep synced articles on the device.

**iOS / Android:**
- iOS: `SavedCoordinator` `wikipedia-ios/Wikipedia/Code/SavedCoordinator.swift`.
- Android: `ReadingListsFragment` `apps-android-wikipedia/app/src/main/java/org/wikipedia/readinglist/ReadingListsFragment.kt`.

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| List is full on Android | Limit message with the list name and 5000 | `apps-android-wikipedia/app/src/main/res/values/strings.xml:683` |
| Sync hits list or entry limit on iOS | "This list is not synced because you have reached the limit..." / entry-limit equivalent | `wikipedia-ios/WMF Framework/ReadingListsAPIController.swift:29` |
| Image download fails for a saved page | "Failed to download images for this saved page." | `wikipedia-ios/Wikipedia/Code/SavedArticlesFetcher.swift:5` |

**Switches:** reading-list sync preference; Android `disableReadingListSync` `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/RemoteConfig.kt:37`.

**Related:** [save and sync](journeys/save-and-sync-reading-list.md), data: Reading list in [data-model.md](data-model.md)

**Where in the code:** `wikipedia-ios/Wikipedia/Code/ReadingListsController.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/readinglist/ReadingListsFragment.kt`

**Confidence:** High - limits and sync gates read in both apps.

## History

### CAP-history: Recently read articles

**What it does:** The app records articles the reader opened so they can return to them.

**Who uses it:** readers.

**Rules and limits:**
- iOS history UI is `WMFHistoryView`; records come from `WMFHistoryDataController` `wikipedia-ios/WMFComponents/Sources/WMFComponents/Components/History/WMFHistoryView.swift`, `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/History /WMFHistoryDataController.swift`.
- Android history is stored as `HistoryEntry` in Room and shown in `HistoryFragment` `apps-android-wikipedia/app/src/main/java/org/wikipedia/history/HistoryEntry.kt`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/history/HistoryFragment.kt`.
- Android Search tab opens history `apps-android-wikipedia/app/src/main/java/org/wikipedia/navtab/NavTab.kt:23`.

**Platform differences:** iOS history is reached from Search. Android's Search tab is the history list.

**iOS / Android:**
- iOS: `WMFHistoryView` `wikipedia-ios/WMFComponents/Sources/WMFComponents/Components/History/WMFHistoryView.swift`.
- Android: `HistoryFragment` `apps-android-wikipedia/app/src/main/java/org/wikipedia/history/HistoryFragment.kt`.

**Errors users can hit:**

No user-facing history-specific error strings were found in the entry screens; load failures surface as empty or error UI.

**Switches:** none found.

**Related:** [find and read](journeys/find-and-read-article.md), data: History in [data-model.md](data-model.md)

**Where in the code:** `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/History /WMFHistoryDataController.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/history/HistoryFragment.kt`

**Confidence:** High - storage and screens identified.

## Editing

### CAP-editing: Edit articles and descriptions

**What it does:** Editors change article wikitext or a short description, preview, and publish. Logged-out edits may use a temporary account or be attributed to the device IP.

**Who uses it:** editors, from the article view.

**Rules and limits:**
- Publishing is irrevocable under CC BY-SA 4.0 `apps-android-wikipedia/app/src/main/res/values/strings.xml:124`.
- Logged-out Android edits warn that they will be attributed to the IP address `apps-android-wikipedia/app/src/main/res/values/strings.xml:125`.
- Visual editor stays off unless remote config enables it; otherwise the source editor is used `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Developer Settings/WMFDeveloperSettingsDataController.swift:512`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/PageActivity.kt:499`.
- iOS can offer a choice of editor `wikipedia-ios/Wikipedia/Code/ChooseEditorSheetCoordinator.swift`.
- Description edits have their own screens `wikipedia-ios/Wikipedia/Code/DescriptionEditViewController.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/descriptions/DescriptionEditActivity.kt`.

**Platform differences:** Both apps gate visual editor on remote config. Android can open visual editor in an external browser when that mode is chosen.

**iOS / Android:**
- iOS: `EditorViewController` and `EditSaveViewController` `wikipedia-ios/Wikipedia/Code/EditorViewController.swift`, `wikipedia-ios/Wikipedia/Code/EditSaveViewController.swift`.
- Android: `EditSectionActivity` `apps-android-wikipedia/app/src/main/java/org/wikipedia/edit/EditSectionActivity.kt`.

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Captcha or hCaptcha required | Challenge is shown; publish retries after success | `wikipedia-ios/Wikipedia/Code/EditSaveViewController.swift:606` |
| Abuse filter warning | User can publish anyway (iOS) or sees a warning | `wikipedia-ios/Wikipedia/Code/EditSaveViewController.swift:654` |
| Abuse filter disallow | "You cannot publish this edit. Please go back and change it." (Android copy) | `apps-android-wikipedia/app/src/main/res/values/strings.xml:348` |
| User or IP blocked | Blocked panel / "Your user account has been blocked from editing on this wiki." | `wikipedia-ios/Wikipedia/Code/EditSaveViewController.swift:672`, `apps-android-wikipedia/app/src/main/res/values/strings.xml:301` |
| Protected page | Error alert | `wikipedia-ios/Wikipedia/Code/EditSaveViewController.swift:699` |
| Edit conflict on Android | "The page has already been modified by a different user..." | `apps-android-wikipedia/app/src/main/res/values/strings.xml:327` |
| Spam blacklist links | "Links to blocked domains (%s) detected..." | `apps-android-wikipedia/app/src/main/res/values/strings.xml:260` |

**Switches:** `visualEditorEnabled` remote config; temp accounts per wiki.

**Related:** [edit an article](journeys/edit-an-article.md)

**Where in the code:** `wikipedia-ios/Wikipedia/Code/EditSaveViewController.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/edit/EditSectionActivity.kt`

**Confidence:** High - publish failure handling read in both apps.

## Suggested edits

### CAP-suggested-edits: Suggested edits and image tasks

**What it does:** Editors get guided tasks such as adding images, image tags, article descriptions, and reviewing recent edits.

**Who uses it:** editors.

**Rules and limits:**
- iOS image recommendations have onboarding modal and tooltips `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Image Recommendations/WMFImageRecommendationsDataController.swift`.
- iOS growth tasks fetch image recommendations per project `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Growth Tasks/WMFGrowthTasksDataController.swift`.
- Android suggested edits live under `suggestededits/` including image recs, image tags, recent edits, and vandalism patrol `apps-android-wikipedia/app/src/main/java/org/wikipedia/suggestededits/SuggestionsActivity.kt`.

**Platform differences:** Android has a broader suggested-edits task hub, including vandalism patrol. iOS focuses on image recommendations and growth tasks.

**iOS / Android:**
- iOS: `WMFImageRecommendationsView` `wikipedia-ios/WMFComponents/Sources/WMFComponents/Components/Suggested Edits/Image Recommendations/WMFImageRecommendationsView.swift`.
- Android: `SuggestedEditsTasksActivity` `apps-android-wikipedia/app/src/main/java/org/wikipedia/suggestededits/SuggestedEditsTasksActivity.kt`.

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Publish of a suggested edit fails | Same edit-publish errors as CAP-editing | `wikipedia-ios/Wikipedia/Code/EditSaveViewController.swift:599` |

**Switches:** login state; task availability from the server (likely).

**Related:** [edit an article](journeys/edit-an-article.md)

**Where in the code:** `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Image Recommendations/WMFImageRecommendationsDataController.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/suggestededits/SuggestedEditsTasksActivity.kt`

**Confidence:** Medium - folders and entry screens read; not every task path traced end to end.

## Talk pages

### CAP-talk: Talk pages

**What it does:** Editors read discussion pages, reply, and use templates.

**Who uses it:** editors.

**Rules and limits:**
- iOS user talk is opened by `UserTalkCoordinator` `wikipedia-ios/Wikipedia/Code/TalkPageCoordinator.swift`.
- Android talk topics are `TalkTopicsActivity`; replies are `TalkReplyActivity` `apps-android-wikipedia/app/src/main/java/org/wikipedia/talk/TalkTopicsActivity.kt`.
- Android shows a temporary-account or logged-out notice when posting `apps-android-wikipedia/app/src/main/java/org/wikipedia/talk/TalkReplyActivity.kt:211`.

**Platform differences:** Both apps support talk replies. Android stores seen talk pages and templates in Room `apps-android-wikipedia/app/src/main/java/org/wikipedia/database/AppDatabase.kt:39`.

**iOS / Android:**
- iOS: `UserTalkCoordinator` `wikipedia-ios/Wikipedia/Code/TalkPageCoordinator.swift`.
- Android: `TalkTopicsActivity` `apps-android-wikipedia/app/src/main/java/org/wikipedia/talk/TalkTopicsActivity.kt`.

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Posting while logged out or on a temp account | Dialog explaining temporary / anonymous editing | `apps-android-wikipedia/app/src/main/java/org/wikipedia/talk/TalkReplyActivity.kt:565` |

**Switches:** login / temp account state.

**Related:** [domain-glossary.md](domain-glossary.md)

**Where in the code:** `wikipedia-ios/Wikipedia/Code/TalkPageCoordinator.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/talk/TalkReplyActivity.kt`

**Confidence:** Medium - entry screens read; full reply API path not traced end to end.

## Watchlist

### CAP-watchlist: Watch pages

**What it does:** A logged-in editor can watch pages and see recent changes to them.

**Who uses it:** editors.

**Rules and limits:**
- iOS watch requires a permanent account; otherwise the login screen is shown `wikipedia-ios/Wikipedia/Code/WatchlistController.swift:45`.
- iOS watchlist can include the reader's Wikipedia languages plus Commons and Wikidata `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Watchlist/WMFWatchlistDataController.swift:21`.
- Android watchlist fetch uses `assert=user` and logs the user out if not logged in `apps-android-wikipedia/app/src/main/java/org/wikipedia/dataclient/Service.kt:642`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/watchlist/WatchlistFragment.kt:191`.
- Watch can be temporary with an expiry `wikipedia-ios/Wikipedia/Code/WatchlistController.swift:43`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/watchlist/WatchlistExpiry.kt`.

**Platform differences:** Both require login. Android watchlist request limit is 500 items per wiki in the API query.

**iOS / Android:**
- iOS: `WatchlistFlowCoordinator` `wikipedia-ios/Wikipedia/Code/WatchlistFlowCoordinator.swift`.
- Android: `WatchlistActivity` `apps-android-wikipedia/app/src/main/java/org/wikipedia/watchlist/WatchlistActivity.kt`.

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Watch while not permanently logged in on iOS | Login screen | `wikipedia-ios/Wikipedia/Code/WatchlistController.swift:45` |
| Watchlist load while logged out on Android | Screen closes and logout bail-out runs | `apps-android-wikipedia/app/src/main/java/org/wikipedia/watchlist/WatchlistFragment.kt:191` |

**Switches:** login state; watchlist filters.

**Related:** [log in](journeys/log-in-or-create-account.md)

**Where in the code:** `wikipedia-ios/Wikipedia/Code/WatchlistController.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/watchlist/WatchlistViewModel.kt`

**Confidence:** High - login gates read.

## Account

### CAP-account: Log in, create account, temp accounts

**What it does:** Readers can create a Wikipedia account, log in (including 2FA, email codes, and captcha), or edit with a temporary account. Profile holds account actions.

**Who uses it:** readers and editors.

**Rules and limits:**
- Android username cannot contain `# < > [ ] | { } / @` `apps-android-wikipedia/app/src/main/java/org/wikipedia/createaccount/CreateAccountActivity.kt:417`.
- Android password must be at least 8 characters and cannot equal the username `apps-android-wikipedia/app/src/main/java/org/wikipedia/createaccount/CreateAccountActivity.kt:409`.
- iOS create-account requires a username, password, and matching confirmation; empty fields show "You must enter a username, password, and password confirmation to create an account." `wikipedia-ios/Wikipedia/Code/WMFAccountCreationViewController.swift:445`.
- Temporary account names start with `~` `wikipedia-ios/Wikipedia/Code/WMFAuthenticationManager.swift:289`.
- Android temporary accounts expire after 90 days `apps-android-wikipedia/app/src/main/java/org/wikipedia/auth/AccountUtil.kt:27`.
- iOS stores username and password in the Keychain `wikipedia-ios/Wikipedia/Code/KeychainCredentialsManager.swift`.
- Logout on iOS warns that local notifications and messages will be deleted `wikipedia-ios/WMFLocalizations/Sources/WMFNativeLocalizations/CommonStrings.swift:712`.
- iOS may ask whether to keep synced saved articles on the device after logout `wikipedia-ios/Wikipedia/Code/UIViewController+Extensions.swift:248`.
- Android logout turns reading-list sync off and clears the account, cookies, and local notifications `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/LogoutPreference.kt:63`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/WikipediaApp.kt:260`.

**Platform differences:** Both support 2FA, email codes, captcha, and temp accounts. Credential storage differs (Keychain vs Android AccountManager / cookies).

**iOS / Android:**
- iOS: `WMFLoginViewController` and `WMFAccountCreationViewController` `wikipedia-ios/Wikipedia/Code/WMFLoginViewController.swift`, `wikipedia-ios/Wikipedia/Code/WMFAccountCreationViewController.swift`.
- Android: `LoginActivity` and `CreateAccountActivity` `apps-android-wikipedia/app/src/main/java/org/wikipedia/login/LoginActivity.kt`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/createaccount/CreateAccountActivity.kt`.

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Wrong password | Server message shown | `wikipedia-ios/Wikipedia/Code/WMFAccountLoginLogoutFetcher.swift:215` |
| Invalid 2FA code | "Invalid code" | `wikipedia-ios/Wikipedia/Code/WMFAccountLoginLogoutFetcher.swift:49` |
| Invalid Android username | "Invalid characters in username" | `apps-android-wikipedia/app/src/main/res/values/strings.xml:209` |
| iOS create-account fields empty | "You must enter a username, password, and password confirmation to create an account." | `wikipedia-ios/Wikipedia/Code/WMFAccountCreationViewController.swift:445` |
| iOS passwords do not match | "Passwords do not match" | `wikipedia-ios/Wikipedia/Code/WMFAccountCreationViewController.swift:114` |
| Captcha / hCaptcha / 2FA / email code required | Extra challenge UI | `apps-android-wikipedia/app/src/main/java/org/wikipedia/login/LoginActivity.kt:323` |
| Temporary password | Must set a new password | `wikipedia-ios/Wikipedia/Code/WMFAccountLoginLogoutFetcher.swift:238` |
| IP blocked from creating accounts | "Sorry, your IP address is currently blocked from creating new accounts." | `apps-android-wikipedia/app/src/main/res/values/strings.xml:241` |

**Switches:** temp accounts enabled per wiki `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Temp Accounts/WMFTempAccountDataController.swift`.

**Related:** [log in](journeys/log-in-or-create-account.md)

**Where in the code:** `wikipedia-ios/Wikipedia/Code/WMFAuthenticationManager.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/login/LoginActivity.kt`

**Confidence:** High - login error paths read.

## Notifications

### CAP-notifications: Inbox and push

**What it does:** Logged-in users see Wikipedia notifications and can receive push alerts.

**Who uses it:** readers and editors with an account.

**Rules and limits:**
- iOS uses APNs (`aps-environment`) and a notification service extension `wikipedia-ios/Wikipedia/Wikipedia.entitlements`, `wikipedia-ios/NotificationServiceExtension/NotificationService.swift`.
- If push content cannot be resolved, iOS shows "New activity on Wikipedia" `wikipedia-ios/NotificationServiceExtension/NotificationService.swift:19`.
- Android Play/dev/beta/alpha flavors use Firebase Cloud Messaging; F-Droid stubs push out `apps-android-wikipedia/app/src/extra/java/org/wikipedia/push/WikipediaFirebaseMessagingService.kt`, `apps-android-wikipedia/app/src/fdroid/java/org/wikipedia/push/WikipediaFirebaseMessagingService.kt`.
- Android polls for unread notifications and can request `POST_NOTIFICATIONS` after login `apps-android-wikipedia/app/src/main/java/org/wikipedia/notifications/PollNotificationWorker.kt`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/notifications/NotificationPresenter.kt:51`.

**Platform differences:** iOS push is APNs. Android F-Droid has no Firebase push and falls back to polling.

**iOS / Android:**
- iOS: `NotificationsCoordinator` `wikipedia-ios/Wikipedia/Code/NotificationsCoordinator.swift`.
- Android: `NotificationActivity` `apps-android-wikipedia/app/src/main/java/org/wikipedia/notifications/NotificationActivity.kt`.

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Notification permission denied | Notifications are not shown | `apps-android-wikipedia/app/src/main/java/org/wikipedia/notifications/NotificationPresenter.kt:57` |
| Push payload cannot be parsed on iOS | Fallback body "New activity on Wikipedia" | `wikipedia-ios/NotificationServiceExtension/NotificationService.swift:19` |

**Switches:** push settings; Android notifications experiments `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/RemoteConfig.kt:62`.

**Related:** [platforms.md](platforms.md)

**Where in the code:** `wikipedia-ios/NotificationServiceExtension/NotificationService.swift`, `apps-android-wikipedia/app/src/extra/java/org/wikipedia/push/WikipediaFirebaseMessagingService.kt`

**Confidence:** High - push wiring read for both apps.

## Donations

### CAP-donations: Donate and campaigns

**What it does:** Donors can give through in-app payment prompts or other payment methods. Campaign banners and donation reminders can appear while reading.

**Who uses it:** donors.

**Rules and limits:**
- iOS offers Apple Pay or another payment method `wikipedia-ios/Wikipedia/Code/DonateCoordinator.swift:242`.
- iOS payments entitlement uses Adyen merchant IDs `wikipedia-ios/Wikipedia/Wikipedia.entitlements:18`.
- Android Google Pay lives in `src/extra` and is stubbed out on F-Droid `apps-android-wikipedia/app/src/extra/java/org/wikipedia/donate/GooglePayComponent.kt`, `apps-android-wikipedia/app/src/fdroid/java/org/wikipedia/donate/GooglePayComponent.kt`.
- Android donation reminder is limited to country `NL`, at most 2 prompts, and a date through 2026-11-09 `apps-android-wikipedia/app/src/main/java/org/wikipedia/donate/donationreminder/DonationReminderHelper.kt:18`.
- Year in Review can hide donate in configured countries `wikipedia-ios/WMFData/Sources/WMFData/Models/Developer Settings/WMFFeatureConfigResponse.swift:42`.

**Platform differences:** iOS uses Apple Pay. Android uses Google Pay except on F-Droid, where Google Pay is unavailable.

**iOS / Android:**
- iOS: `DonateCoordinator` `wikipedia-ios/Wikipedia/Code/DonateCoordinator.swift`.
- Android: `DonateDialog` `apps-android-wikipedia/app/src/main/java/org/wikipedia/donate/DonateDialog.kt`.

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Google Pay check fails | Donate UI error state | `apps-android-wikipedia/app/src/main/java/org/wikipedia/donate/DonateViewModel.kt:18` |
| F-Droid build | Google Pay reports unavailable | `apps-android-wikipedia/app/src/fdroid/java/org/wikipedia/donate/GooglePayComponent.kt:9` |

**Switches:** fundraising campaign config; donation reminder experiment; country hide lists.

**Related:** [donate](journeys/donate.md)

**Where in the code:** `wikipedia-ios/Wikipedia/Code/DonateCoordinator.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/donate/DonateDialog.kt`

**Confidence:** High - payment entry points read.

## Activity

### CAP-activity: Activity and contributions

**What it does:** The Activity tab shows reading and editing stats, and can surface Year in Review.

**Who uses it:** readers and editors.

**Rules and limits:**
- iOS Activity is tab `recent` `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:18`.
- Android Activity is `NavTab.EDITS` loading `ActivityTabFragment` `apps-android-wikipedia/app/src/main/java/org/wikipedia/navtab/NavTab.kt:27`.
- iOS Activity can be customized `wikipedia-ios/WMFComponents/Sources/WMFComponents/Components/Activity Tab/WMFActivityTabCustomizeView.swift`.

**Platform differences:** Both have an Activity tab. Exact cards differ; both can show Year in Review entry points.

**iOS / Android:**
- iOS: `WMFActivityTabView` `wikipedia-ios/WMFComponents/Sources/WMFComponents/Components/Activity Tab/WMFActivityTabView.swift`.
- Android: `ActivityTabFragment` `apps-android-wikipedia/app/src/main/java/org/wikipedia/activitytab/ActivityTabFragment.kt`.

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Stats fail to load | Empty or error state (likely) | `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Activity Tab/WMFActivityTabDataController.swift` |

**Switches:** login state for contribution stats (likely).

**Related:** [CAP-year-in-review](capabilities.md)

**Where in the code:** `wikipedia-ios/Wikipedia/Code/ActivityTabCoordinator.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/activitytab/ActivityTabFragment.kt`

**Confidence:** Medium - tab screens identified; not every stat card traced.

## Games

### CAP-games: Wikipedia games

**What it does:** Readers play a daily "Which came first" / On this day game and can view an archive.

**Who uses it:** readers.

**Rules and limits:**
- iOS game is Which Came First `wikipedia-ios/Wikipedia/Code/WhichCameFirstCoordinator.swift`.
- Android hub currently lists WHICH_CAME_FIRST, titled with the On this day game string, for languages en, de, fr, es, pt, ru, ar, tr, zh plus variants `apps-android-wikipedia/app/src/main/java/org/wikipedia/games/WikiGames.kt`.
- Game sessions are stored on device `wikipedia-ios/WMFData/Sources/WMFData/Resources/WMFData.xcdatamodeld/.xccurrentversion`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/games/db/DailyGameHistory.kt`.

**Platform differences:** Same game family; Android gates by language list.

**iOS / Android:**
- iOS: `WhichCameFirstCoordinator` `wikipedia-ios/Wikipedia/Code/WhichCameFirstCoordinator.swift`.
- Android: `OnThisDayGameActivity` `apps-android-wikipedia/app/src/main/java/org/wikipedia/games/onthisday/OnThisDayGameActivity.kt`.

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Not enough questions | Game cannot start (`insufficientQuestions`) | `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Games/WMFGamesDataController.swift:22` |

**Switches:** language support; announcement suppression in UI tests.

**Related:** [domain-glossary.md](domain-glossary.md)

**Where in the code:** `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Games/WMFGamesDataController.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/games/WikiGames.kt`

**Confidence:** High - game entry points read.

## Year in Review

### CAP-year-in-review: Year in Review

**What it does:** During a configured window, readers can open a yearly recap of reading (and sometimes editing) with shareable slides.

**Who uses it:** readers.

**Rules and limits:**
- Target year is 2026 `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Year In Review/WMFYearInReviewDataController.swift:23`.
- App Store iOS builds need `yirMinAppVersion`; without it Year in Review stays hidden `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Year In Review/WMFYearInReviewDataController.swift:66`.
- Android hides Year in Review if the device lacks OpenGL ES 3.0, the country is in `hideCountryCodes`, the version is below `yirMinAppVersion`, or the date is outside the active window `apps-android-wikipedia/app/src/main/java/org/wikipedia/yearinreview/data/YearInReviewAvailability.kt:19`.
- Config is read from `yirv3` `wikipedia-ios/WMFData/Sources/WMFData/Models/Developer Settings/WMFFeatureConfigResponse.swift:139`.

**Platform differences:** Android also requires OpenGL ES 3.0. Both honor country hide lists and minimum app version.

**iOS / Android:**
- iOS: `YearInReviewCoordinator` `wikipedia-ios/Wikipedia/Code/YearInReviewCoordinator.swift`.
- Android: `YearInReviewActivity` `apps-android-wikipedia/app/src/main/java/org/wikipedia/yearinreview/presentation/YearInReviewActivity.kt`.

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Feature not available | Entry point hidden | `apps-android-wikipedia/app/src/main/java/org/wikipedia/yearinreview/data/YearInReviewAvailability.kt:26` |

**Switches:** remote `yirv3` config; developer force flags.

**Related:** [CAP-activity](capabilities.md)

**Where in the code:** `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Year In Review/WMFYearInReviewDataController.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/yearinreview/data/YearInReviewAvailability.kt`

**Confidence:** High - availability rules read.

## Settings, themes, widgets

### CAP-settings: Settings, themes, widgets

**What it does:** Readers change theme, languages, notifications, and other preferences, and can add home-screen widgets.

**Who uses it:** readers.

**Rules and limits:**
- Both apps offer Light, Dark, Black, and Sepia themes `wikipedia-ios/WMF Framework/Theme.swift:833`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/theme/Theme.kt:11`.
- iOS production widgets: Picture of the Day, Random, On this day, Top read, Featured article. Search widgets are DEBUG-only `wikipedia-ios/Widgets/Extension/Widgets.swift`.
- Android widgets: Search, Featured article, Reading challenge, Random article `apps-android-wikipedia/app/src/main/java/org/wikipedia/widgets/WidgetTypes.kt`.
- iOS also has a Continue Reading widget target `wikipedia-ios/Wikipedia/Wikipedia-Info.plist:121`.

**Platform differences:** Widget sets differ. iOS Search widgets are not in release builds.

**iOS / Android:**
- iOS: `SettingsCoordinator` `wikipedia-ios/Wikipedia/Code/SettingsCoordinator.swift`.
- Android: `SettingsActivity` declared in `apps-android-wikipedia/app/src/main/AndroidManifest.xml:139`.

**Errors users can hit:**

No settings-specific user error strings were required for the main preference screens.

**Switches:** many preference toggles in Settings.

**Related:** [platforms.md](platforms.md)

**Where in the code:** `wikipedia-ios/Wikipedia/Code/SettingsCoordinator.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/Prefs.kt`

**Confidence:** High - themes and widget lists read.

## Offline reading

### CAP-offline: Offline and cached reading

**What it does:** Saved articles can be downloaded so the reader can open them without a network. Recently viewed pages may also be served from cache.

**Who uses it:** readers.

**Rules and limits:**
- iOS downloads saved articles at most 12 per minute and can show "Failed to download images for this saved page." `wikipedia-ios/Wikipedia/Code/SavedArticlesFetcher.swift:5`.
- iOS can check whether an article is cached `wikipedia-ios/Wikipedia/Code/ArticleFetcher.swift:444`.
- Android stores offline files as `OfflineObject` and downloads saved pages in `SavedPageSyncService` `apps-android-wikipedia/app/src/main/java/org/wikipedia/offline/db/OfflineObject.kt`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/savedpages/SavedPageSyncService.kt`.
- Android has an offline cache interceptor for HTTP `apps-android-wikipedia/app/src/main/java/org/wikipedia/dataclient/okhttp/OfflineCacheInterceptor.kt`.

**Platform differences:** Both download saved pages. Implementation differs (iOS fetcher vs Android WorkManager service).

**iOS / Android:**
- iOS: `SavedArticlesFetcher` `wikipedia-ios/Wikipedia/Code/SavedArticlesFetcher.swift`.
- Android: `SavedPageSyncService` `apps-android-wikipedia/app/src/main/java/org/wikipedia/savedpages/SavedPageSyncService.kt`.

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Saved page images fail to download on iOS | "Failed to download images for this saved page." | `wikipedia-ios/Wikipedia/Code/SavedArticlesFetcher.swift:5` |
| Android download while offline | Download waits / skips until network returns (likely) | `apps-android-wikipedia/app/src/main/java/org/wikipedia/savedpages/SavedPageSyncService.kt:137` |

**Switches:** save-for-offline behavior tied to saved pages.

**Related:** [save and sync](journeys/save-and-sync-reading-list.md)

**Where in the code:** `wikipedia-ios/Wikipedia/Code/SavedArticlesFetcher.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/savedpages/SavedPageSyncService.kt`

**Confidence:** Medium - download paths identified; full offline article-open path not traced end to end.

## Discover

### CAP-discover: Discover / For You interests

**What it does:** Readers can opt into interest-based recommendations: For You on the home feed, and Discover lists on iOS Saved.

**Who uses it:** readers.

**Rules and limits:**
- iOS Discover stays off unless remote `discoverExperimentEnabled` is true or a developer setting forces it `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Discover/WMFDiscoverDataController.swift:42`.
- Default control percentage is 100, so a release without the remote key exposes nobody `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Discover/WMFDiscoverDataController.swift:26`.
- Only experiment group B sees Discover UI `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Discover/WMFDiscoverDataController.swift:53`.
- Android For You includes Discover modules and interest pickers `apps-android-wikipedia/app/src/main/java/org/wikipedia/feed/ForYouContentTab.kt`.

**Platform differences:** iOS Discover is an experiment gated on Saved. Android Discover-style modules sit on the Home For You feed.

**iOS / Android:**
- iOS: `DiscoverSetupCoordinator` `wikipedia-ios/Wikipedia/Code/DiscoverSetupCoordinator.swift`.
- Android: For You Discover modules `apps-android-wikipedia/app/src/main/java/org/wikipedia/feed/ForYouContentTab.kt`.

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Experiment off or control group | Discover UI is hidden | `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Discover/WMFDiscoverDataController.swift:53` |

**Switches:** `discoverExperimentEnabled`, control percentage, developer settings.

**Related:** [CAP-home-feed](capabilities.md)

**Where in the code:** `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Discover/WMFDiscoverDataController.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/feed/ForYouContentTab.kt`

**Confidence:** Medium - availability gates read; full recommendation ranking not traced.
