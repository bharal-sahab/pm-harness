---
id: PROD-data-model
type: product-page
title: Wikipedia data model
status: draft
updated: 2026-12-30
source_commit: d66122b86613ad694b1f0677ce4885c323b5efef
---

# Data model, in plain language

The "nouns" of the product: what is stored, how the pieces relate, and the states each
one moves through. Field-level detail only where it changes product behavior.

Wikipedia itself is the system of record for articles, accounts, watchlists, and notifications. The apps keep local copies for reading, history, and saved lists.

## Map

```mermaid
erDiagram
  WIKI ||--o{ PAGE : contains
  PAGE ||--o{ READING_LIST_PAGE : saved_as
  READING_LIST ||--o{ READING_LIST_PAGE : holds
  PAGE ||--o{ HISTORY_ENTRY : visited_as
  ACCOUNT ||--o{ WATCHLIST_ITEM : watches
  ACCOUNT ||--o{ NOTIFICATION : receives
  PAGE ||--o{ TALK_TOPIC : discussed_on
  ACCOUNT ||--o{ EDIT : publishes
```

## Entities

### Wiki

A language edition of Wikipedia, such as English Wikipedia. Defined in `apps-android-wikipedia/app/src/main/java/org/wikipedia/dataclient/WikiSite.kt`.

- **Key fields:** language code, host
- **Belongs to / has many:** pages

### Page

An article or other wiki page the reader opens. Android model: `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/Page.kt`.

- **Key fields:** title, summary, sections, whether the current user can edit
- **States:** main page vs article vs other namespace; protected vs editable `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/Page.kt`
- **Belongs to / has many:** one wiki; many history entries and saved copies

### Reading list

A named collection of saved pages. `apps-android-wikipedia/app/src/main/java/org/wikipedia/readinglist/database/ReadingList.kt`.

- **Key fields:** title, description, dirty flag, remote id for sync
- **Belongs to / has many:** many reading-list pages
- **Limits:** 100 lists, 5000 articles per list `apps-android-wikipedia/app/src/main/java/org/wikipedia/Constants.kt:44`

### Reading list page

One saved article in a list. `apps-android-wikipedia/app/src/main/java/org/wikipedia/readinglist/database/ReadingListPage.kt`.

- **Key fields:** wiki, title, offline flag, download status
- **States:** `STATUS_QUEUE_FOR_SAVE` -> `STATUS_SAVED`; also `STATUS_QUEUE_FOR_DELETE` and `STATUS_QUEUE_FOR_FORCED_SAVE` `apps-android-wikipedia/app/src/main/java/org/wikipedia/readinglist/database/ReadingListPage.kt:54`

### History entry

A record that the reader opened a page. Written on Android page load `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/PageFragmentLoadState.kt`.

### Account

A Wikipedia login stored on the device. Android login result statuses: PASS, FAIL, UI `apps-android-wikipedia/app/src/main/java/org/wikipedia/login/LoginResult.kt`.

- Temporary accounts can be enabled per wiki on iOS `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Temp Accounts/WMFTempAccountDataController.swift`

### Watchlist item

A page the logged-in user is watching, optionally with an expiry `apps-android-wikipedia/app/src/main/java/org/wikipedia/watchlist/WatchlistExpiry.kt`.

### Notification

An Echo notice such as a talk message or thanks. iOS types in `wikipedia-ios/WMF Framework/Remote Notifications/Model/RemoteNotificationType.swift`. Android stores notifications locally `apps-android-wikipedia/app/src/main/java/org/wikipedia/notifications/db/Notification.kt`.

### Edit

A published change to a page. Android submit uses MediaWiki `action=edit` `apps-android-wikipedia/app/src/main/java/org/wikipedia/dataclient/Service.kt:468`.

### Talk topic

A discussion thread on a talk page. Android fetches topics through DiscussionTools `apps-android-wikipedia/app/src/main/java/org/wikipedia/dataclient/Service.kt:706`.

### Donation

A gift attempt with amount, currency, and payment method. iOS keeps local donation history `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Donor Experience/WMFDonateLocalHistory.swift`.

### Offline object

Android file stored for offline reading, with a status and which saved pages use it `apps-android-wikipedia/app/src/main/java/org/wikipedia/offline/db/OfflineObject.kt`.

## Where the data lives

Articles, accounts, watchlists, and notifications live on Wikimedia servers. The Android app stores reading lists, history, and offline files in a Room database on the device `apps-android-wikipedia/AGENTS.md`. The iOS app uses Core Data plus UserDefaults and a shared file cache; WMFData is the newer data layer `wikipedia-ios/AGENTS.md`. Widgets share an app group with the iOS app `wikipedia-ios/Wikipedia/Wikipedia-Info.plist`.
