---
id: PROD-domain-glossary
type: product-page
title: Wikipedia glossary
status: draft
updated: 2026-12-30
source_commits:
  ios: d66122b86613ad694b1f0677ce4885c323b5efef
  android: 605cf785dcf36a1f429582e40fc72d99e2f35376
---

# Glossary

Business terms as this product uses them. When the code's name differs from what people
say in meetings, both are listed.

| Term | Meaning in this product | Also called | Code name | Defined in |
|------|-------------------------|-------------|-----------|------------|
| Article | A Wikipedia page the reader opens | Page | `ArticleViewController`, `PageActivity` | `wikipedia-ios/Wikipedia/Code/ArticleViewController.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/PageActivity.kt` |
| Reading list | A named set of saved articles | Saved list | `ReadingList` | `wikipedia-ios/WMF Framework/Wikipedia.xcdatamodeld/Wikipedia 8.xcdatamodel/contents`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/readinglist/database/ReadingList.kt` |
| Saved | Articles kept for later, often downloaded | Bookmarks | Saved tab | `wikipedia-ios/Wikipedia/Code/SavedCoordinator.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/navtab/NavTab.kt:17` |
| History | Recently opened articles | Recently read | `HistoryEntry` | `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/History /WMFHistoryDataController.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/history/HistoryEntry.kt` |
| Explore / Home feed | Daily cards and For You modules | Feed | `HomeFragment`, Home tab | `wikipedia-ios/Wikipedia/Code/HomeCoordinator.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/feed/HomeFragment.kt` |
| Places | Nearby articles on a map | Nearby | Places | `wikipedia-ios/Wikipedia/Code/PlacesViewController.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/places/PlacesFragment.kt` |
| Temporary account | Editing identity for logged-out users; name starts with `~` | Temp account | `authStateIsTemporary` | `wikipedia-ios/Wikipedia/Code/WMFAuthenticationManager.swift:280`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/auth/AccountUtil.kt:27` |
| Watchlist | Pages a logged-in editor follows | Watch | Watchlist | `wikipedia-ios/Wikipedia/Code/WatchlistController.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/watchlist/WatchlistActivity.kt` |
| Talk page | Discussion page for an article or user | Talk | `TalkTopicsActivity` | `wikipedia-ios/Wikipedia/Code/TalkPageCoordinator.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/talk/TalkTopicsActivity.kt` |
| Suggested edits | Guided contribution tasks | Growth tasks, image recs | `suggestededits` | `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Image Recommendations/WMFImageRecommendationsDataController.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/suggestededits/SuggestedEditsTasksActivity.kt` |
| Visual editor | Rich-text editor, remote-config gated | VE | `visualEditorEnabled` | `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Developer Settings/WMFDeveloperSettingsDataController.swift:512`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/PageActivity.kt:499` |
| Abuse filter | Automated check that can warn or block an edit | Edit filter | `abuseFilterWarning` | `wikipedia-ios/Wikipedia/Code/EditSaveViewController.swift:638`, `apps-android-wikipedia/app/src/main/res/values/strings.xml:347` |
| Year in Review | Yearly reading recap | YiR | `yirv3` | `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Year In Review/WMFYearInReviewDataController.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/yearinreview/data/YearInReviewAvailability.kt` |
| Which came first | Daily Wikipedia game | On this day game | `WhichCameFirst`, `WHICH_CAME_FIRST` | `wikipedia-ios/Wikipedia/Code/WhichCameFirstCoordinator.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/games/WikiGames.kt:10` |
| Discover | Interest-based recommendations | For You interests | `ios-discover-test` | `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Discover/WMFDiscoverDataController.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/feed/ForYouContentTab.kt` |
| Semantic search | Meaning-based search mixed with classic search | Interleaved search | `semanticSearchEnabledv2` | `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Semantic Search/WMFSemanticSearchDataController.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/search/interleave/InterleaveSearchAbTest.kt` |
| F-Droid flavor | Android store build without Google Pay or FCM | fdroid | `fdroid` | `apps-android-wikipedia/AGENTS.md:16` |
| Donation reminder | Prompt to donate after reading | Fundraising reminder | `DonationReminderHelper` | `wikipedia-ios/WMFComponents/Sources/WMFComponents/Components/Settings/WMFSettingsViewModel.swift:92`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/donate/donationreminder/DonationReminderHelper.kt` |

## Easily confused

- **History vs Saved:** History is what the reader opened. Saved is what they chose to keep. Android's Search tab shows History `apps-android-wikipedia/app/src/main/java/org/wikipedia/navtab/NavTab.kt:23`.
- **Temporary account vs logged out:** A temporary account can edit with a `~` name. A fully logged-out Android edit is attributed to the IP address `apps-android-wikipedia/app/src/main/res/values/strings.xml:125`.
- **Places tab vs Places screen:** iOS Places is a bottom tab. Android Places is a separate activity `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:16`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/places/PlacesActivity.kt`.
- **Search tab:** On iOS it searches. On Android it currently opens History `wikipedia-ios/Wikipedia/Code/SearchTabCoordinator.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/navtab/NavTab.kt:23`.
