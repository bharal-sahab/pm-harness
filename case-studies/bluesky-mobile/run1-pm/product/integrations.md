---
id: PROD-integrations
type: product-page
title: social-app integrations
status: draft
updated: 2026-11-16
source_commit: 9747031e9b73e33d671f3db94dfc0e917bd7864c
---

# Integrations and switches

Bluesky's own services do the social work. A short list of vendors handles errors, flags, and telemetry. The protocol itself (AT Protocol) is implemented in another repository. This app speaks it through `@atproto` clients. `README.md` is the top-level introduction. The client wiring is in `src/state/session/clients.ts`.

## Third-party services

| Service | Used for | Required? | How it plugs in | Code |
|---------|----------|-----------|-----------------|------|
| Account host (PDS), default `bsky.social` | Sign-in, records the member writes | Required to have an account | Direct calls, no proxy header | `src/state/session/clients.ts:47` `src/lib/constants.ts:12` |
| AppView `public.api.bsky.app` | Feeds, threads, profiles, bookmarks, search | Required to read the network | `atproto-proxy` on the appview client | `src/lib/constants.ts:13` `src/state/session/clients.ts:30` |
| Chat `api.bsky.chat` | Direct and group messages | Required for Messages | Proxy `did:web:api.bsky.chat#bsky_chat`, overridable by env | `src/lib/constants.ts:17` `src/state/session/clients.ts:65` |
| Moderation service | Labels, takedown appeal, moderation inbox | Required for safety actions | Proxy DID from `EXPO_PUBLIC_MOD_PROXY_DID` when set | `src/screens/Takendown.tsx:53` `.env.example` |
| Video `video.bsky.app` | Video upload and playback | Required to post video | Service DID `did:web:video.bsky.app` | `src/lib/constants.ts:209` |
| Link cards `cardyb.bsky.app` | Title, description, and favicon for a URL in a post | Required for link cards | Staging host is used when the app is in dev | `src/lib/constants.ts:121` |
| GIF service `gifs.bsky.app` | GIF search via Klipy | Optional while composing | Search and featured endpoints | `src/lib/constants.ts:200` |
| Safelink, inside `bskylink` | Warn or block a URL before it is saved | Optional. Disabled means every check returns `none` | `GET /safelink/check` | `bskylink/src/routes/safelinkCheck.ts:29` |
| Embed host `embed.bsky.app` | Posts embedded on other websites | Optional for the core app | Script at `/static/embed.js` | `src/lib/constants.ts:18` |
| GrowthBook | On/off switches and a few numeric values | The app runs if the fetch fails. Web can use a snapshot baked into the page | `EXPO_PUBLIC_GROWTHBOOK_API_HOST` and client key. Web default host `https://events.bsky.app/gb` | `.env.example` `bskyweb/README.md:70` |
| Sentry | Crash reports | Optional. No DSN means no reports | `EXPO_PUBLIC_SENTRY_DSN` | `.env.example` |
| Bitdrift | Session telemetry | Optional. Missing key disables it | `EXPO_PUBLIC_BITDRIFT_API_KEY` | `.env.example` |
| Metrics API | Product metrics | Optional host | `EXPO_PUBLIC_METRICS_API_HOST` | `.env.example` |
| S3 | Published web bundles, so the site can update without a new server image | Only for the remote web mode | `BSKY_APP_STATICS_BUCKET` | `bskyweb/README.md:55` |
| Geolocation, live-events, and app-config workers | Region, live config, and remote app config in local dev | Dev URLs are optional | `GEOLOCATION_DEV_URL`, `LIVE_EVENTS_DEV_URL`, `APP_CONFIG_DEV_URL` | `.env.example` |
| Help desk | Support link | Not required to use the app | Zendesk URL | `src/lib/constants.ts:16` |
| Status page | Outage status | Not required | `https://status.bsky.app/` | `src/lib/constants.ts:141` |

`.env.example` is the file the survey's integration list under-reported. It names the hosts above. The survey markdown only printed Sentry.

## Public interfaces

