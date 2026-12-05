---
id: PROD-domain-glossary
type: product-page
title: Bluesky glossary
status: draft
updated: 2026-11-16
source_commit: 9747031e9b73e33d671f3db94dfc0e917bd7864c
---

# Glossary

Business terms as this product uses them. Code names are in backticks so you can recognize them in conversation.

| Term | Meaning in this product | Also called | Code name | Defined in |
|------|-------------------------|-------------|-----------|------------|
| Post | A short public message, up to 300 graphemes, with optional media | Skeet is not the product word. The UI says post. | `app.bsky.feed.post` | `lexicons/app/bsky/feed/post.json` |
| Thread | A post plus its replies, or several posts written together in the composer | | thread | `src/view/com/composer/Composer.tsx:963` |
| Reply gate | Who is allowed to reply: everyone, no one, people you follow, followers, mentioned accounts, or a list | Threadgate | `app.bsky.feed.threadgate` | `src/state/queries/threadgate/types.ts:1` |
| Quote | A post that embeds someone else's post. The author can turn this off. | Quote post | postgate embedding rules | `src/view/com/composer/Composer.tsx:1141` |
| Repost | Sharing someone's post onto your profile without adding your own text | | `app.bsky.feed.repost` | `lexicons/app/bsky/feed/repost.json` |
| Like | A positive mark on a post | | `app.bsky.feed.like` | `lexicons/app/bsky/feed/like.json` |
| Handle | The name people type, such as `name.bsky.social` | Username on the sign-in form | handle | `src/screens/Login/LoginForm.tsx:312` |
| Account host | Where the account and its records live. The default is bsky.social. Someone can use another host. | PDS, service, hosting provider | `service` | `src/lib/constants.ts:11` |
| Following feed | Posts from accounts you follow, in time order | Timeline | `following` | `src/lib/constants.ts:180` |
| Discover | Bluesky's ranked "what's hot" feed, pinned for new accounts next to Following | What's hot | `whats-hot` | `src/lib/constants.ts:168` |
| Custom feed | A feed published by any account, not only by Bluesky | Feed generator | `app.bsky.feed.generator` | `lexicons/app/bsky/feed/generator.json` |
| List | A named set of accounts, used for a feed or for who may reply | | `app.bsky.feed` is not the list. The list record is `app.bsky.graph.list` | `lexicons/app/bsky/graph/list.json` |
| Starter pack | A shareable set of accounts for a new person to follow. Default size constant 150, maximum 500. | | `app.bsky.graph.starterpack` | `src/lib/constants.ts:21` |
| Label | A moderation mark (for example a content warning) applied by a labeling service | | label | `src/lib/constants.ts:207` |
| Labeler | A service the member subscribes to, up to 20, that publishes labels | | labeler | `src/lib/constants.ts:207` |
| Moderation inbox | The member's own reports and the notices on their account, including appeals. Not the moderator console. | | ModerationInbox | `src/screens/ModerationInbox/index.tsx:52` |
| Block | The other person cannot interact with you, and chat sends fail if a block exists | | `app.bsky.graph.block` | `lexicons/app/bsky/graph/block.json` |
| Mute | Hide an account or a thread from yourself without telling them | | `app.bsky.graph.muteActor` | `lexicons/app/bsky/graph/muteActor.json` |
| Bookmark | A private save of a post, listed at Saved | | `app.bsky.bookmark` | `src/screens/Bookmarks.tsx:56` |
| Message | A chat message, up to 1,000 graphemes, on the chat service rather than the account host | DM | `chat.bsky.convo.sendMessage` | `src/lib/constants.ts:71` |
| Atmosphere | A separate Discover / Explore / Apps area, hidden unless a switch is on | | Atmosphere | `src/screens/Atmosphere/index.tsx:32` |
| Grapheme | The unit of length for posts and messages. One emoji counts as one, even if it is several bytes. | Character, loosely | `MAX_GRAPHEME_LENGTH` | `src/lib/constants.ts:67` |
| Age assurance | The check that can refuse sign-up or replace the app with a no-access screen, using age and region | | `minAccessAge` | `src/ageAssurance/const.ts:14` |

## Easily confused

- **Repost vs quote:** A repost puts their post on your profile as-is `lexicons/app/bsky/feed/repost.json`. A quote embeds it inside a post you write, and the author can forbid that `src/view/com/composer/Composer.tsx:1141`.
- **Mute vs block:** Mute only changes what you see (`muteActor`). Block is mutual silence, and a block also fails a chat send `src/state/messages/convo/agent.ts:1203`.
- **Following feed vs a custom feed:** Following is the special timeline of people you follow `src/lib/constants.ts:180`. A custom feed is someone else's algorithm, including Discover.
- **List vs feed:** A list is a set of accounts `lexicons/app/bsky/graph/list.json`. A feed is an ordering of posts. A list can be used as the source of a feed, and also as a reply allow-list.
- **Like vs bookmark:** A like is public on the post `lexicons/app/bsky/feed/like.json`. A bookmark is your private saved list `src/screens/Bookmarks.tsx:81`.
- **Handle vs DID:** The handle is what people type and it can change. The DID is the permanent id stored on the session `src/state/persisted/schema.ts:27`.
- **Moderation inbox vs a moderator tool:** The inbox in this app is the member's reports and account notices `src/screens/ModerationInbox/Notice.tsx:52`. Ozone, the moderation console, is only present here as lexicon files under `lexicons/tools/ozone`, not as a screen.
