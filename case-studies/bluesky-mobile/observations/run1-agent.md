# Bluesky product-map run observations

Facts from following `pm-start` and `product-map` on `.pilots/bluesky` at commit `9747031e9b73e33d671f3db94dfc0e917bd7864c`.

| # | Step | What happened | Choice made | Severity (low/medium/high) |
|---|------|---------------|-------------|----------------------------|
| 1 | pm-start setup | The default product name is "the repo name". The directory is `bluesky`, the GitHub repo is `social-app`, `package.json` name is `bsky.app`, and the README title is "Bluesky Social App". | Set `product_name` to `social-app`. | medium |
| 2 | pm-start check | `check_pm.py` on a new `pm/` with only `CONVENTIONS.md` and `config.yaml` reported `0 error(s), 0 warning(s)`. | Treated that as a pass. No product pages exist yet, and the checker does not require them. | low |
| 3 | product-map survey | The skill says to write the survey to `/tmp/pm-survey.md`. This run may write only under `pm/` and the observations file. | Ran `survey.py` and used its printed report. Did not create `/tmp/pm-survey.md`. | low |
| 4 | product-map survey | `survey.py` reported `Excluded paths: # repo-relative paths the harness must not read`. `pm/config.yaml` has `exclude_paths: []` with a trailing comment. The parser treats the comment text after `[]` as a path. No real folder was skipped. | Left the empty list. Will write later excludes as a YAML list so the comment cannot be read as a path. | high |
| 5 | product-map survey | Platform guess was `api, mobile, platform, web`. Any `go.mod` adds `api` (`bskyweb/go.mod`). Eight or more workspace packages add `platform`. The packages are native modules plus `bskyembed`, `bskylink`, `bskyogcard`, and `dev-env`. README and `AGENTS.md` describe a React Native app for iOS, Android, and web. | Platforms confirmed as `web` and `mobile`. Supporting services stay in the architecture and integrations pages. | medium |
| 6 | product-map survey | The markdown report lists integration hints and omits `env_keys` and `mobile_markers`, which the script collects. The only hint printed was Sentry. `.env.example` also names a metrics host, GrowthBook, Bitdrift, geolocation, live-events, and app-config worker URLs, plus appview, chat, and moderation DIDs. | Used `.env.example` and the docs, not only the survey's integration section. | medium |
| 7 | product-map survey | "License-restricted areas" was `none found`. The scan looks for enterprise, commercial, proprietary, BUSL, SSPL, or Elastic License wording. `ASSETS.md` and `README.md` say illustrations, the UI icon set, trademarks, and some images are not covered by the MIT license. | Proposed those paths as `exclude_paths` at Checkpoint 1. | high |
| 8 | product-map survey | "Feature-bearing folders" is a name match (`screens`, `components`, `modules`, `routes`, and similar) capped at 120 entries. It includes `.github/workflows` and Android `java/.../modules` trees. It does not list `src/view/com` or `src/view/shell`. `AGENTS.md` says `/view` is the older home of screens and shell and that new work should not go there by default. | Used `AGENTS.md`, `src/routes.ts`, and `src/view/com` as well as the survey list. | high |
| 9 | product-map step 4 | The skill says to give each capability area to a parallel subagent when the agent supports that. This run is already a subagent and was told not to start more. | Investigated each area in this session and wrote the pages here. | low |
| 10 | product-map survey | Feature-flag discovery matches file names containing "feature-flag". The switches that change product behavior are a GrowthBook enum in `src/analytics/features/types.ts`. The survey listed only `src/logger/sentry/featureFlags.ts`. | Used the GrowthBook enum and `.env.example` when writing integrations. | medium |
| 11 | product-map checkpoint 1 | The confirmed audiences included moderators, based on the moderation inbox route. The inbox screen loads both reports and actioned subjects. The code read here does not show that moderators are a separate audience. | Removed `moderators` from `pm/config.yaml` after the checkpoint. Left who sees the reports tab as an open question. | medium |
| 12 | product-map citations | `check_pm.py` only treats a backtick path as a citation when it contains a slash and a file extension. A citation of top-level `README.md` or `ASSETS.md` would not count. | Cited nested files such as `bskyweb/README.md` and `docs/build.md`. | low |
| 13 | product-map writing | The activate-account failure string says "continue deactivating your account" (`src/screens/Deactivated.tsx`). | Recorded the string as written in the accounts errors table. | low |

