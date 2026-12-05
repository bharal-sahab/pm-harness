---
id: PROD-how-it-is-built
type: product-page
title: How social-app is built
status: draft
updated: 2026-11-16
source_commit: 9747031e9b73e33d671f3db94dfc0e917bd7864c
---

# How it is built (for PMs)

What you need in order to write a spec and talk with engineering. This is the Bluesky client. The servers that store the network live elsewhere.

## The big picture

```mermaid
flowchart LR
  member[Member]
  app[Bluesky app]
  host[Account host]
  appview[AppView]
  chat[Chat service]
  member --> app
  app --> host
  app --> appview
  app --> chat
```

A member uses one React Native app on iOS, Android, or the web. Writes (a post, a follow, a profile edit) go to that member's account host, the personal data server. Reads (the home feed, a thread, search) go to the Bluesky AppView, which has already indexed the network. Messages go to a third service, the chat service. The web build is a static bundle. A small Go server, `bskyweb`, sends that bundle to the browser. `src/state/session/clients.ts:13` `bskyweb/README.md:46` `AGENTS.md` is the engineering guide. The product summary in the repo introduction matches this shape.

## The building blocks

| Block | What it is (plain words) | Why a PM should care | Where |
|-------|--------------------------|----------------------|-------|
| Screens | A full-page route. New ones go in `src/screens`. Older ones still live in `src/view` | A new page should not be added under `src/view` | `AGENTS.md` |
| Features | A slice that spans screens, such as live-now or Following v2 | The place to look for a feature that is not a single page | `src/features/followingV2/eligibility.ts` |
| Session clients | Three clients: account host, AppView, and chat | A spec should say whether a change is a write on the account or a read from the AppView | `src/state/session/clients.ts:30` |
| Lexicons | The schema catalog for records and API calls | Field limits in a spec should match these files. Some Atmosphere schemas are unpublished and checked in by hand | `lexicons/README.md:18` |
| ALF | The design system (atoms, theme, type) | Visual specs will be implemented with ALF, not a third-party component kit | `src/alf/README.md` |
| GrowthBook | Remote on/off switches | A behavior you want to ship gradually needs a flag in `Features` | `src/analytics/features/types.ts:5` |
| bskyweb | The Go process that serves the website | Web deploys can point at a bundle in S3 without rebuilding the server | `bskyweb/README.md:51` |
| bskylink | Link shortener and safety check | URL warnings are not decided inside the React app alone | `bskylink/src/routes/safelinkCheck.ts:13` |
| bskyembed and bskyogcard | Embed player and the image used when a post is shared | Changing how a post looks on other sites is these packages, not a screen | `bskyembed/README.md` `src/lib/constants.ts:18` |
| Native modules | Share sheet, push notification extension, clip, widgets, GIF view | Store features that are not React screens | `modules/BlueskyNSE/README.md` |

`AGENTS.md` has no slash, so the "where" cells above that name the engineering guide are not file citations. The guide lives at the repo root. Screen placement is also visible from the folders `src/screens` and `src/view`.

## Repository tour

| Folder | What lives there |
|--------|------------------|
| `src/screens` | Newer full-page screens: login, messages, settings, search, video |
| `src/view/com` | Older product UI: composer, feeds, profile pieces, posts |
| `src/view/shell` | Tab bar, navigation shell, logged-out and age gates |
| `src/state` | Session, preferences, and the queries that load feeds and profiles |
| `src/features` | Following v2, live now, invites, GIF picker, contact import pieces |
| `src/ageAssurance` | The age gate |
| `lexicons` | Schemas for posts, profiles, chat, and moderation |
| `bskyweb` | Web server |
| `bskylink` | Link warnings and short links |
| `bskyembed` | Embeddable post |
| `modules` | Native add-ons (share, notifications, widgets) |
| `docs` | Build, release, localization, and testing notes for engineers |

## What makes changes easy or hard here

- A new feed, button, or screen in the client can ship in this repo. A new kind of record, or a new server rule, also needs the AT Protocol repository. The app pins lexicon files and refuses hand-edits of published ones. `lexicons/README.md:3`
- Web and native share routes, but session behavior differs. With no session, native shows the logged-out screen for every route. Web does that only when the route sets `requireAuth`. `src/view/shell/createNativeStackNavigatorWithAuth.tsx:124`
- Feature flags let a behavior ship to beta members first. Only flags with a description and a beta-user rule show up on the Beta features screen. `src/analytics/features/index.ts:178`
- Age rules are split. Signup defines `is13` and `is18` but nothing in `src/` calls them. The gate that can block the whole app is age assurance, and part of that math is in the shared SDK, not in this repo. `src/screens/Signup/state.ts:113` `src/ageAssurance/types.ts:36`
- Account states (`takendown`, `deactivated`, signup queue) replace the whole shell. A feature that assumes the tab bar is visible will not run in those states. `src/view/shell/index.tsx:261`
- `JOINED_THIS_WEEK` is a hard-coded estimate (560,000, dated 18 December 2024) because there was no server route yet. If a surface still shows "joined this week", the number does not update on its own. `src/lib/constants.ts:32`

## Technical terms you will hear

Business words are in [domain-glossary.md](domain-glossary.md). These are the engineering words around them.

- **PDS** (personal data server): the account host that stores the member's records.
- **AppView**: the service that has indexed the network so the app can show a feed without asking every host.
- **Lexicon**: a schema file that names a record or an API call and its limits.
- **AT URI**: the address of one record, shaped like `at://did/.../app.bsky.feed.post/rkey`.
- **DID**: the account's permanent id. The handle can change. The DID does not.
- **Grapheme**: one visible character. Limits such as 300 are counted this way, not in bytes.
- **rkey**: the record's own id inside the account. Threadgates reuse the root post's rkey.
- **Proxy header**: how the app asks `bsky.social` to forward a call to the AppView or to chat.
- **OTA**: an over-the-air update of the JavaScript bundle, without a new store build. See `docs/deploy-ota.md`.
- **ALF**: the in-house layout and theme system.
