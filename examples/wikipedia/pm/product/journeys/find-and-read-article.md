---
id: JRN-find-and-read-article
type: journey
title: Find and read an article
status: draft
updated: 2026-12-30
source_commits:
  ios: d66122b86613ad694b1f0677ce4885c323b5efef
  android: 605cf785dcf36a1f429582e40fc72d99e2f35376
capabilities: [CAP-search, CAP-article-reading, CAP-home-feed, CAP-history]
---

# Journey: Find and read an article

**Actor:** reader  **Trigger:** the reader wants a Wikipedia article  **Outcome:** the article is open and readable, and the visit is recorded in history

## The flow

```mermaid
sequenceDiagram
  actor Reader
  participant App as Wikipedia app
  participant Wiki as Wikipedia APIs
  Reader->>App: Open Home, Search, or a link
  App->>Wiki: Request search or article HTML
  Wiki-->>App: Results or mobile HTML
  App-->>Reader: Article view
  App->>App: Record history
```

## Step by step

| # | What the user does or sees | What the system does | Code |
|---|----------------------------|----------------------|------|
| 1 | Opens the app on Home, or uses Search | iOS Home is tab `main`; Android Home is `NavTab.HOME` | `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:15`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/navtab/NavTab.kt:12` |
| 2 | Types a query | iOS Search tab searches; Android Search tab shows history, and search itself is `SearchActivity` | `wikipedia-ios/Wikipedia/Code/SearchTabCoordinator.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/navtab/NavTab.kt:23`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/search/SearchActivity.kt` |
| 3 | Taps a result or a feed card | The article screen loads | `wikipedia-ios/Wikipedia/Code/ArticleViewController.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/PageActivity.kt` |
| 4 | Reads the article, follows links, uses tabs | iOS uses Page Content Service HTML plus local CSS/JS; Android uses `PageFragment` | `wikipedia-ios/docs/web_dev.md`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/PageFragment.kt` |
| 5 | Later returns to History | The visit is stored | `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/History /WMFHistoryDataController.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/history/HistoryEntry.kt` |

**On each app:** iOS Search is a root tab (`SearchTabCoordinator`). Android's Search tab opens `HistoryFragment`; dedicated search is `SearchActivity`. Both apps keep article tabs. Android caps tabs at 100. iOS cannot delete the last tab unless dynamic-tabs v2 is on.

## Business rules

- After 24 hours away, iOS shows Home on launch `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:24`.
- iOS semantic search stays off unless developer settings or `semanticSearchEnabledv2` is on `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Developer Settings/WMFDeveloperSettingsDataController.swift:519`.
- Android interleaved semantic search defaults: 10 results, 500 ms debounce, 5000 ms timeout `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/RemoteConfig.kt:85`.
- Android cannot keep more than 100 tabs `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/PageFragment.kt:607`.
- iOS cannot delete the last article tab unless `shouldShowMoreDynamicTabsV2` `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Article Tabs/WMFArticleTabsDataController.swift:578`.

## What can go wrong

| Situation | What the user experiences | What the system does | Code |
|-----------|---------------------------|----------------------|------|
| Article fails to load on iOS | Article view error state | Sets `ViewState.error` | `wikipedia-ios/Wikipedia/Code/ArticleViewController.swift:18` |
| Semantic search times out | Lexical results | Timeout 5000 ms | `wikipedia-ios/WMFData/Sources/WMFData/Models/Developer Settings/WMFFeatureConfigResponse.swift:181`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/RemoteConfig.kt:89` |
| No matching search results | Empty results UI (exact copy not fully traced) | Search returns an empty list | `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Shared/WMFArticleSearchDataController.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/search/SearchResultsViewModel.kt` |

## Events and notifications

- Article and search interactions are sent through Event Platform `wikipedia-ios/WMF Framework/Event Platform/EventPlatformClient.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/analytics/eventplatform/EventPlatformClient.kt`.

## Open questions

- What exact copy does Android show when an article fails to load?
- Does iOS show a user-facing edit-conflict message when reading after a failed edit? No `edit conflict` string was found in iOS Swift sources.