## Checkpoint 1

Product: social-app - The Bluesky social app: people post, follow, and message on the AT Protocol, on iOS, Android, and the web at bsky.app.

Platforms: web, mobile

Audiences: members (signed-in people); visitors (people reading public pages on the web without an account); moderators (people using the in-app moderation inbox)

Capability areas (proposed):

1. Accounts and session — Sign up, sign in, app passwords, and account states such as deactivated or taken down.
2. Home and feeds — The home timeline, the Following feed, and custom feeds a member saves.
3. Posts and threads — Write a post, reply, like, repost, quote, and read a thread.
4. Profiles and follows — Profiles, follow and unfollow, followers and follows.
5. Lists — Curated lists of accounts.
6. Search and discovery — Search, hashtags, and topics.
7. Notifications — Activity alerts and notification settings.
8. Messages — Direct conversations and group conversations.
9. Moderation and safety — Blocks, mutes, labels, reports, age assurance, and interaction limits.
10. Starter packs, invites, and contacts — Starter packs, invite links, and finding contacts.
11. Bookmarks — Posts a member saves.
12. Video and live — The video feed and livestreams.
13. Atmosphere — An activity timeline and an explore surface for other apps.
14. Settings — Language, appearance, privacy, content, accessibility, and beta switches.
15. Sharing and link safety — Embedded posts, link cards, and the link-warning service.

Not in the capability map: dev-env, patches, scripts, lint rules, Storybook, debug screens (`/sys/debug`, `/sys/log`), translation catalogs, and the internals of native helper modules. Share extension, push notifications, and home-screen widgets get a short note in how the app is built.

Excluded paths:

- `assets/illustrations` — commissioned artwork; the MIT license does not cover it (`ASSETS.md`)
- `assets/icons/ui` — icon set licensed to Bluesky for its own products
- `assets/app-icons` — Bluesky trademarks
- `assets/splash` — brand splash images
- `assets/images` — product imagery the MIT license does not cover
- `assets/kawaii.png` and `assets/kawaii_smol.png` — third-party artwork
- `assets/logo.png`, `assets/favicon.png`, `assets/default-avatar.png`, `assets/icon-android-foreground.png`, `assets/icon-android-monochrome.png`, `assets/icon-android-notification.png` — trademarks or brand images
- `code-signing` — contains `certificate.pem`

Depth: standard (all pages, 3-5 journeys)

## Checkpoint 2

Pages to write:

- `pm/product/capabilities.md` — 15 capabilities from the confirmed list
- `pm/product/journeys/create-account.md` — sign up, queue, and the start of onboarding
- `pm/product/journeys/publish-a-post.md` — composer through the "post was sent" confirmation
- `pm/product/journeys/follow-someone.md` — follow from a profile
- `pm/product/journeys/send-a-message.md` — email check, length limit, and send
- `pm/product/data-model.md`
- `pm/product/integrations.md`
- `pm/product/how-it-is-built.md`
- `pm/product/domain-glossary.md`
- `pm/product/OVERVIEW.md`
- `pm/product/open-questions.md`
- `pm/product/_meta.yaml`

Journeys, and why:

1. Create an account — how someone becomes a member.
2. Publish a post — the main thing members do.
3. Follow someone — how the home Following feed gets its posts.
4. Send a message — the other primary signed-in loop, with gates the other flows do not have.

Left out of this pass: native-module internals, the full catalog of moderation labels, the Ozone admin tool beyond the in-app inbox and the takedown appeal, search ranking, contact matching, the GIF picker, translation catalogs, Storybook, and debug screens. Following v2 and Atmosphere are described from the flag and the schema notes, not from a full screen-by-screen trace. Those gaps go in `_meta.yaml` `not_covered` and in open questions.
