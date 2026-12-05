---
id: JRN-follow-someone
type: journey
title: Follow someone
status: draft
updated: 2026-11-16
source_commit: 9747031e9b73e33d671f3db94dfc0e917bd7864c
capabilities: [CAP-profiles, CAP-home-feeds]
---

# Journey: Follow someone

**Actor:** A signed-in member  **Trigger:** They tap Follow on a profile  **Outcome:** A follow record exists, and the button shows they are following

## The flow

```mermaid
sequenceDiagram
  actor Member
  participant App
  participant Host as AccountHost
  participant AppView
  Member->>App: Tap Follow
  App-->>Member: Button shows following immediately
  App->>Host: Write a follow record
  Host-->>App: Record URI
  App->>AppView: Ask for suggested accounts
```

## Step by step

| # | What the user does or sees | What the system does | Code |
|---|----------------------------|----------------------|------|
| 1 | Opens a profile at `/profile/:name` | The profile route is available. On the web it is not marked as requiring a session. Following still needs a session because the write uses the signed-in account host | `src/routes.ts:33` `src/state/queries/profile.ts:404` |
| 2 | Taps Follow | The profile's following state is set to `pending` before the server answers | `src/state/queries/profile.ts:379` |
| 3 | Sees the button change | The app writes a follow for that account's DID on the member's own host | `src/state/queries/profile.ts:429` |
| 4 | The write finishes | The button keeps the new follow URI. The followed account is inserted at the front of the member's follows cache if it is not already there | `src/state/queries/profile.ts:328` |
| 5 | May see suggestions | The app requests suggested follows for the person just followed and keeps up to 8 who are not already followed | `src/state/queries/profile.ts:362` |

Unfollow deletes the follow record and removes that account from the cached follows list. `src/state/queries/profile.ts:434` `src/state/queries/profile.ts:347`

## Business rules

- Duplicate follows are ignored by the AppView. `lexicons/app/bsky/graph/follow.json:28`
- Mute is not unfollow. Muting sets muted and clears a repost-only mute. `src/state/queries/profile.ts:476`
- Following is one of the two feeds pinned for a new member, along with Discover. `src/lib/constants.ts:191`

## What can go wrong

| Situation | What the user experiences | What the system does | Code |
|-----------|---------------------------|----------------------|------|
| The follow write fails | No dedicated message was found in this mutation | The toggle queue is responsible for settling the optimistic state. The failure copy was not in the file | `src/state/queries/profile.ts:294` |
| The suggestion request fails | The follow itself still stands | The suggestion call is not awaited as part of the follow result | `src/state/queries/profile.ts:362` |

## Events and notifications

- `profile:follow` is recorded with whether the follow made the relationship mutual, and rough follower counts. `profile:unfollow` is recorded on unfollow. `src/state/queries/profile.ts:415` `src/state/queries/profile.ts:441`
- A follow is a known notification reason for the person who was followed. `lexicons/app/bsky/notification/listNotifications.json:108`
- The progress guide records a Follow action. `src/state/queries/profile.ts:414`

## Open questions

- What the member sees if the follow write fails after the button has already flipped. The mutation does not set an error string. `src/state/queries/profile.ts:408`
