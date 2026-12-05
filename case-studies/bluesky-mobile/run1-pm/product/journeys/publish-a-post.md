---
id: JRN-publish-a-post
type: journey
title: Publish a post
status: draft
updated: 2026-11-16
source_commit: 9747031e9b73e33d671f3db94dfc0e917bd7864c
capabilities: [CAP-posts, CAP-home-feeds]
---

# Journey: Publish a post

**Actor:** A signed-in member  **Trigger:** They open the composer  **Outcome:** The post is saved on their account and a confirmation offers to view it

## The flow

```mermaid
sequenceDiagram
  actor Member
  participant App
  participant Host as AccountHost
  participant AppView
  Member->>App: Write text and optional media
  App->>Host: Save the post
  Host-->>App: Post URI
  App->>AppView: Ask for the new thread
  App-->>Member: Your post was sent
```

## Step by step

| # | What the user does or sees | What the system does | Code |
|---|----------------------------|----------------------|------|
| 1 | Opens the composer. The prompt is "What's up?" for a new post, "Write your reply" for a reply, or "Add another post" inside a thread | The composer holds one or more posts | `src/view/com/composer/Composer.tsx:1622` |
| 2 | Types | Text is limited to 300 graphemes. Empty text is allowed when there is an embed | `lexicons/app/bsky/feed/post.json:28` |
| 3 | Adds images, a video, a link, or a quote | Images are capped at 10. Video must be 10 minutes or less | `src/view/com/composer/state/composer.ts:175` `src/lib/constants.ts:212` |
| 4 | Taps post | Empty posts in a thread can be skipped after a confirmation | `src/view/com/composer/Composer.tsx:1568` |
| 5 | Waits | The app writes the post, then polls the AppView up to 5 times for the new thread | `src/view/com/composer/Composer.tsx:1058` `src/view/com/composer/Composer.tsx:1087` |
| 6 | Sees a confirmation | "Your post was sent", "Your reply was sent", or "Your posts were sent", with a View action that opens the thread | `src/view/com/composer/Composer.tsx:1231` |

Home itself is the pager of pinned feeds, including Following and Discover. Publishing does not depend on which feed is selected. `src/view/screens/Home.tsx:304`

## Business rules

- A saved draft may be up to 1,000 graphemes, which is longer than a post. `src/lib/constants.ts:69`
- If the member required alt text, an image, GIF, or video without alt text cannot be posted. `src/view/com/composer/Composer.tsx:944`
- Reply controls and quote controls are separate records. An empty reply allow-list means nobody can reply. A missing quote rule means anyone can embed the post. `lexicons/app/bsky/feed/threadgate.json` `lexicons/app/bsky/feed/postgate.json:32`
- If the AppView never shows the new thread, the post is still published. The confirmation still runs when the write returned a URI. `src/view/com/composer/Composer.tsx:1080` `src/view/com/composer/Composer.tsx:1147`

## What can go wrong

| Situation | What the user experiences | What the system does | Code |
|-----------|---------------------------|----------------------|------|
| Video over 10 minutes | "Videos must be 10 minutes or less." | The video is not accepted | `src/view/com/composer/Composer.tsx:452` |
| Missing alt text when required | A specific message for images, GIFs, or video | Publish does not proceed | `src/view/com/composer/Composer.tsx:944` |
| Replying to a deleted post | "We're sorry! The post you are replying to has been deleted." | The error replaces the server text when the message mentions a missing record | `src/view/com/composer/Composer.tsx:1139` |
| Quoting a post whose author disabled quotes | "This post's author has disabled quote posts." | Publish stops | `src/view/com/composer/Composer.tsx:1141` |
| Any other write failure | The cleaned error stays in the composer | Publishing flag is cleared | `src/view/com/composer/Composer.tsx:1134` |
| Draft too long to save | A message that the maximum is 1,000 characters | The draft is not saved | `src/view/com/composer/Composer.tsx:746` |

## Events and notifications

- `post:create` is recorded for each post that was published, including image count, whether it is a reply, and whether it has a link or a quote. `thread:create` is recorded when there is more than one post. `src/view/com/composer/Composer.tsx:1150` `src/view/com/composer/Composer.tsx:1167`
- Likes, replies, reposts, quotes, and mentions become notifications for other people. That delivery is a server concern. The reason names are in the notification schema. `lexicons/app/bsky/notification/listNotifications.json:105`
- A new top-level post emits an in-app "post created" signal. A reply does not. `src/view/com/composer/Composer.tsx:1187`

## Open questions

- The exact number of drafts allowed. The composer can say the maximum was reached, but the number was not in the section that was read. `src/view/com/composer/Composer.tsx:737`
