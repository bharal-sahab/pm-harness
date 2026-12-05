# Bluesky product-map run observations

Facts from following `pm-start` then `product-map` on the Bluesky `social-app` checkout. Checkpoints are what would have been shown to the PM. The PM was not live; each checkpoint is treated as confirmed with "Looks good, go ahead." Setup questions were answered in advance with "Use the defaults."

## Checkpoint 1

# PM status

No `pm/` folder yet.

## Next

- Set up pm/ (pm-start does this), then run product-map to build the knowledge base.

You also asked to map the product, so after setup the next skill is `product-map` (writes `pm/product/*`).

Five setup questions. Defaults are in brackets.

1. Product name [social-app]
2. Which tracker the team uses: Jira, Linear, or none [none: markdown only]
3. Tracker project or team key, if any [none]
4. Any folders the harness must not read [none]
5. Which platforms or surfaces the product ships on [web, mobile]

Platform guess behind question 5: the README ships a web app at bsky.app plus iOS and Android store apps. The repo is a React Native application (Expo): `package.json` has `ios`, `android`, and `web` scripts, and `app.config.js` sets the Expo app name to Bluesky. Not included: `api` (the AT Protocol server is a different repository; this repo is the client plus a small Go web shell), `desktop` (no Electron or Tauri app found), `cli`, `platform`.

Using those defaults: `pm/CONVENTIONS.md` copied from the pm-start template, and `pm/config.yaml` created with `product_name: social-app`, `platforms: [web, mobile]`, `audiences: []`, `tracker.system: null`, `exclude_paths: []`, `depth: standard`.

## Checkpoint 2

Product: social-app - Bluesky is the social app people use to post, follow, and message on the AT Protocol network. This repository is the iOS, Android, and web client (the network servers live elsewhere).

Platforms: web, mobile

Audiences: members (signed-in people), visitors (people with no session, who can open some public screens; messages, notifications, settings, and moderation require a session)

Capability areas (proposed):

- Accounts and sign-in - create an account, sign in, recover access, and land in a queued, deactivated, or taken-down state. `src/screens/Signup`, `src/screens/Login`, `src/state/session`
- Home and feeds - the following timeline, Discover, and custom feeds. `src/features/followingV2/home`, `src/screens/Feeds`, `src/screens/CustomFeed`
- Posts and threads - write, reply, repost, quote, and like. `src/view/com/composer`, `src/screens/PostThread`
- Profiles and the social graph - profiles, follows, lists, starter packs. `src/screens/Profile`, `lexicons/app/bsky/graph`
- Search and topics - the Explore tab, hashtags, and topics. `src/screens/Search`, `src/routes.ts`
- Notifications - activity about you. `src/screens/Notifications`
- Messages - direct and group chats. `src/screens/Messages`, `lexicons/chat/bsky`
- Moderation and age rules - blocks, mutes, labels, reports, appeals, and age gates. `src/screens/Moderation`, `src/ageAssurance`
- Media - photos, video, GIFs, and link cards. `src/view/com/composer`, `src/lib/constants.ts`
- Bookmarks - saved posts. `src/screens/Bookmarks.tsx`
- Live - a live status on a profile, plus live-event feeds. `src/features/liveNow`, `src/features/liveEvents`
- Atmosphere - a gated Discover / Explore / Apps area. `src/screens/Atmosphere`
- Getting started - onboarding, contacts, and invites. `src/screens/Onboarding`, `src/features/inviteFriends`
- Settings - language, appearance, notifications, app passwords, beta switches. `src/screens/Settings`
- Sharing and public links - embeds, link warnings, and share-out images. `bskyembed`, `bskylink`, `bskyogcard`

Excluded paths: the survey's license list is not adopted as-is. It includes product source (`src/view/shell/Drawer.tsx`, `src/view/shell/desktop/RightNav.tsx`, `src/lib/hooks/useNotificationHandler.ts`) and `./bskyweb/` because those strings appear in files that also contain license wording. Confirmed exclude list is the artwork, icon, and trademark paths `ASSETS.md` says the MIT license does not cover (illustrations, UI/brand/community icons, app icons, images, splash, logo files, embed assets, logo components, share-sheet marks, App Clip icon). Permissively licensed fonts and flag icons stay readable. `bskyweb/` stays readable.

Depth: standard (all pages, 3-5 journeys)

## Checkpoint 3

Pages to write:

- `pm/product/capabilities.md` - the 15 areas above
- `pm/product/journeys/create-account.md` - sign up on bsky.social
- `pm/product/journeys/publish-post.md` - write and publish a post
- `pm/product/journeys/home-feed.md` - open Home and read the following feed
- `pm/product/journeys/send-message.md` - send a direct message
- `pm/product/data-model.md`
- `pm/product/integrations.md`
- `pm/product/platforms.md` (mobile is in config)
- `pm/product/how-it-is-built.md`
- `pm/product/domain-glossary.md`
- `pm/product/OVERVIEW.md`
- `pm/product/open-questions.md`
- `pm/product/_meta.yaml`

Left out of the deep pass: Ozone admin lexicons under `lexicons/tools/ozone`, e2e and storybook screens, the dev-env package, generated native `ios/` and `android/` projects (they are produced by Expo prebuild and are not in the tree), and field-by-field lexicon schemas. Licensed image files are excluded and not described.

