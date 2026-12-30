---
id: PROD-domain-glossary
type: product-page
title: Wikipedia glossary
status: draft
updated: 2026-12-30
source_commit: d66122b86613ad694b1f0677ce4885c323b5efef
---

# Glossary

Business terms as this product uses them. When the code's name differs from what people
say in meetings, both are listed.

| Term | Meaning in this product | Also called | Code name | Defined in |
|------|-------------------------|-------------|-----------|------------|
| Article | A Wikipedia page a reader opens | Page | `Page`, `ArticleViewController` | `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/Page.kt` |
| Wiki | One language edition, e.g. English Wikipedia | Site, language | `WikiSite` | `apps-android-wikipedia/app/src/main/java/org/wikipedia/dataclient/WikiSite.kt` |
| Reading list | A saved collection of articles | Saved pages | `ReadingList` | `apps-android-wikipedia/app/src/main/java/org/wikipedia/readinglist/database/ReadingList.kt` |
| Watchlist | Pages a logged-in user follows for edits | Starred pages | `Watchlist` | `apps-android-wikipedia/app/src/main/java/org/wikipedia/watchlist/WatchlistExpiry.kt` |
| Talk page | Discussion page for an article or user | Discussion | `TalkPage` | `wikipedia-ios/Wikipedia/Code/TalkPageViewController.swift` |
| Edit | A published change to a page | Contribution | `Edit` | `apps-android-wikipedia/app/src/main/java/org/wikipedia/dataclient/Service.kt:468` |
| Suggested edits | Small contribution tasks offered in the app | Growth tasks (iOS folder) | `suggestededits` | `apps-android-wikipedia/app/src/main/java/org/wikipedia/suggestededits/SuggestedEditsTasksActivity.kt` |
| Temporary account | A limited account some wikis create for logged-out editors | Temp account | `WMFTempAccountDataController` | `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Temp Accounts/WMFTempAccountDataController.swift` |
| Explore / Home | The feed of recommended and featured content | Feed | `HomeFragment`, `WMFFeedDataController` | `apps-android-wikipedia/app/src/main/java/org/wikipedia/feed/HomeFragment.kt` |
| Places | Map of articles near a location | Nearby | `PlacesFragment` | `apps-android-wikipedia/app/src/main/java/org/wikipedia/places/PlacesFragment.kt` |
| Year in Review | Yearly recap of reading and contributions | YIR | `WMFYearInReviewDataController` | `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Year In Review/WMFYearInReviewDataController.swift` |
| Flavor | Android store/build variant | Channel | `prod`, `beta`, `fdroid` | `apps-android-wikipedia/AGENTS.md` |
| Scheme | iOS named build | Alpha, Experimental | Wikipedia scheme | `wikipedia-ios/README.md` |
| Echo | Wikimedia notification system | Notifications | `RemoteNotification` | `wikipedia-ios/WMF Framework/Remote Notifications/Model/RemoteNotificationType.swift` |

## Easily confused

- **Saved vs Watchlist:** Saved is a personal reading list on the device (syncs when logged in). Watchlist is a logged-in list of pages to follow for edits `apps-android-wikipedia/app/src/main/java/org/wikipedia/navtab/NavTab.kt`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/watchlist/WatchlistActivity.kt`.
- **History vs Activity:** History is recently opened articles. Activity is a tab of reading and contribution stats `apps-android-wikipedia/app/src/main/java/org/wikipedia/history/HistoryFragment.kt`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/activitytab/ActivityTabFragment.kt`.
- **Places on iOS vs Android:** iOS Places is a root tab. Android Places is a feature, not a root tab `wikipedia-ios/Wikipedia/Code/TabBarCoordinator.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/navtab/NavTab.kt`.
