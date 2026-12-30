---
id: PROD-integrations
type: product-page
title: Wikipedia integrations
status: draft
updated: 2026-12-30
source_commit: d66122b86613ad694b1f0677ce4885c323b5efef
---

# Integrations and switches

## Third-party services

| Service | Used for | Required? | How it plugs in | Code |
|---------|----------|-----------|-----------------|------|
| MediaWiki API | Search, login, edit, watch, talk | Required | HTTPS API client | `apps-android-wikipedia/app/src/main/java/org/wikipedia/dataclient/Service.kt` |
| Page Content Service / REST | Article summary and mobile HTML | Required | REST client | `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/PageFragmentLoadState.kt`, `wikipedia-ios/WMF Framework/Configuration.swift` |
| Wikidata | Descriptions and entity data | Required for some description edits | API | `apps-android-wikipedia/app/src/main/java/org/wikipedia/descriptions/DescriptionEditUtil.kt` |
| Wikimedia Commons | Media | Optional for reading | API host | `apps-android-wikipedia/app/src/main/java/org/wikipedia/Constants.kt:53` |
| Apple Pay / Adyen merchant | iOS donations | Required for native iOS donate | Merchant id in Info.plist | `wikipedia-ios/Wikipedia/Wikipedia-Info.plist:78` |
| Google Pay | Android donations on non-F-Droid builds | Optional by store flavor | `src/extra` | `apps-android-wikipedia/app/src/extra/java/org/wikipedia/donate/GooglePayComponent.kt` |
| Firebase Cloud Messaging | Android push on non-F-Droid builds | Optional by store flavor | `src/extra` | `apps-android-wikipedia/app/src/extra/java/org/wikipedia/push/WikipediaFirebaseMessagingService.kt` |
| Apple Push Notification service | iOS push | Required for remote notifications | `aps-environment` entitlement | `wikipedia-ios/Wikipedia/Wikipedia.entitlements` |
| MapLibre | Android Places map | Required for Places | Library | `apps-android-wikipedia/AGENTS.md` |
| hCaptcha | Login / account / edit spam checks | When the server asks | Captcha helpers | `apps-android-wikipedia/app/src/main/java/org/wikipedia/login/LoginActivity.kt` |
| Lift Wing | Machine-learned models (likely descriptions or recommendations) | Optional | Model service | `apps-android-wikipedia/app/src/main/java/org/wikipedia/dataclient/liftwing/LiftWingModelService.kt` |

`google-services.json` is excluded from this map (`pm/config.yaml` exclude_paths).

## Public interfaces

The apps consume Wikimedia APIs. They also accept incoming links: iOS `wikipedia://` and universal links for `*.wikipedia.org`; Android App Links for `https://*.wikipedia.org/wiki/` `wikipedia-ios/docs/url_schemes.md`, `apps-android-wikipedia/app/src/main/AndroidManifest.xml:114`.

There is no public SDK in these repos for other teams to embed.

## Feature flags and configuration

| Flag / setting | Default | What it changes | Code |
|----------------|---------|-----------------|------|
| iOS `semanticSearch` | experiment bucket | Semantic search | `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Experiments/WMFExperimentsDataController.swift` |
| iOS `discover` | experiment bucket | Discover experience | `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Experiments/WMFExperimentsDataController.swift` |
| iOS `donationReminderV4` | experiment bucket | Donation reminder | `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Experiments/WMFExperimentsDataController.swift` |
| iOS `yirLoginPrompt` / `yirEndCards` | experiment bucket | Year in Review prompts | `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Experiments/WMFExperimentsDataController.swift` |
| iOS remote app config | checked about every 3 hours | Year in Review availability and other remote settings | `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:25` |
| Android A/B tests | assigned on device | Donation reminder, search, notifications, and others | `apps-android-wikipedia/app/src/main/java/org/wikipedia/analytics/ABTest.kt` |
| Android download reading list articles | on | Saves articles for offline | `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/Prefs.kt:226` |
| Android download only over WiFi | off | Restricts downloads | `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/Prefs.kt:223` |
| iOS Alpha / Android alpha, beta, dev, fdroid | build flavor | Staging servers, extra logging, or F-Droid stubs | `wikipedia-ios/README.md`, `apps-android-wikipedia/AGENTS.md` |

## Events other systems can react to

- Android Event Platform analytics (page views, edits, donations, search) `apps-android-wikipedia/app/src/main/java/org/wikipedia/analytics/eventplatform/EventPlatformClient.kt`
- iOS Event Platform folder `wikipedia-ios/WMF Framework/Event Platform`
- Push "check Echo" wakes Android notification poll `apps-android-wikipedia/app/src/extra/java/org/wikipedia/push/WikipediaFirebaseMessagingService.kt:28`
