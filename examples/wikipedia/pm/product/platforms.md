---
id: PROD-platforms
type: product-page
title: Wikipedia platforms
status: draft
updated: 2026-12-30
source_commits:
  ios: d66122b86613ad694b1f0677ce4885c323b5efef
  android: 605cf785dcf36a1f429582e40fc72d99e2f35376
---

# Platforms (for PMs)

How the product ships on phones and tablets: surfaces, releases, permissions, and
platform-specific behavior. Write this once for the whole app, not per capability.

## Surfaces

The product is two native apps: Wikipedia for iOS and Wikipedia for Android. There is no web shell in these checkouts.

**iOS:** The iOS app lives in `wikipedia-ios/`. Production target uses `wikipedia-ios/Wikipedia/Wikipedia-Info.plist` and bundle id `org.wikimedia.wikipedia` `wikipedia-ios/Wikipedia.xcodeproj/project.pbxproj:12182`.
**Android:** The Android app lives in `apps-android-wikipedia/app/`. Production application id is `org.wikipedia` `apps-android-wikipedia/app/build.gradle:44`.

## Platform differences

| Feature | iOS | Android |
|---------|-----|---------|
| Bottom tabs | Home, Places, Saved, Activity, Search `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:15` | Home, Saved, Search (opens history), Activity, More `apps-android-wikipedia/app/src/main/java/org/wikipedia/navtab/NavTab.kt:12` |
| Places | Root tab; MapKit `wikipedia-ios/Wikipedia/Code/PlacesCoordinator.swift` | Not a bottom tab; `PlacesActivity` with MapLibre `apps-android-wikipedia/app/src/main/java/org/wikipedia/places/PlacesActivity.kt` |
| Search entry | Search tab `wikipedia-ios/Wikipedia/Code/SearchTabCoordinator.swift` | Search tab shows history; search is `SearchActivity` `apps-android-wikipedia/app/src/main/java/org/wikipedia/navtab/NavTab.kt:23` |
| Article tabs | Last tab cannot be deleted unless dynamic-tabs v2 `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Article Tabs/WMFArticleTabsDataController.swift:578` | Hard cap of 100 tabs `apps-android-wikipedia/app/src/main/java/org/wikipedia/Constants.kt:46` |
| Donations | Apple Pay prompt `wikipedia-ios/Wikipedia/Code/DonateCoordinator.swift:242` | Google Pay in Play flavors; stubbed on F-Droid `apps-android-wikipedia/app/src/fdroid/java/org/wikipedia/donate/GooglePayComponent.kt:9` |
| Push | APNs and notification service extension `wikipedia-ios/NotificationServiceExtension/NotificationService.swift` | FCM except F-Droid, which stubs push `apps-android-wikipedia/app/src/fdroid/java/org/wikipedia/push/WikipediaFirebaseMessagingService.kt:7` |
| Widgets | Picture of the Day, Random, On this day, Top read, Featured article; Search widgets DEBUG only `wikipedia-ios/Widgets/Extension/Widgets.swift:8` | Search, Featured article, Reading challenge, Random article `apps-android-wikipedia/app/src/main/java/org/wikipedia/widgets/WidgetTypes.kt:3` |
| Games | Which Came First `wikipedia-ios/Wikipedia/Code/WhichCameFirstCoordinator.swift` | On this day game for listed languages `apps-android-wikipedia/app/src/main/java/org/wikipedia/games/WikiGames.kt:10` |
| Read aloud | not in this app (no ReadAloud match in iOS Swift) `wikipedia-ios/Wikipedia/Code/ArticleViewController.swift` | Lead-section A/B test `apps-android-wikipedia/app/src/main/java/org/wikipedia/feed/readaloud/ReadAloudLeadSectionABTest.kt` |
| Year in Review | Needs `yirMinAppVersion` on App Store builds `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Year In Review/WMFYearInReviewDataController.swift:67` | Also requires OpenGL ES 3.0 `apps-android-wikipedia/app/src/main/java/org/wikipedia/yearinreview/data/YearInReviewAvailability.kt:20` |
| Discover | Saved-tab experiment `ios-discover-test` `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Discover/WMFDiscoverDataController.swift:22` | For You Discover modules on Home `apps-android-wikipedia/app/src/main/java/org/wikipedia/feed/ForYouContentTab.kt` |
| Comic | Profile row only if developer setting `enableComic` is on `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Comic/WMFComicDataController.swift:26` | not in this app `apps-android-wikipedia/app/src/main/java/org/wikipedia/navtab/NavTab.kt` |
| Themes | Light, Sepia, Dark, Black `wikipedia-ios/WMF Framework/Theme.swift:832` | Light, Dark, Black, Sepia `apps-android-wikipedia/app/src/main/java/org/wikipedia/theme/Theme.kt:11` |

