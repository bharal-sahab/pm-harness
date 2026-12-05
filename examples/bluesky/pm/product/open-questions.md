---
id: PROD-open-questions
type: product-page
title: Open questions about Bluesky
status: draft
updated: 2026-11-16
---

# Open questions

Things the code could not answer. Take these to engineering or the product owner, then record the answer in the relevant page and delete the row.

| # | Question | Why it matters | Where we looked | Ask |
|---|----------|----------------|-----------------|-----|
| 1 | What are the numeric daily video limits (videos per day, bytes per day)? | The composer only shows "too many videos" or "too many bytes". A spec cannot promise a number. | `src/view/com/composer/state/video.ts` | Video / backend |
| 2 | Is there a minimum app version that the client refuses to run? | Store and OTA policy. No force-update screen was found. OTA updates stay on the same app version. | `src/lib/hooks/useOTAUpdates.ts`, `app.config.js` | Mobile release |
| 3 | Where is the Android minimum SDK set for store builds? A comment says 24. `app.config.js` sets target 36 and does not set a minimum. The `android/` project is generated and is not in the repo. | Device support claims. | `src/lib/haptics/android.ts`, `app.config.js` | Mobile |
| 4 | What are the production GrowthBook defaults for Atmosphere, group chats, Following v2, live now, and the gallery embed? | Several areas are invisible when a switch is off, and the default is not in the repo. | `src/analytics/features/index.ts` | Growth / client |
| 5 | Which regions require 16 or 18, and which age-assurance provider runs in production on web versus phones? | Sign-up and no-access screens depend on it. Debug fixtures show 13, 16, and 18. | `src/ageAssurance/debug.ts`, `src/ageAssurance/const.ts` | Trust and safety |
| 6 | What does a member see when their account status is `suspended`? The shell replaces the app for `takendown` and `deactivated` only. | Account-state copy and support. | `src/view/shell/index.tsx`, `src/state/persisted/schema.ts` | Identity |
| 7 | Can a logged-out person on iOS and Android read a public profile the same way as on the web? Many web screens set `requireAuth`. The phone logged-out path was not traced end to end. | What "visitor" is allowed to do on each surface. | `src/Navigation.tsx`, `src/state/shell/logged-out` | Client |
| 8 | Which chat failures show a sentence in the thread, and which only mark the message failed? The client recognizes block, disabled account, missing recipient, and "follows only", and several branches set no new message. | Support macros for "my DM didn't send". | `src/state/messages/convo/agent.ts` | Chat |
| 9 | Do composer drafts sync through `app.bsky.draft`, stay on the device, or both? The composer reads that record shape. The save path was not fully traced. | Whether a draft survives a reinstall or a second device. | `src/view/com/composer/state/composer.ts`, `src/view/com/composer/drafts` | Client |
