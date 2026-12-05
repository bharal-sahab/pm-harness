---
id: PROD-how-it-is-built
type: product-page
title: How Bluesky is built
status: draft
updated: 2026-11-16
source_commit: 9747031e9b73e33d671f3db94dfc0e917bd7864c
---

# How it is built (for PMs)

What you need to write a spec or talk to engineering. The product behaviour is in [capabilities.md](capabilities.md).

## The big picture

```mermaid
flowchart LR
  Member --> App
  App --> AccountHost
  App --> AppView
  App --> ChatService
  App --> VideoService
  WebVisitor --> BskyWeb
  BskyWeb --> App
```

A person uses one React Native app on iOS, Android, or the web. Writes (a post, a follow, a profile edit) go to their account host. Reads of the public network come back from an app view, which has already indexed those records. Chats and video uploads are separate services. For bsky.app, a small Go server delivers the same app as a web page `bskyweb/README.md:29`.

The network protocol and the servers that implement it live in another repository. This repo vendors the lexicon JSON files so the app knows the request shapes `lexicons/app/bsky/feed/post.json`.

## The building blocks

| Block | What it is (plain words) | Why a PM should care | Where |
|-------|--------------------------|----------------------|-------|
| Screens and features | The pages a person sees. New screens go in `src/screens`, not the older `src/view/screens`. | A spec's "screen" usually maps to a folder here. | `AGENTS.md:81` |
| Shell | Tabs, drawer, desktop sidebars, composer entry | This is where web and phone navigation diverge. | `src/view/shell/index.tsx` |
| Session | Who is signed in, switching accounts, creating an account | Taken-down and deactivated accounts never reach the shell. | `src/state/session/types.ts` |
| Composer | Writing a post or a thread | Length, media caps, and reply rules are enforced here before the network call. | `src/view/com/composer/Composer.tsx` |
| Queries | Cached reads of feeds, profiles, threads | Most "the screen is stale" bugs are here, not in the pixels. | `src/state/queries` |
| Lexicons | The contract for every record and request | If a field is not in the lexicon, the app cannot rely on it. | `lexicons/app/bsky` |
| GrowthBook | Remote on/off switches | Several shipped-looking areas (Atmosphere, group chats, the new home feed) are switches. | `src/analytics/features/index.ts` |
| ALF | The design system (colors, spacing, type) | Specs that invent one-off spacing fight this. | `src/alf/README.md` |
| Companion services | Go web server, embed app, link warnings, share images | They are in this repo but they are not the phone app. | `bskyweb/README.md` |

## Repository tour

| Folder | What lives there |
|--------|------------------|
| `src/screens` | Newer full-page screens (login, messages, settings, bookmarks) |
| `src/features` | Cross-screen features: live, contacts invite, the new home feed |
| `src/view` | Older screens and the app shell. Avoid putting new product surfaces here. |
| `src/state` | Session, preferences, and server queries |
| `src/ageAssurance` | Age floor and regional access |
| `lexicons` | API and record contracts |
| `modules` | Native add-ons (share, App Clip, notifications, widgets) |
| `bskyweb` | Web server |
| `bskyembed` | Embeddable post widget |
| `bskylink` | Link warning pages |
| `bskyogcard` | Images for shared starter packs and chat invites |
| `docs` | Build, OTA, localization, and the release model |

## What makes changes easy or hard here

- A new screen that only reads existing records is mostly a client change. The lexicon and the app view already exist `lexicons/app/bsky/feed/getPostThread.json`.
- A new kind of record needs a lexicon change and a server that stores it. This repo can call it only after that exists. The video daily cap is an example: the app shows the server's sentence and does not know the number `src/view/com/composer/state/video.ts:511`.
- Web and phone share most screens, then split in files ending `.web`, `.ios`, `.android`, or `.native`. A spec that says "same on all platforms" still needs a pass on those files. Following v2 is the current example `src/features/followingV2/eligibility.ts:10`.
- Shipping a behaviour to everyone often means a GrowthBook switch first, not a binary release. Atmosphere is hidden entirely when its switch is off `src/screens/Atmosphere/index.tsx:32`.
- Over-the-air updates can change JavaScript without a store release, but only for the same app version `app.config.js:70`.
- Native add-ons (share extension, App Clip, widgets) need a store build. Changing the share-sheet query list needs a native build `app.config.js:51`.

## Technical terms you will hear

Business words are in [domain-glossary.md](domain-glossary.md). These are the engineering ones.

| Term | Meaning |
|------|---------|
| PDS | Personal data server. The account host that stores someone's records. bsky.social is the default. |
| App view | The read API that assembles feeds and threads. The app does not scan every host itself. |
| Lexicon | A JSON file that defines one record or one request. |
| DID | The permanent account id (`did:plc:...` or `did:web:...`). Handles can change; this does not. |
| XRPC | The HTTP shape of a lexicon call. Errors often come back as a named code such as `InvalidHandle`. |
| atproto proxy | A header that sends one call to chat, moderation, or notifications instead of the account host. |
| EAS | Expo's build service. Store binaries are built from `eas.json` profiles. |
| OTA | An over-the-air JavaScript update from `updates.bsky.app`. |
| ALF | The in-house design system. |
| GrowthBook | The switch service. A feature can be on for some accounts and off for others. |
