---
id: PROD-data-model
type: product-page
title: Wikipedia data model
status: draft
updated: 2026-12-30
source_commits:
  ios: d66122b86613ad694b1f0677ce4885c323b5efef
  android: 605cf785dcf36a1f429582e40fc72d99e2f35376
---

# Data model, in plain language

The "nouns" of the product: what is stored, how the pieces relate, and the states each
one moves through. Field-level detail only where it changes product behavior.

## Map

```mermaid
erDiagram
  READER ||--o{ READING_LIST : keeps
  READING_LIST ||--o{ SAVED_ARTICLE : contains
  READER ||--o{ HISTORY_ENTRY : viewed
  READER ||--o{ ARTICLE_TAB : opens
  ARTICLE ||--o{ HISTORY_ENTRY : recorded_as
  ARTICLE ||--o{ SAVED_ARTICLE : saved_as
  ACCOUNT ||--o{ READING_LIST : syncs
  ACCOUNT ||--o{ WATCHLIST_ITEM : watches
  ACCOUNT ||--o{ NOTIFICATION : receives
```

## Entities

### Article / Page

A Wikipedia page the reader can open. iOS stores pages in WMFData as `CDPage` and in older ArticleData as `Article`. Android loads pages through `PageActivity` and stores related rows such as `PageImage` and `PageTopic`.

- **Key fields:** title, wiki/language, URL
- **States:** iOS article view: `initial` -> `loading` -> `loaded` or `error` `wikipedia-ios/Wikipedia/Code/ArticleViewController.swift:13`
- **Belongs to / has many:** history entries, saved-list entries, tabs

iOS: `wikipedia-ios/WMFData/Sources/WMFData/Resources/WMFData.xcdatamodeld/.xccurrentversion`, `wikipedia-ios/Wikipedia/Code/ArticleData.xcdatamodeld/ArticleData 2.xcdatamodel/contents`
Android: `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/PageActivity.kt`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/database/AppDatabase.kt:51`

### Reading list

A named collection of saved articles. Both apps default to 100 lists and 5000 articles per list.

- **Key fields:** name, articles, default-list flag
- **States:** local only, or synced when a permanent account is logged in and sync is on
- **Belongs to / has many:** many saved articles

iOS: `wikipedia-ios/WMF Framework/Wikipedia.xcdatamodeld/Wikipedia 8.xcdatamodel/contents`, `wikipedia-ios/Wikipedia/Code/ReadingListsController.swift:860`
Android: `apps-android-wikipedia/app/src/main/java/org/wikipedia/readinglist/database/ReadingList.kt`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/Constants.kt:44`

### Saved article / Reading list page

An article kept in a list, optionally downloaded for offline reading.

- **Key fields:** title, list membership, download state
- **States:** saved; downloading; downloaded; download failed
- **Belongs to / has many:** belongs to a reading list

iOS: `wikipedia-ios/WMF Framework/Wikipedia.xcdatamodeld/Wikipedia 8.xcdatamodel/contents`, `wikipedia-ios/Wikipedia/Code/SavedArticlesFetcher.swift`
Android: `apps-android-wikipedia/app/src/main/java/org/wikipedia/readinglist/database/ReadingListPage.kt`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/offline/db/OfflineObject.kt`

### History entry

A record that the reader opened an article.

- **Key fields:** title, timestamp, source
- **States:** present until the reader clears history (clear path not fully traced)
- **Belongs to / has many:** belongs to the device; not the same as a saved article

iOS: `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/History /WMFHistoryDataController.swift`, `wikipedia-ios/Wikipedia/Code/ArticleData.xcdatamodeld/ArticleData 2.xcdatamodel/contents`
Android: `apps-android-wikipedia/app/src/main/java/org/wikipedia/history/HistoryEntry.kt`

### Article tab

An open article stack the reader can switch between.

- **Key fields:** identifier, current flag, items
- **States:** current or background; iOS cannot delete the last tab unless dynamic-tabs v2 is on
- **Belongs to / has many:** many page items

iOS: `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Article Tabs/WMFArticleTabsDataController.swift:578`
Android: `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/tabs/Tab.kt`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/Constants.kt:46`

### Account

A Wikipedia login. Can be logged out, temporary (`~` username), or permanent.

- **Key fields:** username, password/session, temp vs permanent
- **States:** logged out -> temporary -> permanent; logout returns to logged out
- **Belongs to / has many:** synced reading lists, watchlist, notifications