This repository is the client, not the protocol spec. Other developers build on AT Protocol lexicons. The ones this app ships are under `lexicons/`, grouped as `app.bsky.*` (posts, profiles, feeds, graph), `chat.bsky.*` (messages), and `com.atproto.*` (account and repo). A few Atmosphere schemas are unpublished and are vendored here. `lexicons/README.md:18`

Sites embed a post with `https://embed.bsky.app/static/embed.js`. `src/lib/constants.ts:19`

`bskylink` is a small HTTP service: short links, redirects, and the Safelink check. It is not the social API. `bskylink/src/routes/safelinkCheck.ts:13`

The web server `bskyweb` serves the built app and can bootstrap feature flags into the HTML so the first paint does not wait on GrowthBook. `bskyweb/README.md:69`

## Feature flags and configuration

Flags are the `Features` enum. Values are read from GrowthBook. Only two have member-facing beta descriptions.

| Flag / setting | Default | What it changes | Code |
|----------------|---------|-----------------|------|
| `following_v2:enable` | Off unless targeted. Forced on in end-to-end builds | Native: keep your place in Following. Web: can render the new Home code, but place-keeping stays native | `src/analytics/features/types.ts:22` `src/features/followingV2/eligibility.ts:21` |
| `atmosphere_screen:enable` | Off unless targeted | Shows Atmosphere in the desktop nav | `src/analytics/features/types.ts:24` `src/view/shell/desktop/LeftNav.tsx:706` |
| `group_chats:disable` | Off means groups are allowed | Disables group chats when on | `src/analytics/features/types.ts:16` |
| `live_now_beta:disable` | Off means live can be available | Turns off going live | `src/features/liveNow/index.tsx:64` |
| `import_contacts:onboarding:disable` and `import_contacts:settings:disable` | Off means import can show | Hides contact import | `src/analytics/features/types.ts:13` |
| `post_gallery_embed:enable` | Off unless targeted | Gallery embeds | `src/analytics/features/types.ts:18` |
| `post_feed:known_likers:enable` and `post_thread:known_likers:enable` | Off unless targeted | "Social proofing on posts" in beta settings | `src/analytics/features/index.ts:92` |
| `composer:language_detection:enable` | Off unless targeted | Composer language detection | `src/analytics/features/types.ts:17` |
| `follow_sort:enable` | Off unless targeted | Follow sorting. The screen effect was not traced | `src/analytics/features/types.ts:21` |
| `onboarding:interests:required:enable` | Off unless targeted | Interests step can be required | `src/analytics/features/types.ts:23` |
| `share_destinations:enable` | Off unless targeted | Extra share destinations | `src/analytics/features/types.ts:25` |
| `image_uploads:native_compression:enable` and `image_uploads:web_compression:enable` | Off unless targeted | Image compression | `src/analytics/features/types.ts:26` |
| `starter_packs:config` | limit 150 | How many people a starter pack may include, capped at 500 | `src/screens/StarterPack/Wizard/State.tsx:132` |
| `trending_discover:values` and `trending_explore_topics_count:value` | Remote values | Discover trending and how many topics to show | `src/analytics/features/types.ts:31` |
| Require alt text | Off (stored on device) | Blocks posting media without alt text | `src/state/preferences/alt-text-required.tsx:27` |
| `FEATURE_GATE_BOOTSTRAP` | On | Set to `false` to stop `bskyweb` embedding the GrowthBook snapshot | `bskyweb/README.md:81` |

Beta settings only lists a flag when a GrowthBook rule targets the beta-user attribute and the app has a description for it. `src/analytics/features/index.ts:178`

## Events other systems can react to

The app does not publish a webhook bus. Other systems see AT Protocol records (a post, a follow, a like) and notification reasons. `lexicons/app/bsky/notification/listNotifications.json:105`

Inside the app, a successful top-level post emits `emitPostCreated`. Analytics events include `post:create`, `profile:follow`, and `account:loggedIn`. Those are metrics, not partner webhooks. `src/view/com/composer/Composer.tsx:1188` `src/state/queries/profile.ts:415`

Push registration is `app.bsky.notification.registerPush`. `lexicons/app/bsky/notification/registerPush.json`
