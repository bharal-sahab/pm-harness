---
id: JRN-read-article
type: journey
title: Read an article
status: draft
updated: 2026-12-30
source_commit: d66122b86613ad694b1f0677ce4885c323b5efef
capabilities: [CAP-reading, CAP-history]
---

# Journey: Read an article

**Actor:** reader  **Trigger:** taps an article from Home, Search, a link, a widget, or an incoming Wikipedia URL  **Outcome:** the article is on screen and the visit is recorded in history

## The flow

```mermaid
sequenceDiagram
  actor Reader
  participant App as Wikipedia app
  participant API as Wikipedia APIs
  Reader->>App: Open an article
  App->>API: Fetch summary and page content
  API-->>App: Title, description, HTML
  App-->>Reader: Show the article
  App->>App: Save a history entry
```

## Step by step

| # | What the user does or sees | What the system does | Code |
|---|----------------------------|----------------------|------|
| 1 | Opens the app or a Wikipedia link | iOS handles `wikipedia://` and `https://*.wikipedia.org` article links; Android App Links open `PageActivity` | `wikipedia-ios/docs/url_schemes.md`, `apps-android-wikipedia/app/src/main/AndroidManifest.xml:114` |
| 2 | Sees the article | Android fetches the REST summary, then page HTML; Special pages skip the summary fetch | `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/PageFragmentLoadState.kt` |
| 3 | Follows links, uses find-in-page, opens media | iOS article screen is `ArticleViewController` | `wikipedia-ios/Wikipedia/Code/ArticleViewController.swift` |
| 4 | Leaves and comes back later | Android stores a history entry for the visit | `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/PageFragmentLoadState.kt:280` |

## Business rules

- Android allows at most 100 article tabs `apps-android-wikipedia/app/src/main/java/org/wikipedia/Constants.kt:46`
- If the reader is logged in and online, the app also asks whether the page is watched `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/PageFragmentLoadState.kt:162`
- A saved offline copy can be shown with the date it was stored `apps-android-wikipedia/app/src/main/res/values/strings.xml:431`

## What can go wrong

| Situation | What the user experiences | What the system does | Code |
|-----------|---------------------------|----------------------|------|
| Offline and article not saved | "Article cannot be loaded while offline." | Load fails | `apps-android-wikipedia/app/src/main/res/values/strings.xml:429` |
| iOS download fails | Alert with Retry | User can retry the download | `wikipedia-ios/Wikipedia/Code/ViewController+ArticleErrorHandling.swift` |
| Session no longer valid while checking watch status | User is logged out | `bailWithLogout` | `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/PageFragmentLoadState.kt:173` |

## Events and notifications

- Android records a page view on the app session event after a successful load `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/PageFragmentLoadState.kt:301`

## Open questions

- Exact iOS offline cache rules for an article that was never saved were not fully traced.
