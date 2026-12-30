---
id: PROD-platforms
type: product-page
title: Wikipedia platforms
status: draft
updated: 2026-12-30
source_commit: d66122b86613ad694b1f0677ce4885c323b5efef
---

# Platforms (for PMs)

How the product ships on phones and tablets: surfaces, releases, permissions, and
platform-specific behavior. Write this once for the whole app, not per capability.

## Surfaces

Two native apps: Wikipedia for iOS (`wikipedia-ios/`) and Wikipedia for Android (`apps-android-wikipedia/`). iOS also ships widgets, a notification service extension, stickers, and a Continue Reading widget `wikipedia-ios/README.md`. Android ships home-screen widgets `apps-android-wikipedia/app/src/main/java/org/wikipedia/widgets/WidgetTypes.kt`. Android store flavors: dev, alpha, beta, prod, fdroid, and custom `apps-android-wikipedia/AGENTS.md`. iOS schemes include Wikipedia (production), Alpha, and Experimental `wikipedia-ios/README.md`.

## Platform differences

iOS root tabs are Home, Places, Saved, Activity, Search `wikipedia-ios/Wikipedia/Code/TabBarCoordinator.swift`. Android root tabs are Home, Saved, Search, Activity, More; Places is not a root tab `apps-android-wikipedia/app/src/main/java/org/wikipedia/navtab/NavTab.kt`. Donations: iOS Apple Pay `wikipedia-ios/WMFComponents/Sources/WMFComponents/Components/Donate Form/WMFDonateView.swift`; Android Google Pay in non-F-Droid builds `apps-android-wikipedia/app/src/extra/java/org/wikipedia/donate/GooglePayActivity.kt`. Push: iOS APNs; Android Firebase in `src/extra`, stubbed for F-Droid `apps-android-wikipedia/AGENTS.md`.

## Releases and updates

iOS Fastlane lanes include internal beta, alpha, external beta, beta, submit for review, and App Store submit `wikipedia-ios/fastlane/Fastfile`. Android Fastlane `deploy` uploads to Google Play `apps-android-wikipedia/fastlane/Fastfile`. Android also documents F-Droid and other stores `apps-android-wikipedia/AGENTS.md`. No over-the-air JS update system was found; these are native store apps.

## Versions in the wild

Android `versionCode` 50626; version name is built from that code plus flavor label and date `apps-android-wikipedia/app/build.gradle:47`. iOS `CFBundleShortVersionString` in the checked-in plist is `0.0.0` (likely overwritten at build) `wikipedia-ios/Wikipedia/Wikipedia-Info.plist:48`. A force-update rule was not found in the files read. iOS remote config is refreshed about every 3 hours `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:25`.

## Permissions

iOS: location (Places recommendations), photo library add/read (save Wikipedia photos) `wikipedia-ios/Wikipedia/Wikipedia-Info.plist:80`. Experimental iOS plist also lists camera and microphone `wikipedia-ios/Wikipedia/Experimental-Info.plist`. Android: internet, network state, notifications, boot completed, wake lock, coarse and fine location; location hardware is not required `apps-android-wikipedia/app/src/main/AndroidManifest.xml:14`. Places asks for location at runtime `apps-android-wikipedia/app/src/main/java/org/wikipedia/places/PlacesFragment.kt`.

## Push notifications

iOS uses APNs (`aps-environment`) and a notification service extension `wikipedia-ios/Wikipedia/Wikipedia.entitlements`, `wikipedia-ios/NotificationServiceExtension/Info.plist`. Android polls Echo notifications `apps-android-wikipedia/app/src/main/java/org/wikipedia/notifications/PollNotificationWorker.kt` and, on non-F-Droid builds, receives Firebase messages that trigger a poll `apps-android-wikipedia/app/src/extra/java/org/wikipedia/push/WikipediaFirebaseMessagingService.kt`.

## Links into the app

iOS schemes `wikipedia` and `wikipedia-official`; associated domains `applinks:*.wikipedia.org` `wikipedia-ios/Wikipedia/Wikipedia-Info.plist:59`, `wikipedia-ios/Wikipedia/Wikipedia.entitlements`. Documented paths include article, explore, history, places, saved `wikipedia-ios/docs/url_schemes.md`. Android opens `https://*.wikipedia.org/wiki/` and `wikipedia://` in `PageActivity` `apps-android-wikipedia/app/src/main/AndroidManifest.xml:114`.

## App lifecycle and offline

iOS background modes: fetch and processing `wikipedia-ios/Wikipedia/Wikipedia-Info.plist:126`. If the iOS app was backgrounded more than 24 hours, launch returns to Home `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:24`. Android can keep saved reading-list articles offline `apps-android-wikipedia/app/src/main/java/org/wikipedia/savedpages/SavedPageSyncService.kt`. Offline article copy shows the saved date `apps-android-wikipedia/app/src/main/res/values/strings.xml:431`.

## Data on the device

Android: Room database, SharedPreferences via `Prefs.kt`, DataStore for some settings `apps-android-wikipedia/AGENTS.md`. iOS: Core Data, UserDefaults, shared cache, Keychain for credentials `wikipedia-ios/AGENTS.md`. Login credentials stay on device. iOS widgets share `group.org.wikimedia.wikipedia` `wikipedia-ios/Widgets/WidgetsExtension.entitlements`.

## Native code and extensions

Both apps are native (Swift/Objective-C and Kotlin). iOS extensions: Widgets, ContinueReadingWidget, NotificationServiceExtension, Wikipedia Stickers `wikipedia-ios/README.md`. Android library modules include `analytics/testkitchen`, which AGENTS.md says is not yet integrated into the app `apps-android-wikipedia/AGENTS.md`.

## Device and OS support

iOS deployment target 17.6 `wikipedia-ios/Wikipedia.xcodeproj/project.pbxproj:12039`. iPad has extra portrait-upside-down orientation `wikipedia-ios/Wikipedia/Wikipedia-Info.plist:150`. Android minSdk 24, targetSdk 37 `apps-android-wikipedia/app/build.gradle:45`.

## Store and regional rules

Android F-Droid flavor excludes closed-source packages; that code lives in `src/extra` `apps-android-wikipedia/AGENTS.md`. Donation currency uses GeoIP country `apps-android-wikipedia/app/src/main/java/org/wikipedia/donate/DonateUtil.kt`. iOS Alpha points at staging by default `wikipedia-ios/README.md`. Store listing copy is not in these repos.