## Releases and updates

Native apps ship through stores. There is no over-the-air update of the app binary.

**iOS:** GitHub Actions V2 deploys and Fastlane/Xcode Cloud ship Alpha, Beta, and App Store builds. `V2 Deploy Beta` builds from a release-candidate branch named with the ship date. `V2 Submit App Store` submits a TestFlight build. Schemes include Wikipedia. Version in the checked-in plist is a placeholder `0.0.0` and is stamped by CI `wikipedia-ios/docs/ci.md:118`, `wikipedia-ios/fastlane/Fastfile`, `wikipedia-ios/Wikipedia/Wikipedia-Info.plist:48`.
**Android:** Fastlane lane `deploy` builds `assembleRelease` and uploads to Play. Flavors: `dev`, `prod`, `alpha`, `beta`, `fdroid`, `custom`. Alpha builds can check for updates with `AlphaUpdateChecker`. F-Droid is a separate flavor without closed-source extras `apps-android-wikipedia/fastlane/Fastfile:25`, `apps-android-wikipedia/app/build.gradle:123`, `apps-android-wikipedia/AGENTS.md:10`.

## Versions in the wild

**iOS:** Checked-in marketing version is `0.0.0` and build is `0`; CI stamps real values. Year in Review on App Store builds requires `yirMinAppVersion`. No general force-update dialog was found `wikipedia-ios/Wikipedia/Wikipedia-Info.plist:48`, `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Year In Review/WMFYearInReviewDataController.swift:67`.
**Android:** `versionCode` 50626; `versionName` is `{versionCode}-{label}-{yyyy-MM-dd}`. Year in Review requires `yirMinAppVersion` against `VERSION_CODE`. No general force-update dialog was found `apps-android-wikipedia/app/build.gradle:19`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/yearinreview/data/YearInReviewAvailability.kt:27`.

## Permissions

**iOS:** Production plist asks for location ("Get article recommendations based on your location") and photo library add/read ("Save photos from Wikipedia to your photo library"). No camera or microphone usage string is in the production plist. Places asks for location the first time it appears `wikipedia-ios/Wikipedia/Wikipedia-Info.plist:80`, `wikipedia-ios/Wikipedia/Code/PlacesViewController.swift:240`.
**Android:** Manifest requests internet, network state, notifications, wake lock, and optional coarse/fine location. Places requests location at runtime; deny shows "Location permission is required to see your location on the map. Please try again." After login, Android may request `POST_NOTIFICATIONS` `apps-android-wikipedia/app/src/main/AndroidManifest.xml:14`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/places/PlacesFragment.kt:134`, `apps-android-wikipedia/app/src/main/res/values/strings.xml:1911`.

## Push notifications

**iOS:** APNs via `aps-environment`. Notification service extension rewrites payloads; fallback body is "New activity on Wikipedia" `wikipedia-ios/Wikipedia/Wikipedia.entitlements:5`, `wikipedia-ios/NotificationServiceExtension/NotificationService.swift:19`.
**Android:** Play/dev/beta/alpha use Firebase Cloud Messaging. F-Droid stubs push (`isUsingPush` returns false) and relies on polling. Logged-in users can receive inbox notifications `apps-android-wikipedia/app/src/extra/java/org/wikipedia/push/WikipediaFirebaseMessagingService.kt`, `apps-android-wikipedia/app/src/fdroid/java/org/wikipedia/push/WikipediaFirebaseMessagingService.kt:7`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/notifications/PollNotificationWorker.kt`.

## Links into the app

**iOS:** URL schemes `wikipedia` and `wikipedia-official`. Associated domains include `applinks:*.wikipedia.org`. Docs list article, explore, history, places, and saved URLs `wikipedia-ios/Wikipedia/Wikipedia-Info.plist:61`, `wikipedia-ios/Wikipedia/Wikipedia.entitlements:8`, `wikipedia-ios/docs/url_schemes.md`.
**Android:** App Links with `autoVerify` for `http`/`https` `*.wikipedia.org` `/wiki/` paths, plus `wikipedia://*.wikipedia.org`. These open `PageActivity` `apps-android-wikipedia/app/src/main/AndroidManifest.xml:114`.

