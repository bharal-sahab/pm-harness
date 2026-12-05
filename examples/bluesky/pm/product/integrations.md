---
id: PROD-integrations
type: product-page
title: Bluesky integrations
status: draft
updated: 2026-11-16
source_commit: 9747031e9b73e33d671f3db94dfc0e917bd7864c
---

# Integrations and switches

This repository is the client and a few small web helpers. The social network's servers are not in this repo. The app talks to them with the AT Protocol, using the lexicon files under `lexicons/` as the contract.

## Third-party services

| Service | Used for | Required? | How it plugs in | Code |
|---------|----------|-----------|-----------------|------|
| bsky.social | Default account host. Sign-up and sign-in go here unless the person picks another host. | Required for the default path | `https://bsky.social` | `src/lib/constants.ts:11` |
| App view (`api.bsky.app`) | Reading posts, feeds, and threads after they are written | Required to show the network | Public app view URL | `src/lib/constants.ts:247` |
| public.api.bsky.app | Another public read endpoint constant | Used alongside the app view | Constant | `src/lib/constants.ts:13` |
| Chat service (`api.bsky.chat`) | Direct and group messages | Required for messages | Separate host, proxied with a DID | `src/lib/constants.ts:17` |
| Video service (`video.bsky.app`) | Uploading video | Required to post a video | DID `did:web:video.bsky.app` | `src/lib/constants.ts:209` |
| GIF service (`gifs.bsky.app`) | GIF search, backed by Klipy | Optional on a post | Search and featured URLs | `src/lib/constants.ts:200` |
| cardyb (`cardyb.bsky.app`) | Link preview title, image, and favicon | Optional, when a post contains a link | `/v1/extract` and `/v1/favicon`. Dev uses the staging host. | `src/lib/constants.ts:121` |
| Embed host (`embed.bsky.app`) | Script other sites use to embed a post | Optional for the member | Path is on the embed host, built from `EMBED_SCRIPT` | `src/lib/constants.ts:19` |
| bskylink | Warning pages for blocked or risky links | Part of the web product | Express app in this repo | `bskylink/README.md:1` |
| bskyogcard | Images for a shared starter pack, chat invite, or avatar stack | Part of the web product | Express app in this repo | `bskyogcard/src/routes/index.ts:13` |
| bskyweb | Serves the web app | Required for bsky.app | Go server that returns the web bundle | `bskyweb/README.md:29` |
| Updates (`updates.bsky.app`) | Over-the-air JavaScript updates for the store apps | On for production and TestFlight builds | Expo updates manifest | `app.config.js:245` |
| Sentry | Crash reports | Off unless a build has `SENTRY_AUTH_TOKEN` | Expo plugin, org `blueskyweb`, project `app` | `app.config.js:49` |
| GrowthBook | On/off switches for in-progress features | The client expects a host and key | `EXPO_PUBLIC_GROWTHBOOK_API_HOST` and client key | `src/analytics/features/index.ts:50` |
| Bitdrift | Session diagnostics for the Bluesky team | No. An empty key skips startup. | `@bitdrift/react-native` | `docs/build.md:114` |
| Zendesk | Help center and feedback form | Optional | `blueskyweb.zendesk.com` | `src/lib/constants.ts:16` |
| Status page | Public uptime page | Optional | `https://status.bsky.app/` | `src/lib/constants.ts:141` |
| Geolocation | Approximate region, for age rules and regional features | Asked when a flow needs it | Expo location, when-in-use only, full accuracy off | `app.config.js:573` |

## Public interfaces

Other clients and websites build on the same lexicon files this app vendors. The namespaces in this repo include `app.bsky.*` (posts, feeds, profiles, bookmarks, notifications), `chat.bsky.*` (conversations), and `com.atproto.*` (accounts, repos, moderation) `lexicons/app/bsky/feed/post.json`.

The embed snippet is the public widget: `https://embed.bsky.app/static/embed.js` `src/lib/constants.ts:19`.

Custom feeds are an extension point. A feed generator is its own record, and the app knows how to call `app.bsky.feed.getFeed` `lexicons/app/bsky/feed/getFeed.json`.

Link warning pages and social-card images are HTTP services in this repo, not a general public API for third-party apps `bskyogcard/src/routes/index.ts:11`.

## Feature flags and configuration

| Flag / setting | Default | What it changes | Code |
|----------------|---------|-----------------|------|
| `following_v2:enable` | Off, except end-to-end builds where it is forced on | Which Home screen renders, and (on phones) the new following behaviour | `src/features/followingV2/eligibility.ts:59` |
| `AtmosphereScreenEnable` | Whatever GrowthBook returns. Not hardcoded here. | Shows or hides Atmosphere | `src/screens/Atmosphere/index.tsx:32` |
| `GroupChatsDisable` | Whatever GrowthBook returns | Hides group chats when on | `src/screens/Messages/Settings.tsx:72` |
| `LiveNowBetaDisable` | Whatever GrowthBook returns | Turns off the live-now beta when on | `src/features/liveNow/index.tsx:64` |
| `ShareDestinationsEnable` | Whatever GrowthBook returns | Extra share destinations on a post | `src/components/PostControls/ShareMenu/ShareMenuItems.tsx:36` |
| `PostGalleryEmbedEnable` | Whatever GrowthBook returns | How a multi-image post is drawn | `src/components/Post/Embed/ImageEmbed.tsx:47` |
| `requireAltTextEnabled` | Off | Composer refuses media without alt text | `src/state/persisted/schema.ts:171` |
| Chat `allowIncoming` | People I follow, when nothing is stored | Who may message you | `src/state/queries/messages/actor-declaration.ts:35` |
| External embeds | Stored as `show` or `hide` | Whether link-card players are shown | `src/state/persisted/schema.ts:9` |
| `EXPO_PUBLIC_ENV` | Unset means a dev build | `production`, `testflight`, or `e2e` changes icons, updates, and endpoints | `app.config.js:22` |

GrowthBook defaults for the switches above are not in this repository. The client only asks whether each one is enabled.

## Events other systems can react to

The app does not publish a webhook bus. Other systems see new data because records land on the account host and the app view indexes them. The composer waits on `app.bsky.unspecced.getPostThreadV2` before it treats the post as visible `src/view/com/composer/Composer.tsx:1092`.

Chat delivery is the chat service's event log. After `sendMessage` returns, the app inserts the message locally and then reconciles with that log `src/state/messages/convo/agent.ts:1169`.

Push registration goes to the notification service proxy, not to the account host `src/lib/constants.ts:290`.
