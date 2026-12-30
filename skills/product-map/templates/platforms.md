---
id: PROD-platforms
type: product-page
title: <Product> platforms
status: draft
updated: <YYYY-MM-DD>
source_commit: <sha>
---

# Platforms (for PMs)

How the product ships on phones and tablets: surfaces, releases, permissions, and
platform-specific behavior. Write this once for the whole app, not per capability.

When the product is a two-app product (an iOS app and an Android app, often two checkouts),
fill each section for both apps. Use the **iOS:** and **Android:** lines. Cite each app's
own files. Paths start with the checkout folder (for example `ios-app/`, `android-app/`).

## Surfaces

<Which mobile (and desktop-wrapped) surfaces exist—e.g. iOS app, Android app, web in a shell—and where each lives in the repo.> `<path>`

**iOS:** <Only for a two-app product. Where the iOS app lives.> `<ios-app/...>`
**Android:** <Only for a two-app product. Where the Android app lives.> `<android-app/...>`

## Platform differences

<Behavior or UI that differs between iOS, Android, web, or desktop wrappers; cite platform-suffixed files or `.ios`/`.android` branches.> `<path>`

For a two-app product this section must hold a parity table (one row per user-facing feature). Each cell says what that app does, or `not in this app`, with a citation into that app's repo.

| Feature | iOS | Android |
|---------|-----|---------|
| <feature> | <what the iOS app does, or `not in this app`> `<ios-app/...>` | <what the Android app does, or `not in this app`> `<android-app/...>` |

## Releases and updates

<How builds reach users: app stores, over-the-air (Expo Updates, CodePush, etc.), web deploys, CI/release docs, and `eas.json` or pipeline config.> `<path>`

**iOS:** <Only for a two-app product. Store tracks, TestFlight, schemes, Fastlane lanes, who can ship.> `<ios-app/...>`
**Android:** <Only for a two-app product. Play tracks, other stores, flavors, Fastlane lanes, who can ship.> `<android-app/...>`

## Versions in the wild

<Minimum supported app version, force-update rules, compatibility checks, and how the client knows its own version.> `<path>`

**iOS:** <Only for a two-app product. Marketing version, build number, minimum-version gates.> `<ios-app/...>`
**Android:** <Only for a two-app product. Version name, version code, minimum-version gates.> `<android-app/...>`

## Permissions

<OS permissions the app requests, when they are asked, and what breaks without them—`Info.plist`, `AndroidManifest.xml`, Expo plugins, or runtime permission code.> `<path>`

**iOS:** <Only for a two-app product. Usage strings, when the app asks, what happens if the user denies.> `<ios-app/...>`
**Android:** <Only for a two-app product. Manifest permissions, runtime request, deny behaviour.> `<android-app/...>`

## Push notifications

<Push providers, registration flow, what triggers a notification, and platform-specific setup.> `<path>`

**iOS:** <Only for a two-app product. APNs, notification service extension, what a tap opens.> `<ios-app/...>`
**Android:** <Only for a two-app product. FCM, notification channels, what a tap opens.> `<android-app/...>`

## Links into the app

<URL schemes, universal links, app links, intent filters, and which in-app screens they open.> `<path>`

**iOS:** <Only for a two-app product. URL schemes and associated domains.> `<ios-app/...>`
**Android:** <Only for a two-app product. Intent filters and App Links (`autoVerify`).> `<android-app/...>`

## App lifecycle and offline

<Foreground/background behavior, what works offline, sync on reconnect, and splash or loading states.> `<path>`

**iOS:** <Only for a two-app product. Background, offline, reconnect.> `<ios-app/...>`
**Android:** <Only for a two-app product. Background, offline, reconnect.> `<android-app/...>`

## Data on the device

<Local storage, caches, secure storage, SQLite, and what persists between sessions.> `<path>`

**iOS:** <Only for a two-app product. Core Data, Keychain, files, what logout keeps.> `<ios-app/...>`
**Android:** <Only for a two-app product. Room, files, what logout keeps.> `<android-app/...>`

## Native code and extensions

<Custom native modules, config plugins, widgets, share extensions, and anything outside the shared JS/Dart layer.> `<path>`

**iOS:** <Only for a two-app product. Targets, Swift packages, widgets, extensions.> `<ios-app/...>`
**Android:** <Only for a two-app product. Gradle modules, widgets, build variants.> `<android-app/...>`

## Device and OS support

<Minimum iOS/Android/OS versions, device exclusions, tablet vs phone, and where those values are set.> `<path>`

**iOS:** <Only for a two-app product. Deployment target, iPhone vs iPad.> `<ios-app/...>`
**Android:** <Only for a two-app product. minSdk, targetSdk, tablet layouts.> `<android-app/...>`

## Store and regional rules

<Store listing constraints, in-app purchase regions, content rules, or feature flags tied to geography.> `<path>`

**iOS:** <Only for a two-app product. Store copy, payments, country gates.> `<ios-app/...>`
**Android:** <Only for a two-app product. Store copy, payments, flavor or country gates.> `<android-app/...>`