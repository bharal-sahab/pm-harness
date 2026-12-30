---
id: JRN-save-and-sync-reading-list
type: journey
title: Save and sync a reading list
status: draft
updated: 2026-12-30
source_commits:
  ios: d66122b86613ad694b1f0677ce4885c323b5efef
  android: 605cf785dcf36a1f429582e40fc72d99e2f35376
capabilities: [CAP-saved, CAP-offline, CAP-account]
---

# Journey: Save and sync a reading list

**Actor:** reader  **Trigger:** the reader wants to keep an article for later  **Outcome:** the article is in a reading list, optionally downloaded, and synced if the reader is logged in with a permanent account

## The flow

```mermaid
sequenceDiagram
  actor Reader
  participant App as Wikipedia app
  participant Lists as Reading lists API
  Reader->>App: Save article
  App->>App: Add to a local list
  App->>App: Download for offline if needed
  App->>Lists: Sync if logged in
  Lists-->>App: Remote list state
```

## Step by step

| # | What the user does or sees | What the system does | Code |
|---|----------------------------|----------------------|------|
| 1 | Taps save on an article | Article is added to a reading list | `wikipedia-ios/Wikipedia/Code/ReadingListsController.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/readinglist/ReadingListsFragment.kt` |
| 2 | Opens the Saved tab | Sees lists and saved articles | `wikipedia-ios/Wikipedia/Code/SavedCoordinator.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/navtab/NavTab.kt:17` |
| 3 | Creates or fills a list | Limits: 100 lists, 5000 articles per list | `wikipedia-ios/Wikipedia/Code/ReadingListsController.swift:860`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/Constants.kt:44` |
| 4 | Logs in and turns sync on | Lists sync to the account | `wikipedia-ios/WMF Framework/ReadingListsAPIController.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/readinglist/sync/ReadingListSyncAdapter.kt` |
| 5 | Reads later without network | Saved pages can be downloaded | `wikipedia-ios/Wikipedia/Code/SavedArticlesFetcher.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/savedpages/SavedPageSyncService.kt` |

**On each app:** Both apps use the same default limits. Android skips sync when logged out, on a temporary account, sync is off, or `disableReadingListSync` is true. iOS asks on logout whether to keep synced articles on the device.

## Business rules

- Default max is 100 lists and 5000 articles per list `wikipedia-ios/Wikipedia/Code/ReadingListsController.swift:874`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/Constants.kt:45`.
- The default list cannot be deleted `wikipedia-ios/WMF Framework/ReadingListsAPIController.swift:20`. Android has a default saved list as well `apps-android-wikipedia/app/src/main/java/org/wikipedia/readinglist/ReadingListsFragment.kt`.
- Android sync is skipped for logged-out users, temporary accounts, sync off, or remote disable `apps-android-wikipedia/app/src/main/java/org/wikipedia/readinglist/sync/ReadingListSyncAdapter.kt:46`.
- iOS downloads saved articles at most 12 per minute `wikipedia-ios/Wikipedia/Code/SavedArticlesFetcher.swift:62`.
- Lists can be shared `wikipedia-ios/Wikipedia/Code/ShareReadingListCoordinator.swift`. Android can import a list `apps-android-wikipedia/app/src/main/res/values/strings.xml:686`.

## What can go wrong

| Situation | What the user experiences | What the system does | Code |
|-----------|---------------------------|----------------------|------|
| List is full on Android | "Can't add to this list. You've reached the limit of %2$d articles per list for \"%1$s\"." | Add is refused | `apps-android-wikipedia/app/src/main/res/values/strings.xml:683` |
| Too many lists on Android | "Can't create another list. You've reached the limit of 100 reading lists per account." | Create is refused | `apps-android-wikipedia/app/src/main/res/values/strings.xml:684` |
| iOS list over the local limit | "{{PLURAL:%1$d|Article|Articles}} cannot be added to this list. You have reached the limit of %2$d articles per reading list for %3$@" | Add is refused | `wikipedia-ios/WMFLocalizations/Sources/WMFNativeLocalizations/CommonStrings.swift:299` |
| Sync hits list limit on iOS | "This list is not synced because you have reached the limit for the number of synced lists." | That list is not synced | `wikipedia-ios/WMF Framework/ReadingListsAPIController.swift:29` |
| Image download fails on iOS | "Failed to download images for this saved page." | Saved-page image fetch failed | `wikipedia-ios/Wikipedia/Code/SavedArticlesFetcher.swift:5` |
| Temporary account on Android | Sync is skipped | Worker returns success without syncing | `apps-android-wikipedia/app/src/main/java/org/wikipedia/readinglist/sync/ReadingListSyncAdapter.kt:46` |

## Events and notifications

- Saved-article download failures post `SaveToDiskDidFail` on iOS `wikipedia-ios/Wikipedia/Code/SavedArticlesFetcher.swift:9`.
- Android saved-page download can hold a wake lock while syncing offline articles `apps-android-wikipedia/app/src/main/AndroidManifest.xml:48`.

## Open questions

- Does iOS skip reading-list sync for temporary accounts the same way Android does?
- What exact Android message appears when a saved-page download fails?
