---
id: JRN-home-feed
type: journey
title: Read the home feed
status: draft
updated: 2026-11-16
source_commit: 9747031e9b73e33d671f3db94dfc0e917bd7864c
capabilities: [CAP-feeds, CAP-posts]
---

# Journey: Read the home feed

**Actor:** A member  **Trigger:** They open the app, or go to Home  **Outcome:** They see posts from the following timeline or from Discover

## The flow

```mermaid
flowchart LR
  Member --> Home
  Home --> FollowingFeed
  Home --> DiscoverFeed
  FollowingFeed --> Thread
  DiscoverFeed --> Thread
```

## Step by step

| # | What the user does or sees | What the system does | Code |
|---|----------------------------|----------------------|------|
| 1 | Opens Home. On the web that is `/`. | The Home route renders either the newer Following v2 screen or the older Home screen. | `src/routes.ts:10` |
| 2 | Sees pinned feeds. | A new account's recommended pins are Discover (`whats-hot`) and the following timeline. | `src/lib/constants.ts:191` |
| 3 | Reads the following timeline. | The timeline is a saved feed of type `timeline` and value `following`. | `src/lib/constants.ts:180` |
| 4 | Opens a post. | The thread route is `/profile/:name/post/:rkey`. | `src/routes.ts:39` |

## Business rules

- Which Home screen they get depends on `following_v2:enable`. Off means the older Home in `src/view/screens/Home.tsx`. On means the fork under `src/features/followingV2/home` `src/features/followingV2/home/index.tsx:11`.
- The new following behaviour (refresh, new-posts pill, where the list is positioned) is native-only even when web is running the new screen's code `src/features/followingV2/eligibility.ts:43`.
- End-to-end builds force the switch on `src/features/followingV2/eligibility.ts:59`.

## What can go wrong

| Situation | What the user experiences | What the system does | Code |
|-----------|---------------------------|----------------------|------|
| A custom feed's generator is offline, misconfigured, or rate-limited | The feed shows its error UI. The sentence itself was not read in this pass. | The feed query drives that UI. | `src/lib/api/feed/custom.ts:74` |
| A known dead feed is opened | One feed URI is listed as shut down (`the-algorithm`). | The constant is how the app recognizes it. | `src/lib/constants.ts:196` |
| They are signed out | Home can still be on the route table. Notifications and messages cannot. | Those two screens set `requireAuth`. | `src/Navigation.tsx:939` |

## Events and notifications

- A dot on the Home tab can mark new posts when the following-v2 dot switch is on. That dot is allowed on web, unlike the rest of the following-v2 behaviour `src/features/followingV2/eligibility.ts:31`.

## Open questions

- The older Home screen's exact empty state (a brand-new account with nobody followed) was not read line by line `src/view/screens/Home.tsx`.
