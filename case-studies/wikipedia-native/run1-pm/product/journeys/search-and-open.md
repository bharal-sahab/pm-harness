---
id: JRN-search-and-open
type: journey
title: Search and open an article
status: draft
updated: 2026-12-30
source_commit: d66122b86613ad694b1f0677ce4885c323b5efef
capabilities: [CAP-search, CAP-reading, CAP-discovery]
---

# Journey: Search and open an article

**Actor:** reader  **Trigger:** opens Search or types in the search field  **Outcome:** an article from the result list is open

## The flow

```mermaid
flowchart TD
  Start[Reader opens Search] --> Type[Types a query]
  Type --> Prefix[App asks Wikipedia for matching titles]
  Prefix --> Results{Any results?}
  Results -->|Yes| Open[Reader taps a result]
  Results -->|No| Empty[Shows No results found]
  Open --> Article[Article screen]
```

## Step by step

| # | What the user does or sees | What the system does | Code |
|---|----------------------------|----------------------|------|
| 1 | Opens Search | iOS Search tab; Android Search tab currently hosts History, from which search starts | `wikipedia-ios/Wikipedia/Code/SearchTabCoordinator.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/navtab/NavTab.kt` |
| 2 | Types | Android prefix search and full-text search call MediaWiki | `apps-android-wikipedia/app/src/main/java/org/wikipedia/dataclient/Service.kt:50` |
| 3 | Sees matches or an empty state | Empty Android search shows "No results found" | `apps-android-wikipedia/app/src/main/res/values/strings.xml:147` |
| 4 | Taps a result | Article journey starts | `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/PageActivity.kt` |

## Business rules

- Search hint on Android is "Search Wikipedia" `apps-android-wikipedia/app/src/main/res/values/strings.xml:12`
- Semantic and interleaved search are behind experiments on iOS `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Experiments/WMFExperimentsDataController.swift`

## What can go wrong

| Situation | What the user experiences | What the system does | Code |
|-----------|---------------------------|----------------------|------|
| No matches | "No results found" | Shows empty state | `apps-android-wikipedia/app/src/main/res/values/strings.xml:147` |
| Search inside a reading list finds nothing | "No results found in \"%s\"" | Scoped empty state | `apps-android-wikipedia/app/src/main/res/values/strings.xml:148` |

## Events and notifications

- Android search research events exist in analytics helpers `apps-android-wikipedia/app/src/main/java/org/wikipedia/analytics/eventplatform/SearchResearchEvent.kt`

## Open questions

- Whether Android Search tab showing History first is intentional product design or a transitional UI was not answered by a product comment in code.
