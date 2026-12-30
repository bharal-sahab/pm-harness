---
id: PROD-integrations
type: product-page
title: Wikipedia integrations
status: draft
updated: 2026-12-30
source_commits:
  ios: d66122b86613ad694b1f0677ce4885c323b5efef
  android: 605cf785dcf36a1f429582e40fc72d99e2f35376
---

# Integrations and switches

## Third-party services

| Service | Used for | Required? | How it plugs in | Code |
|---------|----------|-----------|-----------------|------|
| MediaWiki / Wikipedia APIs | Articles, search, login, edits, watchlist, reading lists | Required | App HTTP clients | `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Shared/WMFArticleSearchDataController.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/dataclient/Service.kt` |
| Page Content Service | Mobile article HTML | Required for article view | REST mobile-html | `wikipedia-ios/docs/web_dev.md`, `apps-android-wikipedia/app/build.gradle:56` |
| Apple Push Notification service | iOS push | Optional | `aps-environment` plus notification service extension | `wikipedia-ios/Wikipedia/Wikipedia.entitlements:5`, `wikipedia-ios/NotificationServiceExtension/NotificationService.swift` |
| Firebase Cloud Messaging | Android push on non-F-Droid flavors | Optional | `src/extra`; stubbed on F-Droid | `apps-android-wikipedia/app/src/extra/java/org/wikipedia/push/WikipediaFirebaseMessagingService.kt`, `apps-android-wikipedia/app/src/fdroid/java/org/wikipedia/push/WikipediaFirebaseMessagingService.kt` |
| Apple Pay / Adyen | iOS donations | Optional | In-app payments entitlement | `wikipedia-ios/Wikipedia/Wikipedia.entitlements:18`, `wikipedia-ios/Wikipedia/Code/DonateCoordinator.swift:242` |
| Google Pay | Android donations except F-Droid | Optional | `src/extra`; stubbed on F-Droid | `apps-android-wikipedia/app/src/extra/java/org/wikipedia/donate/GooglePayComponent.kt`, `apps-android-wikipedia/app/src/fdroid/java/org/wikipedia/donate/GooglePayComponent.kt` |
| hCaptcha | Login, create account, edits | When the server asks | Challenge UI | `wikipedia-ios/Wikipedia/Code/EditSaveViewController.swift:606`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/RemoteConfig.kt:58` |
| MapKit | iOS Places map | Required for Places | Apple maps | `wikipedia-ios/Wikipedia/Code/PlacesViewController.swift:6` |
| MapLibre | Android Places map | Required for Places | MapLibre Android | `apps-android-wikipedia/app/src/main/java/org/wikipedia/places/PlacesFragment.kt:39` |
| Event Platform / EventGate | Product analytics | Optional for the reader | Batched HTTP events | `wikipedia-ios/WMF Framework/Event Platform/EventPlatformClient.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/analytics/eventplatform/EventPlatformClient.kt` |
| Test Kitchen | Experiments and instruments | Used by current app code | Adapter in both apps | `wikipedia-ios/WMF Framework/TestKitchenAdapter.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/analytics/eventplatform/EventPlatformClient.kt:17` |

## Public interfaces

The apps consume Wikipedia and Wikimedia APIs. They do not publish a public SDK for other teams. Deep links into the apps are documented in [platforms.md](platforms.md): iOS `wikipedia://` and `https://*.wikipedia.org` associated domains; Android App Links for `*.wikipedia.org/wiki/` and the `wikipedia://` scheme `wikipedia-ios/Wikipedia/Wikipedia-Info.plist:61`, `wikipedia-ios/Wikipedia/Wikipedia.entitlements:8`, `apps-android-wikipedia/app/src/main/AndroidManifest.xml:114`.

## Feature flags and configuration

| Flag / setting | Default | What it changes | Code |
|----------------|---------|-----------------|------|
| `iosv1.visualEditorEnabled` / `androidv1.visualEditorEnabled` | off if missing | Visual editor vs source editor | `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Developer Settings/WMFDeveloperSettingsDataController.swift:512`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/PageActivity.kt:499` |
| `iosv1.semanticSearchEnabledv2` | off if missing | Semantic search | `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Developer Settings/WMFDeveloperSettingsDataController.swift:519` |
| `androidv1.semanticSearchv3` | enabled false; listLength 10; debounce 500 ms; timeout 5000 ms | Interleaved semantic search | `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/RemoteConfig.kt:84` |
| `iosv1.semanticSearchInterleaved` | enabled false; listLength 10; debounce 500; timeout 5000; enrollment 0 | Interleaved semantic search | `wikipedia-ios/WMFData/Sources/WMFData/Models/Developer Settings/WMFFeatureConfigResponse.swift:187` |
| `iosv1.discoverExperimentEnabled` | off if missing | Discover experiment | `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Discover/WMFDiscoverDataController.swift:42` |
| `discoverExperimentControlPercentage` | 100 | Share of readers in Discover control | `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Discover/WMFDiscoverDataController.swift:26` |
| `androidv1.disableReadingListSync` | false | Turns off reading-list sync | `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/RemoteConfig.kt:37` |
| `yirv3` | empty list if missing | Year in Review window and country hides | `wikipedia-ios/WMFData/Sources/WMFData/Models/Developer Settings/WMFFeatureConfigResponse.swift:139`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/RemoteConfig.kt:47` |
| `yirMinAppVersion` | hide YiR if missing on store builds | Minimum app version for Year in Review | `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Year In Review/WMFYearInReviewDataController.swift:67`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/yearinreview/data/YearInReviewAvailability.kt:27` |
| `readAloudLeadSectionEnabled` | remote Android flag | Read-aloud lead section | `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/RemoteConfig.kt:61` |
| Donation reminder | Android: NL, max 2, until 2026-11-09 | Reminder prompts | `apps-android-wikipedia/app/src/main/java/org/wikipedia/donate/donationreminder/DonationReminderHelper.kt:18` |
| Remote config refresh | iOS every 3 hours or version change; Android every 6 hours or versionCode change | Feature switches update | `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:25`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/RemoteConfigRefreshTask.kt:16` |

## Events other systems can react to

- Event Platform streams for app analytics, including authentication funnels such as `logout_account` `wikipedia-ios/Wikipedia/Code/ProfileCoordinator.swift:330`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/LogoutPreference.kt:50`.
- iOS saved-article download failure notification `SaveToDiskDidFail` `wikipedia-ios/Wikipedia/Code/SavedArticlesFetcher.swift:9`.
- Android `LoggedOutEvent` after logout `apps-android-wikipedia/app/src/main/java/org/wikipedia/WikipediaApp.kt:275`.
