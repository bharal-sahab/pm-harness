---
id: PROD-how-it-is-built
type: product-page
title: How Wikipedia is built
status: draft
updated: 2026-12-30
source_commit: d66122b86613ad694b1f0677ce4885c323b5efef
---

# How it is built (for PMs)

What you need to know about the architecture to write good specs and have good
conversations with engineering. No code required.

## The big picture

```mermaid
flowchart LR
  Readers --> iOSApp[iOS app]
  Readers --> AndroidApp[Android app]
  iOSApp --> WikiAPIs[Wikimedia APIs]
  AndroidApp --> WikiAPIs
  iOSApp --> iOSStore[On-device Core Data]
  AndroidApp --> AndroidStore[On-device Room]
```

Readers use one of two native apps. Each app talks to Wikimedia servers for articles, search, login, edits, and notifications. Each app also keeps a local store so history, saved lists, and some articles work on the device. The two apps do not share a codebase.

## The building blocks

| Block | What it is (plain words) | Why a PM should care | Where |
|-------|--------------------------|----------------------|-------|
| iOS app target | The iPhone/iPad Wikipedia app | Most reader-facing iOS screens | `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift` |
| WMFData | Newer iOS data layer: network, cache, feature data controllers | New iOS features often land here first | `wikipedia-ios/AGENTS.md` |
| WMF Framework | Shared iOS logic for the app and extensions | Widgets and notifications reuse it | `wikipedia-ios/README.md` |
| Android `app` module | The whole Android Wikipedia app | Features are folders under `org.wikipedia` | `apps-android-wikipedia/AGENTS.md` |
| Android `dataclient` | Code that calls MediaWiki and REST APIs | Behavior often changes when an API call changes | `apps-android-wikipedia/app/src/main/java/org/wikipedia/dataclient/Service.kt` |
| Android `src/extra` | Google-only pieces: push and Google Pay | F-Droid builds stub these out | `apps-android-wikipedia/AGENTS.md` |

## Repository tour

| Folder | What lives there |
|--------|------------------|
| `wikipedia-ios/Wikipedia/Code` | iOS screens and coordinators |
| `wikipedia-ios/WMFData` | iOS data controllers by feature |
| `wikipedia-ios/Widgets` | iOS home-screen widgets |
| `apps-android-wikipedia/app/src/main/java/org/wikipedia` | Android features by folder (`page`, `feed`, `edit`, ...) |
| `apps-android-wikipedia/app/src/extra` | Closed-source Android add-ons |
| `apps-android-wikipedia/analytics/testkitchen` | Work-in-progress analytics, not yet in the app |

## What makes changes easy or hard here

- A reader-facing change often needs two implementations, one per app `wikipedia-ios/README.md`, `apps-android-wikipedia/README.md`.
- iOS is mid-migration: older code still handles some login while WMFData owns newer data controllers `wikipedia-ios/AGENTS.md`.
- Android F-Droid vs Play changes what donate and push can do `apps-android-wikipedia/AGENTS.md`.
- Many limits and experiments live in remote config or A/B tests, so a spec should say which wiki, language, and store flavor it applies to `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/analytics/ABTest.kt`.

## Technical terms you will hear

- **MediaWiki API**: the server interface the apps call to search, log in, edit, and watch pages. See [domain-glossary.md](domain-glossary.md).
- **Page Content Service**: the service that returns article summaries and mobile page HTML.
- **Echo**: Wikimedia's notification system.
- **Flavor / scheme**: a named build (prod, beta, F-Droid, Alpha) that can point at different servers or stores.
- **Core Data / Room**: the on-device databases on iOS and Android.
- **App Group**: shared iOS storage so widgets can read what the app saved.
- **DiscussionTools**: the talk-page API Android uses.