## App lifecycle and offline

**iOS:** After 24 hours away, launch shows Home. Background modes include fetch and processing. Saved articles download at most 12 per minute. Article cache can be checked with `isCached` `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:24`, `wikipedia-ios/Wikipedia/Wikipedia-Info.plist:125`, `wikipedia-ios/Wikipedia/Code/SavedArticlesFetcher.swift:62`, `wikipedia-ios/Wikipedia/Code/ArticleFetcher.swift:444`.
**Android:** Saved pages download in `SavedPageSyncService`. Offline files are `OfflineObject`. HTTP can be served from `OfflineCacheInterceptor`. Reading-list sync runs as a worker when the account allows it `apps-android-wikipedia/app/src/main/java/org/wikipedia/savedpages/SavedPageSyncService.kt`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/offline/db/OfflineObject.kt`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/dataclient/okhttp/OfflineCacheInterceptor.kt`.

## Data on the device

**iOS:** Core Data (WMFData 10, Wikipedia 8, RemoteNotifications 3, Cache 2), Keychain credentials, UserDefaults, app-group container for widgets. Logout warns that local notifications and messages will be deleted and may ask to keep synced saved articles `wikipedia-ios/WMFData/Sources/WMFData/Resources/WMFData.xcdatamodeld/.xccurrentversion`, `wikipedia-ios/Wikipedia/Code/KeychainCredentialsManager.swift`, `wikipedia-ios/Wikipedia/Code/UIViewController+Extensions.swift:248`.
**Android:** Room `wikipedia.db` version 35, preferences, offline files. Logout removes the account, clears cookies, deletes local notifications, and turns reading-list sync off `apps-android-wikipedia/app/src/main/java/org/wikipedia/database/AppDatabase.kt:47`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/WikipediaApp.kt:260`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/LogoutPreference.kt:63`.

## Native code and extensions

**iOS:** App targets Wikipedia, Experimental, Alpha. Extensions include Widgets, Notification Service, and Continue Reading widget. Local packages: WMFData, WMFComponents; legacy WMF Framework `wikipedia-ios/AGENTS.md:336`, `wikipedia-ios/Widgets/Extension/Widgets.swift`, `wikipedia-ios/Wikipedia/Wikipedia-Info.plist:121`.
**Android:** Gradle modules `:app`, `:analytics:testkitchen`, `:baselineprofile`. Widgets are in the app module. Flavor source sets `extra` vs `fdroid` swap Google services `apps-android-wikipedia/settings.gradle.kts:21`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/widgets/WidgetTypes.kt`, `apps-android-wikipedia/AGENTS.md:16`.

## Device and OS support

**iOS:** Production Wikipedia target deployment is iOS 17.6. `TARGETED_DEVICE_FAMILY` is `1,2` (iPhone and iPad). Some other configs, including a UITests macOS-related config, still show 16.6 `wikipedia-ios/Wikipedia.xcodeproj/project.pbxproj:12183`, `wikipedia-ios/Wikipedia.xcodeproj/project.pbxproj:11589`.
**Android:** `minSdk` 24, `targetSdk` 37. Tablet dimens exist under `values-sw600dp` `apps-android-wikipedia/app/build.gradle:45`, `apps-android-wikipedia/app/src/main/res/values-sw600dp/dimens.xml`.

## Store and regional rules

**iOS:** No `fastlane/metadata` folder in this checkout. Privacy manifest lists UserDefaults, disk space, and file timestamp required-reason APIs. Donations use Apple Pay merchant IDs. Year in Review and donate can hide by country via remote config `wikipedia-ios/Wikipedia/Resources/PrivacyInfo.xcprivacy`, `wikipedia-ios/Wikipedia/Wikipedia.entitlements:18`, `wikipedia-ios/WMFData/Sources/WMFData/Models/Developer Settings/WMFFeatureConfigResponse.swift:42`.
**Android:** Store listing copy lives under `fastlane/metadata/android/` (en-US title "Wikipedia"). F-Droid flavor excludes closed-source packages. Donation reminder is country-gated to `NL`. Year in Review can hide by country `apps-android-wikipedia/fastlane/metadata/android/en-US/title.txt`, `apps-android-wikipedia/AGENTS.md:16`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/donate/donationreminder/DonationReminderHelper.kt:22`.