Parallel subagents were not started. Each capability area was read in this session.

## Observations

| # | Step | What happened | Choice made | Severity (low/medium/high) |
|---|------|---------------|-------------|----------------------------|
| 1 | pm-start Q1 | The default product name is "the repo name". The checkout folder is `bluesky`, `package.json` name is `bsky.app`, the Expo display name is `Bluesky`, and the GitHub repository is `bluesky-social/social-app`. | Used `social-app`, the GitHub repository name. Pages still call the product Bluesky, which is the name in `app.config.js`. | low |
| 2 | product-map survey, platforms | Platform guess was `api, mobile, platform, web`. Any `go.mod` adds `api` (`bskyweb/go.mod`). Express in `bskylink` and `bskyogcard` also adds `api`. Eight or more workspace packages adds `platform`. | Kept `web` and `mobile`. Those matches are the web shell, two small helpers, and a monorepo, not a product API or a developer platform. | medium |
| 3 | product-map survey, license paths | "License-restricted areas" lists product source because a file with restrictive wording contributes every path-like string in it. That includes `src/view/shell/Drawer.tsx`, `src/view/shell/desktop/RightNav.tsx`, `src/lib/hooks/useNotificationHandler.ts`, and `./bskyweb/` from the README. `NOTICE.md` also lists the npm package `@atproto/api` and `@expo/vector-icons`. | Excluded only artwork, icons, and trademarks that `ASSETS.md` says the MIT license does not cover. Did not exclude `bskyweb/`, shell screens, or permissively licensed fonts and flag icons. | high |
| 4 | product-map survey, docs | "Existing docs" keeps README, AGENTS, CLAUDE, CONTRIBUTING, and architecture names. It omitted `docs/build.md`, `docs/deploy-ota.md`, `docs/localization.md`, `docs/release-model.md`, and `docs/testing.md`. | Read `docs/release-model.md` and the Bitdrift section of `docs/build.md` anyway, because the skill also says to read top-level `docs/`. | medium |
| 5 | product-map survey, feature folders | "Feature-bearing folders" stops at 40 and is mostly nested `components` folders and Android module paths. `src/state/session` and `src/screens/Settings` are not in the list. | Chose capability areas from `src/routes.ts`, `src/screens`, and `src/features`, not from that capped list. | medium |
| 6 | product-map survey, API specs | "API specs: none found". The scanner looks for OpenAPI, GraphQL, and protobuf. This app's contract is the lexicon JSON under `lexicons/`. | Treated `lexicons/` as the contract and cited those files in the data model and glossary. | medium |
| 7 | product-map survey, integrations | "Integration hints" printed only Sentry. The env key list also had GrowthBook, Bitdrift, metrics, and geolocation, and the code has chat, video, GIF, and link-card hosts. The hint list is a fixed set of payment, email, and auth names. | Wrote the hosts from `src/lib/constants.ts` and `app.config.js` into `integrations.md`. | medium |
| 8 | product-map survey, feature flags | The flag list is every scanned file whose first 12KB mentions GrowthBook, including tests and `src/storage/schema.ts`. | Used call sites such as `AtmosphereScreenEnable` and `following_v2:enable` instead of that file list. | low |
| 9 | product-map survey, mobile markers | The "Mobile markers" section lists only AndroidManifest files inside `modules/`. The app's own `Info.plist` and `android/` project are not in the repo (Expo prebuild). The later "Mobile app signals" section does read `app.config.js`. | Used `app.config.js` and `eas.json` for `platforms.md`. Noted min SDK 24 only as a comment in `src/lib/haptics/android.ts`. | low |
| 10 | product-map templates, `_meta.yaml` | The template's `page_sources` has no keys for `platforms.md` or `open-questions.md`. The skill says to record a source folder for each page. | Added both keys. | low |
| 11 | product-map workflow | The survey command redirects to `/tmp/pm-survey.md`. The report is long, mostly because of the license path list. | Used the script's printed output, per the task. Did not write `/tmp`. | low |
| 12 | product-map step 4 | The skill says to give each capability area to a parallel subagent when the agent supports that. This session could not start subagents. | Read the areas in this session. Breadth is uneven: composer, sign-up, and chat were read further than search, onboarding, and "go live". Gaps are in `open-questions.md` and `_meta.yaml` `not_covered`. | low |
| 13 | product-map step 3 | The profile checkpoint asks for a one-line capability list before investigation. Folder names mislead: Moderation inbox is the member's own reports and notices, not a moderator console. Atmosphere is only a title until the screen is opened. | Read routes and a few screens before writing the checkpoint text, then kept going as if it had been confirmed. | low |
| 14 | product found, not asked | `JOINED_THIS_WEEK` is a hardcoded 560000, commented as an estimate from 2024-12-18, shown as if it were a live count. The survey does not surface constants like this. | Recorded it under CAP-growth. | low |
| 15 | product found, not asked | `lexicons/tools/ozone` is a moderation-console contract in the same tree as the consumer app. No screen in this app is that console. | Left it in `not_covered` and distinguished it from the moderation inbox in the glossary. | low |
| 16 | check script | A backticked relative path with an extension is checked as a repo file. `static/embed.js`, which is a path on the embed host, warned as missing. | Reworded the cell so it cites `src/lib/constants.ts` instead. Re-run was 0 errors, 0 warnings. | low |
