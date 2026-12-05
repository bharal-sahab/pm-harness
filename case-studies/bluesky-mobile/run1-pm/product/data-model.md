---
id: PROD-data-model
type: product-page
title: social-app data model
status: draft
updated: 2026-11-16
source_commit: 9747031e9b73e33d671f3db94dfc0e917bd7864c
---

# Data model, in plain language

The nouns of Bluesky, as this app uses them. The records live in the member's account (their personal data server). The AppView is the read model the app uses for feeds, profiles, and search. Chat messages live in the chat service, not in the account record set.

## Map

```mermaid
erDiagram
  ACCOUNT ||--|| PROFILE : has
  ACCOUNT ||--o{ POST : writes
  ACCOUNT ||--o{ FOLLOW : creates
  POST ||--o{ LIKE : receives
  POST ||--o| THREADGATE : limits_replies
  POST ||--o| POSTGATE : limits_quotes
  ACCOUNT ||--o{ LIST : owns
  LIST ||--o{ LISTITEM : includes
  LIST ||--o| STARTERPACK : backs
  ACCOUNT ||--o{ CONVO : joins
  CONVO ||--o{ MESSAGE : contains
  POST ||--o{ BOOKMARK : saved_by
```

## Entities

### Account

The signed-in identity. The app can keep several accounts and switch. A session is a token from the account host. `src/state/session/types.ts:9`

- **Key fields:** service URL, handle, email, whether email is confirmed, access token, status
- **States:** no session, then a normal session. Scope `com.atproto.signupQueued` means the account is waiting in line. Status `deactivated` and `takendown` replace the app. `src/state/session/session-data.ts:13` `src/view/shell/index.tsx:261`

```mermaid
stateDiagram-v2
  [*] --> NoSession
  NoSession --> Queued: signupQueued scope
  NoSession --> Active: session
  Queued --> Onboarding: queue activated
  Active --> Deactivated: status deactivated
  Active --> TakenDown: status takendown
  Deactivated --> Active: activateAccount
```

- **Belongs to / has many:** one profile, many posts, follows, lists

### Profile

What other people see on the account: display name (64 graphemes), description (256), pronouns (20), avatar, banner, website, up to 10 links, and an optional pinned post. `lexicons/app/bsky/actor/profile.json:10`

- **Key fields:** `displayName`, `description`, `pronouns`, `avatar`, `banner`, `links`, `pinnedPost`
- **States:** none found. It is a record with key `self`, so there is one per account.
- **Belongs to / has many:** the account. A profile can point at a starter pack the member joined through.

### Post

A piece of text and optional media. It can be a reply, in which case it points at a parent and a root. `lexicons/app/bsky/feed/post.json:7`

- **Key fields:** `text` (300 graphemes), `embed`, `langs` (up to 3), `reply`, `labels` (the author's own content warnings), `createdAt`
- **States:** published once the account host accepts the write. The AppView may lag behind that. `src/view/com/composer/Composer.tsx:1080`
- **Belongs to / has many:** the author. Has likes, reposts, quotes, and replies. May have one threadgate and one postgate.

### Like, repost, and follow

Each is its own record on the actor's account. A like declares a like of a subject. A follow declares a follow of another account. Duplicate follows are ignored by the AppView. `lexicons/app/bsky/feed/like.json` `lexicons/app/bsky/graph/follow.json:28`

### Threadgate and postgate

Threadgate says who may reply. An empty list means nobody. Up to 5 rules, and up to 300 hidden replies. The record key must match the root post. Postgate says who may embed or quote the post. Empty or missing rules mean anyone can. `lexicons/app/bsky/feed/threadgate.json` `lexicons/app/bsky/feed/postgate.json:23`

### List and starter pack

A list has a name (1 to 64 characters) and a purpose: moderation (mute or block the whole list), curation (a feed or reply rules), or reference (the people in a starter pack). A starter pack points at a list, has a name of at most 50 graphemes, and up to 3 feeds. The app caps the people in a pack at 500, default 150. `lexicons/app/bsky/graph/defs.json:3` `lexicons/app/bsky/graph/starterpack.json:14` `src/lib/constants.ts:21`

### Conversation and message

Not an account record. A conversation is direct or a group, and is either a request or accepted. Lock status is unlocked, locked, or locked permanently. A message is text of at most 1,000 graphemes, optional embed, optional reply to another message in the same conversation. `lexicons/chat/bsky/convo/defs.json` `src/lib/constants.ts:71`

```mermaid
stateDiagram-v2
  [*] --> Request
  Request --> Accepted: someone sends
  Accepted --> Accepted: further messages
```

### Bookmark

A saved post, stored through the AppView (`createBookmark` / `deleteBookmark`), not as a record the composer writes. `src/state/queries/bookmarks/useBookmarkMutation.ts:33`

### Notification

A reason plus the subject. Known reasons include like, repost, follow, mention, reply, quote, starterpack-joined, verified, unverified, like-via-repost, repost-via-repost, subscribed-post, and contact-match. `lexicons/app/bsky/notification/listNotifications.json:105`

### Age assurance

Not a social record. Status is unknown, pending, assured, or blocked. Access is unknown, none, safe, or full. Device signals stay on the device and are keyed by the region they were captured in. `src/ageAssurance/types.ts:22` `src/ageAssurance/types.ts:7`

## Where the data lives

The member's posts, follows, likes, and profile are records on their account host (the personal data server). The app reads feeds, threads, and profiles through the Bluesky AppView at `https://public.api.bsky.app`, by sending requests with an `atproto-proxy` header. Chat uses a separate proxy, `did:web:api.bsky.chat#bsky_chat`. Moderation appeals go to the moderation service. Link cards come from `cardyb.bsky.app`. Video bytes go to `video.bsky.app`. `src/state/session/clients.ts:30` `src/lib/constants.ts:13` `src/lib/constants.ts:209`
