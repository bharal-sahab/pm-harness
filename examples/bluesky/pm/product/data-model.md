---
id: PROD-data-model
type: product-page
title: Bluesky data model
status: draft
updated: 2026-11-16
source_commit: 9747031e9b73e33d671f3db94dfc0e917bd7864c
---

# Data model, in plain language

Bluesky does not keep the social network in a database inside this app. A post, a follow, and a profile are records on the author's account host. The app reads combined views from an app view, and chats from a separate chat service. See [integrations.md](integrations.md).

## Map

```mermaid
erDiagram
  ACCOUNT ||--|| PROFILE : has
  ACCOUNT ||--o{ POST : writes
  ACCOUNT ||--o{ FOLLOW : makes
  POST ||--o{ LIKE : receives
  POST ||--o{ REPOST : receives
  ACCOUNT ||--o{ LIST : owns
  LIST ||--o{ FOLLOW : can_include
  ACCOUNT ||--o{ CONVERSATION : joins
  CONVERSATION ||--o{ MESSAGE : contains
  POST ||--o{ BOOKMARK : saved_as
  ACCOUNT ||--o{ NOTIFICATION : receives
  POST ||--o{ LABEL : may_carry
```

## Entities

### Account

The signed-in identity on a host: a handle, an email, tokens, and a status. Stored on the device in the persisted account list `src/state/persisted/schema.ts:15`.

- **Key fields:** `did` (the permanent id), `handle`, `email`, `service` (which host), `signupQueued`, `status`, `isSelfHosted`
- **States:** known status strings are `takendown`, `suspended`, and `deactivated` `src/state/persisted/schema.ts:37`. A queued sign-up is a separate flag `src/state/persisted/schema.ts:34`.
- **Belongs to / has many:** one profile, many posts, follows, lists, and conversations

### Profile

What other people see: display name (64), description (256), pronouns (20) `src/lib/constants.ts:63`. The record type is `app.bsky.actor.profile` `lexicons/app/bsky/actor/profile.json`.

- **Key fields:** display name, description, avatar, banner
- **States:** a profile can also carry a live status, `app.bsky.actor.status#live` `src/features/liveNow/index.tsx:135`
- **Belongs to / has many:** one account; many posts

### Post

A short text record, optionally with images, a video, a GIF, or a link, and optionally part of a thread. Record `app.bsky.feed.post` `lexicons/app/bsky/feed/post.json`.

- **Key fields:** text (300 graphemes), created time, reply reference, embed `src/lib/constants.ts:67`
- **States:** published on the account host. The composer also keeps drafts, and draft records use `app.bsky.draft` `src/view/com/composer/state/composer.ts:149`.
- **Belongs to / has many:** likes, reposts, quotes, a reply gate, a quote gate

### Reply gate and quote gate

Who may reply, and whether others may quote the post.

- **States for replies:** everybody (no rule, or an undefined allow-list), nobody (empty allow-list), mentioned, following, followers, or a list `src/state/queries/threadgate/util.ts:31` and `src/state/queries/threadgate/types.ts:1`
- **Quote gate:** the author can disable quote posts. The composer then shows "This post's author has disabled quote posts." `src/view/com/composer/Composer.tsx:1141`

### Like and repost

A like is `app.bsky.feed.like`. A repost is `app.bsky.feed.repost` `lexicons/app/bsky/feed/like.json`.

- **Belongs to / has many:** one post, one account

### Follow, list, and starter pack

A follow is one account pointing at another `lexicons/app/bsky/graph/follow.json`. A list is a named set of accounts `lexicons/app/bsky/graph/list.json`. A starter pack is a shareable bundle of accounts to follow, default size constant 150 and max 500 `src/lib/constants.ts:21`.

### Feed

A way of ordering posts. The following timeline is the special value `following` `src/lib/constants.ts:180`. Discover and the video feed are published feed generators (`whats-hot`, `thevids`) `src/lib/constants.ts:168`. Anyone can publish a generator `lexicons/app/bsky/feed/generator.json`.

### Conversation and message

Chats are not posts. A conversation holds messages of up to 1,000 graphemes `src/lib/constants.ts:71`. The send call is `chat.bsky.convo.sendMessage` `lexicons/chat/bsky/convo/sendMessage.json`. Who may start a chat is everyone, people you follow, or no one `src/screens/Messages/Settings.tsx:75`.

- **States the client tracks on a failed send:** recoverable (network) or unrecoverable `src/state/messages/convo/agent.ts:1197`

### Notification

An activity item for the signed-in account, loaded as grouped notifications `src/screens/Notifications/index.tsx:25`. The list call is `app.bsky.notification.listNotifications` `lexicons/app/bsky/notification/listNotifications.json`.

### Bookmark

A member's private save of a post `lexicons/app/bsky/bookmark/createBookmark.json`. The saved screen can show the post or a not-found placeholder `src/screens/Bookmarks.tsx:137`.

### Label

A moderation mark on a post or account, from a labeling service the member subscribed to. The app caps subscriptions at 20 `src/lib/constants.ts:207`.

## Where the data lives

Records the member creates are written to their account host. The default host is `https://bsky.social`; a self-hosted host is allowed and stored as `isSelfHosted` `src/lib/constants.ts:11` and `src/state/persisted/schema.ts:42`. The app reads timelines and threads from the app view at `https://api.bsky.app` `src/lib/constants.ts:247`. Chats go to `https://api.bsky.chat` `src/lib/constants.ts:17`. Video bytes go to `https://video.bsky.app` `src/lib/constants.ts:209`. On the phone and in the browser, the session and preferences are kept in AsyncStorage `src/state/persisted/index.ts:1`. Other local stores use MMKV `src/storage/index.ts:2`.
