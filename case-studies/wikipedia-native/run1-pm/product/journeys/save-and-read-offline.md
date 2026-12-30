---
id: JRN-save-and-read-offline
type: journey
title: Save and read offline
status: draft
updated: 2026-12-30
source_commit: d66122b86613ad694b1f0677ce4885c323b5efef
capabilities: [CAP-saved, CAP-reading, CAP-account]
---

# Journey: Save and read offline

**Actor:** reader  **Trigger:** saves an article  **Outcome:** the article is in a reading list and can be opened later, including offline if it downloaded

## The flow

```mermaid
sequenceDiagram
  actor Reader
  participant App as Wikipedia app
  participant Device as On-device storage
  participant Wiki as Wikipedia APIs
  Reader->>App: Save article
  App->>Device: Add page to a reading list
  App->>Wiki: Download article if offline saving is on
  Wiki-->>App: Page content
  App->>Device: Mark page saved
  Reader->>App: Open saved article later
  App-->>Reader: Show article, or offline copy
```

## Step by step

| # | What the user does or sees | What the system does | Code |
|---|----------------------------|----------------------|------|
| 1 | Taps save | Page is added to a reading list; default list name is used when the title is empty | `apps-android-wikipedia/app/src/main/java/org/wikipedia/readinglist/database/ReadingList.kt` |
| 2 | Waits or continues reading | If download-reading-list-articles is on (default true), the page is queued for save | `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/Prefs.kt:226`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/readinglist/database/ReadingListPage.kt` |
| 3 | Opens Saved | Sees lists and saved pages | `apps-android-wikipedia/app/src/main/java/org/wikipedia/readinglist/ReadingListsFragment.kt` |
| 4 | Logs in | Lists can sync across devices | `apps-android-wikipedia/app/src/main/res/values/strings.xml:231` |

## Business rules

- At most 100 lists and 5000 articles per list on Android `apps-android-wikipedia/app/src/main/java/org/wikipedia/Constants.kt:44`
- Download states: queued for save (0), saved (1), queued for delete (2), queued for forced save (3) `apps-android-wikipedia/app/src/main/java/org/wikipedia/readinglist/database/ReadingListPage.kt:54`

## What can go wrong

| Situation | What the user experiences | What the system does | Code |
|-----------|---------------------------|----------------------|------|
| Opens unsaved article offline | Cannot load; hint to save to a list | Load fails | `apps-android-wikipedia/app/src/main/res/values/strings.xml:429` |
| Sync without a valid login | Sync sees `notloggedin` | Tries to log in again | `apps-android-wikipedia/app/src/main/java/org/wikipedia/readinglist/sync/ReadingListSyncAdapter.kt:413` |

## Events and notifications

- Android reading-list analytics helper `apps-android-wikipedia/app/src/main/java/org/wikipedia/analytics/eventplatform/ReadingListsAnalyticsHelper.kt`
- Sync can show a notification `apps-android-wikipedia/app/src/main/java/org/wikipedia/readinglist/sync/ReadingListSyncNotification.kt`

## Open questions

- iOS reading-list sync rules and limits were not fully traced in this pass.