iOS: `wikipedia-ios/Wikipedia/Code/WMFAuthenticationManager.swift:268`, `wikipedia-ios/Wikipedia/Code/KeychainCredentialsManager.swift`
Android: `apps-android-wikipedia/app/src/main/java/org/wikipedia/auth/AccountUtil.kt`

### Watchlist item

A page the logged-in editor is watching.

- **Key fields:** title, wiki, expiry
- **States:** watched indefinitely, watched until expiry, unwatched
- **Belongs to / has many:** belongs to a permanent account

iOS: `wikipedia-ios/Wikipedia/Code/WatchlistController.swift:45`
Android: `apps-android-wikipedia/app/src/main/java/org/wikipedia/watchlist/WatchlistViewModel.kt:186`

### Notification

An inbox item from Wikipedia, optionally delivered as push.

- **Key fields:** type, unread flag, wiki
- **States:** unread -> read; deleted on Android logout
- **Belongs to / has many:** belongs to a logged-in account

iOS: `wikipedia-ios/WMF Framework/Remote Notifications/Model/RemoteNotifications.xcdatamodeld/RemoteNotifications 3.xcdatamodel/contents`
Android: `apps-android-wikipedia/app/src/main/java/org/wikipedia/notifications/db/Notification.kt`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/WikipediaApp.kt:273`

### Language

A Wikipedia language the reader has chosen for the app.

- **Key fields:** language code, optional variant
- **States:** primary language plus additional languages
- **Belongs to / has many:** drives feed, search, and watchlist wikis

iOS: `wikipedia-ios/Wikipedia/Code/wikipedia-language-variants.json`, `wikipedia-ios/docs/languages.md`
Android: `apps-android-wikipedia/app/src/main/java/org/wikipedia/Constants.kt:47`

### Game session

A daily Which came first / On this day game play.

- **Key fields:** date, answers, score
- **States:** in progress, completed, archive play
- **Belongs to / has many:** stored on device

iOS: `wikipedia-ios/WMFData/Sources/WMFData/Resources/WMFData.xcdatamodeld/.xccurrentversion`
Android: `apps-android-wikipedia/app/src/main/java/org/wikipedia/games/db/DailyGameHistory.kt`

### Year in Review report

A yearly recap built from local reading history, shown only when remote config allows it.

- **Key fields:** year 2026, slides, data-rich vs low-data
- **States:** hidden, entry point, in progress, completed
- **Belongs to / has many:** many slides

iOS: `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Year In Review/WMFYearInReviewDataController.swift:23`
Android: `apps-android-wikipedia/app/src/main/java/org/wikipedia/yearinreview/data/YearInReviewAvailability.kt`

### Discover interest

A topic or article the reader picked for recommendations.

- **Key fields:** interest, recommendations
- **States:** experiment off, control group (hidden), group B (visible)
- **Belongs to / has many:** recommendations

iOS: `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Discover/WMFDiscoverDataController.swift:53`
Android: `apps-android-wikipedia/app/src/main/java/org/wikipedia/feed/personalization/db/entity/InterestTopic.kt`

## Where the data lives

Wikipedia servers remain the system of record for articles, accounts, watchlists, and synced reading lists. On iOS, the phone keeps Core Data stores (WMFData 10, Wikipedia 8, RemoteNotifications 3, Cache 2, plus ArticleData), the Keychain for credentials, UserDefaults, and an app-group container shared with widgets `wikipedia-ios/WMFData/Sources/WMFData/Resources/WMFData.xcdatamodeld/.xccurrentversion`, `wikipedia-ios/WMF Framework/Wikipedia.xcdatamodeld/.xccurrentversion`, `wikipedia-ios/Wikipedia/Wikipedia.entitlements:25`. On Android, the phone keeps Room database `wikipedia.db` version 35, preferences, and offline files `apps-android-wikipedia/app/src/main/java/org/wikipedia/database/AppDatabase.kt:47`. Logout on Android clears the account, cookies, and local notifications; iOS warns that local notifications and messages will be deleted and may ask whether to keep synced saved articles `apps-android-wikipedia/app/src/main/java/org/wikipedia/WikipediaApp.kt:260`, `wikipedia-ios/WMFLocalizations/Sources/WMFNativeLocalizations/CommonStrings.swift:712`.
