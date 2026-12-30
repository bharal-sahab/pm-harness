---
id: PROD-how-it-is-built
type: product-page
title: How Wikipedia is built
status: draft
updated: 2026-12-30
source_commits:
  ios: d66122b86613ad694b1f0677ce4885c323b5efef
  android: 605cf785dcf36a1f429582e40fc72d99e2f35376
---

# How it is built (for PMs)

What you need to know about the architecture to write good specs and have good
conversations with engineering. No code required.

## The big picture

```mermaid
flowchart LR
  Readers --> iOSApp
  Readers --> AndroidApp
  iOSApp --> WikipediaAPIs
  AndroidApp --> WikipediaAPIs
  iOSApp --> iOSStore
  AndroidApp --> AndroidStore
  WikipediaAPIs --> WikiServers
```

Readers use two native apps. Each app talks to Wikipedia and Wikimedia APIs for articles, search, login, edits, and sync. Each app also keeps a local store so saved pages, history, and settings survive between sessions. Remote feature config can turn experiments on or off without a store release. Payments and push use platform services that differ by store flavor.

## The building blocks

| Block | What it is (plain words) | Why a PM should care | Where |
|-------|--------------------------|----------------------|-------|
| iOS app target | The screens and navigation the reader sees | Most user-facing iOS changes land here or in WMFComponents | `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift` |
| WMFData | iOS data layer: networking, persistence, caching | New iOS features are expected to put data work here | `wikipedia-ios/AGENTS.md:5` |
| WMFComponents | iOS modern UI kit and feature screens | Shared look and many newer screens | `wikipedia-ios/AGENTS.md:226` |
| WMF Framework | Legacy iOS networking, persistence, and shared views | Older features and auth still live here | `wikipedia-ios/AGENTS.md:336` |
| Android `app` module | Almost all Android product code, grouped by feature folder | Specs can name the feature folder (`feed`, `page`, `edit`, ...) | `apps-android-wikipedia/AGENTS.md:20` |
| Android flavors | `dev`, `prod`, `alpha`, `beta`, `fdroid`, `custom` | F-Droid drops Google Pay and FCM | `apps-android-wikipedia/app/build.gradle:123` |
| Remote config | Server-delivered switches | Experiments can ship dark and turn on later | `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:1758`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/RemoteConfig.kt` |
| Event Platform | Analytics events | Funnels and experiments report here | `wikipedia-ios/WMF Framework/Event Platform/EventPlatformClient.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/analytics/eventplatform/EventPlatformClient.kt` |

## Repository tour

| Folder | What lives there |
|--------|------------------|
| `wikipedia-ios/Wikipedia/` | iOS app screens, coordinators, production plist |
| `wikipedia-ios/WMFData/` | iOS data controllers and Core Data |
| `wikipedia-ios/WMFComponents/` | iOS SwiftUI components and feature views |
| `wikipedia-ios/WMF Framework/` | Legacy iOS shared code |
| `wikipedia-ios/Widgets/` | iOS home-screen widgets |
| `wikipedia-ios/docs/` | iOS contributor docs (CI, languages, URL schemes, web views) |
| `apps-android-wikipedia/app/` | Android app code, resources, manifest |
| `apps-android-wikipedia/app/src/extra/` | Google Play extras (FCM, Google Pay) |
| `apps-android-wikipedia/app/src/fdroid/` | F-Droid stubs for those extras |
| `apps-android-wikipedia/fastlane/metadata/` | Android store listing copy |
| `apps-android-wikipedia/analytics/testkitchen/` | Test Kitchen module; AGENTS.md said it was not yet integrated, but app code already calls `TestKitchenAdapter` |

## What makes changes easy or hard here

- New iOS UI is steered toward WMFComponents and WMFData; leftover screens still sit in the legacy app target `wikipedia-ios/AGENTS.md:226`.
- Android features are folder-based, so a spec can point at one folder, but shared login, remote config, and the database still cut across folders `apps-android-wikipedia/AGENTS.md:20`.
- F-Droid cannot use Google Pay or FCM, so donation and push specs need a fallback `apps-android-wikipedia/AGENTS.md:16`.
- Visual editor, semantic search, Discover, and Year in Review are remote-config gated, so a code change is not the same as a user-visible launch `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Developer Settings/WMFDeveloperSettingsDataController.swift:512`.
- Reading-list limits are shared in spirit (100 / 5000) but implemented separately, so a limit change is two-app work `wikipedia-ios/Wikipedia/Code/ReadingListsController.swift:860`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/Constants.kt:44`.

## Technical terms you will hear

- **Coordinator:** iOS class that starts a feature flow and owns navigation `wikipedia-ios/AGENTS.md:345`.
- **Data controller:** iOS class that hides whether data came from the network or the phone `wikipedia-ios/AGENTS.md:30`.
- **Flavor:** Android build variant for a store or tester group `apps-android-wikipedia/AGENTS.md:10`.
- **Remote config:** Server file of feature switches the app fetches on a timer `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/RemoteConfigRefreshTask.kt`.
- **Temporary account:** Logged-out editing identity whose name starts with `~` `wikipedia-ios/Wikipedia/Code/WMFAuthenticationManager.swift:289`.
- **Page Content Service:** Server that returns mobile article HTML `wikipedia-ios/docs/web_dev.md`.
- **Event Platform:** Wikimedia analytics intake `apps-android-wikipedia/AGENTS.md:28`.
- **Test Kitchen:** Experiment/instrumentation client both apps already call `wikipedia-ios/WMF Framework/TestKitchenAdapter.swift`.

Business terms are in [domain-glossary.md](domain-glossary.md).
