---
id: JRN-publish-post
type: journey
title: Publish a post
status: draft
updated: 2026-11-16
source_commit: 9747031e9b73e33d671f3db94dfc0e917bd7864c
capabilities: [CAP-posts, CAP-media]
---

# Journey: Publish a post

**Actor:** A member  **Trigger:** They open the composer  **Outcome:** The post exists on their account host and shows up in the app view

## The flow

```mermaid
flowchart LR
  Member --> Composer
  Composer --> Checks
  Checks --> AccountHost
  AccountHost --> AppView
```

## Step by step

| # | What the user does or sees | What the system does | Code |
|---|----------------------------|----------------------|------|
| 1 | Writes text. A counter tracks length against 300. | The limit is 300 graphemes, not 300 bytes. | `src/lib/constants.ts:67` |
| 2 | Optionally adds up to 10 images, a video, a GIF, or a link. | More than 4 images uses the gallery embed. The older embed holds 4. | `src/view/com/composer/state/composer.ts:174` |
| 3 | Optionally changes who can reply. | The default, when no rule is saved, is everybody. Nobody is an empty allow-list. | `src/state/queries/threadgate/util.ts:38` |
| 4 | Presses publish. | The button stays disabled when the text is too long, a video failed, required alt text is missing, or a chat-invite link has no preview. | `src/view/com/composer/Composer.tsx:978` |
| 5 | Sees the post. | The app writes via the account host, then polls the app view until the new thread is visible. If that wait fails, the post was still published. | `src/view/com/composer/Composer.tsx:1059` |

## Business rules

- A thread can contain several posts. Empty posts at the end are dropped. An empty post in the middle asks the member to confirm `src/view/com/composer/Composer.tsx:1033`.
- If a video is still uploading, publish is deferred until the upload reports done `src/view/com/composer/Composer.tsx:1038`.
- Alt text is optional unless the member has turned on "require alt text", which is off by default `src/state/persisted/schema.ts:171`.
- Video cannot exceed 10 minutes or 300 MB `src/lib/constants.ts:212`.

## What can go wrong

| Situation | What the user experiences | What the system does | Code |
|-----------|---------------------------|----------------------|------|
| Over 300 graphemes | Publish stays off. | `canPost` is false. | `src/view/com/composer/Composer.tsx:985` |
| Too many images | A toast says they can only add up to the image cap per post. | Extra images are not added. | `src/view/com/composer/Composer.tsx:224` |
| Reply target was deleted | "We're sorry! The post you are replying to has been deleted." | The composer shows the error and leaves publishing mode. | `src/view/com/composer/Composer.tsx:1139` |
| Author disabled quotes | "This post's author has disabled quote posts." | Same error path. | `src/view/com/composer/Composer.tsx:1141` |
| Video over the daily cap | "You've reached your daily limit for video uploads" plus bytes or videos. | The upload does not complete. The numeric caps are on the server, not in this repo. | `src/view/com/composer/state/video.ts:525` |
| Account host rejects the post | The server's message is shown on the composer. | Publish stops. | `src/view/com/composer/Composer.tsx:1134` |

## Events and notifications

- Each published post in the thread logs a `post:create` metric, including how many images it had `src/view/com/composer/Composer.tsx:1150`.
- A published video fires a telemetry `published` callback `src/view/com/composer/Composer.tsx:1074`.

## Open questions

- The exact daily video limits (how many videos, how many bytes) are not in this repository. The app only maps the server's error text `src/view/com/composer/state/video.ts:511`.
