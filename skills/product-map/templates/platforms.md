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

## Surfaces

<Which mobile (and desktop-wrapped) surfaces exist—e.g. iOS app, Android app, web in a shell—and where each lives in the repo.> `<path>`

## Platform differences

<Behavior or UI that differs between iOS, Android, web, or desktop wrappers; cite platform-suffixed files or `.ios`/`.android` branches.> `<path>`

## Releases and updates

<How builds reach users: app stores, over-the-air (Expo Updates, CodePush, etc.), web deploys, CI/release docs, and `eas.json` or pipeline config.> `<path>`

## Versions in the wild

<Minimum supported app version, force-update rules, compatibility checks, and how the client knows its own version.> `<path>`

## Permissions

<OS permissions the app requests, when they are asked, and what breaks without them—`Info.plist`, `AndroidManifest.xml`, Expo plugins, or runtime permission code.> `<path>`

## Push notifications

<Push providers, registration flow, what triggers a notification, and platform-specific setup.> `<path>`

## Links into the app

<URL schemes, universal links, app links, intent filters, and which in-app screens they open.> `<path>`

## App lifecycle and offline

<Foreground/background behavior, what works offline, sync on reconnect, and splash or loading states.> `<path>`

## Data on the device

<Local storage, caches, secure storage, SQLite, and what persists between sessions.> `<path>`

## Native code and extensions

<Custom native modules, config plugins, widgets, share extensions, and anything outside the shared JS/Dart layer.> `<path>`

## Device and OS support

<Minimum iOS/Android/OS versions, device exclusions, tablet vs phone, and where those values are set.> `<path>`

## Store and regional rules

<Store listing constraints, in-app purchase regions, content rules, or feature flags tied to geography.> `<path>`