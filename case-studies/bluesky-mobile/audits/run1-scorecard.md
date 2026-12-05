# Knowledge base vs mobile scorecard

Source of the knowledge base: `.pilots/bluesky/pm/product/`. Source of the app: `.pilots/bluesky/` at the commit the pages name (`9747031e9b73e33d671f3db94dfc0e917bd7864c`). `pm/` and `.agents/` were not used as product evidence.

Ratings: **Covered** means the page explains the area in plain language and cites code. **Partial** means the area is named, uncited, or scattered. **Missing** means the pages do not answer it.

| ID | Area | Rating |
|----|------|--------|
| M1 | Surfaces | Partial |
| M2 | Platform differences | Partial |
| M3 | Release model | Partial |
| M4 | Versions in the wild | Missing |
| M5 | Permissions | Partial |
| M6 | Push notifications | Partial |
| M7 | Deep links | Partial |
| M8 | Offline and lifecycle | Partial |
| M9 | Device storage | Partial |
| M10 | Native code | Partial |
| M11 | Client-server boundary | Covered |
| M12 | Compliance | Partial |
| M13 | Accessibility and localization | Partial |
| M14 | Flags, experiments, analytics | Partial |
| M15 | Device support | Partial |

## M1 Surfaces — Partial

**Knowledge base.** `OVERVIEW.md` names three member surfaces: "The same app runs on iOS, Android, and the web at bsky.app." It also names embeds: "`bskyembed` lets other sites show a post." `how-it-is-built.md` has one row, "Share sheet, push notification extension, clip, widgets, GIF view," cited only to `modules/BlueskyNSE/README.md`. `OVERVIEW.md` then says native-module internals are not mapped. App Clip, the home-screen widget, the share extension, and the notification extension are not described as surfaces a person can open.

**Code.**

- The Expo config is one app named Bluesky, custom scheme `bluesky`, with `ios`, `android`, and `web` blocks. `app.config.js:66`, `app.config.js:68`, `app.config.js:76`, `app.config.js:208`, `app.config.js:240`.
- iOS adds three extensions: Share-with-Bluesky (`xyz.blueskyweb.app.Share-with-Bluesky`), BlueskyNSE (`xyz.blueskyweb.app.BlueskyNSE`), and BlueskyClip (`xyz.blueskyweb.app.AppClip`). `app.config.js:599`, `app.config.js:608`, `app.config.js:618`.
- A home-screen widget named "Trending Topics" is registered for iOS and Android. `app.config.js:318`.
- Other sites embed a post from `https://embed.bsky.app` via `/static/embed.js`. `src/lib/constants.ts:18`. The App Clip is a starter-pack preview that can appear before the full app is installed. `modules/BlueskyClip/README.md:3`.

**Where it belongs.** `OVERVIEW.md`, under "Platforms and surfaces."

## M2 Platform differences — Partial

**Knowledge base.** Scattered, and only for a few behaviors. `capabilities.md`: with no session, native shows the logged-out screen for every route, and the web does that only when the route sets `requireAuth`. The same page: Following v2 place-keeping "stays native-only," while the web can still render the new Home code. `OVERVIEW.md`: on the web, Search is titled Explore. `integrations.md`: the beta description for "Keep your place in the Following feed" is native-only. No per-capability platform matrix.

**Code.**

- No session shows the logged-out screen when the route requires auth or the build is native. `src/view/shell/createNativeStackNavigatorWithAuth.tsx:124`.
- Following v2 behavior is native-only. The platform check runs before the flag, so web never logs an exposure for it. The Home tab dot is the exception that also runs on web. `src/features/followingV2/eligibility.ts:21`, `src/features/followingV2/eligibility.ts:31`.
- iPhone is portrait-only. iPad allows portrait and both landscapes. Android right-to-left layout is turned off so Android keeps rendering left-to-right until RTL is QA'd. `app.config.js:85`, `app.config.js:86`, `app.config.js:303`.
- Push payload shape differs: iOS reads `trigger.payload`, Android reads `content.data`. `src/lib/hooks/useNotificationHandler.ts:432`. Share-in is an iOS share extension; Android uses `ACTION_SEND` / `ACTION_SEND_MULTIPLE` for image, video, and text. `plugins/shareExtension/withIntentFilters.js:10`, `plugins/shareExtension/withIntentFilters.js:79`.

**Where it belongs.** `how-it-is-built.md`, in "What makes changes easy or hard," with the per-capability exceptions left on each capability in `capabilities.md`.

## M3 Release model — Partial

**Knowledge base.** `domain-glossary.md` defines OTA as "an over-the-air update of the JavaScript bundle, without a new store build" and points at `docs/deploy-ota.md`. It does not name channels, say which fixes can skip store review, or distinguish a store binary from an internal build. Web deploys are described separately: `how-it-is-built.md` says `bskyweb` can point at a bundle in S3.

**Code.**

- Production OTAs can update only the JavaScript bundle. Native-module changes go through a full store release. `docs/deploy-ota.md:12`.
- EAS channels in this repo are `development`, `production` (used by both the preview and production profiles), and `testflight`. `eas.json:13`, `eas.json:43`, `eas.json:62`, `eas.json:76`.
- Updates are enabled only for TestFlight and production builds, fetched from `https://updates.bsky.app/manifest`, and Expo is told not to check by itself (`checkAutomatically: 'NEVER'`). `app.config.js:45`, `app.config.js:245`, `app.config.js:257`.
- The app checks about 10 seconds after launch, and again after it has been in the background for 15 minutes. TestFlight can prompt immediately; the comment says production does not, because of App Store guidelines. `src/lib/hooks/useOTAUpdates.ts:414`, `src/lib/hooks/useOTAUpdates.ts:29`, `src/lib/hooks/useOTAUpdates.ts:454`. An OTA is accepted only by clients with the same `appVersion`. `app.config.js:70`, `docs/build.md:223`.

A JavaScript fix can ship on the production channel without a new store submission. A native change cannot. Internal OTAs on `main` go to TestFlight and to an Android APK delivered in Slack, and a native fingerprint mismatch triggers a new client build instead. `docs/deploy-ota.md:4`.

**Where it belongs.** `how-it-is-built.md`, next to the OTA glossary line, which should stay a pointer rather than the only explanation.

## M4 Versions in the wild — Missing

**Knowledge base.** Nothing on how a running install knows its version, and nothing on a forced update or a minimum supported version. `OVERVIEW.md` only says minimum browser versions "are listed in `docs/build.md`," which is a different question (see M15).

**Code.**

- The shipped version string is `package.json` `version` (`1.138.0`) plus the native build number on iOS and Android: `` `${RELEASE_VERSION}.${nativeBuildVersion}` ``. `package.json:3`, `src/env/index.ts:34`.
- Settings shows that string as "Version …". A tap copies version, bundle hash, bundle date, platform, OS version, and device id. `src/screens/Settings/AboutSettings.tsx:144`, `src/screens/Settings/AboutSettings.tsx:167`.
- `runtimeVersion` policy is `appVersion`, so an OTA is installed only by installs of that same app version. `app.config.js:70`, `docs/build.md:223`.
- No client gate was found that blocks an old binary or tells the member they must update. Remote app config, as typed in the client, carries live-now host allow-lists only. `src/state/appConfig.tsx:12`.

**Where it belongs.** `how-it-is-built.md`. The About row in `capabilities.md` (CAP-settings) is the member-facing half.

## M5 Permissions — Partial

**Knowledge base.** One ask is named. `capabilities.md`, under Home: "Home asks for notification permission when it is focused." No other OS permission, and no deny outcome.

**Code.**

- Declared uses: camera and photo library for pictures and posts, photo-library add for saving images, contacts for friend discovery until the member opts out, and approximate location "to determine the content and features available in your region." Microphone recording is off. Android blocks `ACCESS_FINE_LOCATION`. `app.config.js:96`, `app.config.js:100`, `app.config.js:576`, `app.config.js:587`, `app.config.js:217`, `app.config.js:285`.
- Notification permission is requested once per process, from Start Onboarding, Login, or Home, and skipped if already granted or if iOS will not ask again. A denial is not a second prompt in that same session. `src/lib/notifications/notifications.ts:247`, `src/lib/notifications/notifications.ts:264`. Home fires it on focus. `src/view/screens/Home.tsx:141`.
- If camera, photo, or video access was denied and cannot be asked again, the app alerts "Permission needed" and offers Open Settings. `src/lib/hooks/usePermissions.ts:8`. Saving an image after a denial toasts that photo-library permission is required. `src/lib/media/save-image.ts:59`. Contacts denial alerts that the member must enable access in System Settings. `src/components/contacts/screens/GetContacts.tsx:193`, `src/components/contacts/screens/GetContacts.tsx:315`.
- If notification permission can no longer be asked, Settings sends the member to the system notification screen (Android) or opens Settings (iOS). `src/screens/Settings/NotificationSettings/index.tsx:98`. Web does not request these OS permissions. `src/lib/notifications/notifications.ts:265`.

**Where it belongs.** New section on `how-it-is-built.md`. The Home sentence in `capabilities.md` can stay as the one call site.

## M6 Push notifications — Partial

**Knowledge base.** `capabilities.md`: the app can register and unregister a push token, Home asks for permission, and notification preferences have a settings screen. `integrations.md` names `app.bsky.notification.registerPush`. No push types, no cold versus warm tap, and no extension behavior. `_meta.yaml` lists the notification service extension as not covered.

**Code.**

- After login, and only on a native non-dev build, a granted token is registered with `app.bsky.notification.registerPush` as platform, token, app id `xyz.blueskyweb.app`, and `ageRestricted` when access is not full. Logout unregisters the token. `src/lib/notifications/notifications.ts:53`, `src/lib/notifications/notifications.ts:160`, `src/state/session/reducer.ts:159`.
- Reasons the client handles include like, repost, follow, mention, reply, quote, starter-pack joined, like-via-repost, repost-via-repost, verified, unverified, subscribed-post, and chat reasons (message, reaction, added to group, removed from group, join request rejected). `src/lib/hooks/useNotificationHandler.ts:25`.
- A tap while the app is running is `causedBoot: false` and opens the target URL, or the conversation for chat. A launch from a notification uses `getLastNotificationResponse` and records `causedBoot: true`. `src/lib/hooks/useNotificationHandler.ts:351`, `src/Navigation.tsx:1026`, `src/Navigation.tsx:1046`.
- On iOS, the notification service extension runs before display, without the app process: chat can play `dm.aiff` when `playSoundChat` is on, and other notifications increment the badge. Android maps the same reasons onto notification channels in the background handler. `modules/BlueskyNSE/README.md:30`, `modules/expo-background-notification-handler/README.md:129`.

**Where it belongs.** `capabilities.md`, CAP-notifications. The extension belongs with the native-modules row in `how-it-is-built.md`.

## M7 Deep links — Partial

**Knowledge base.** Routes are described as web paths (`/profile/:name`, `/search`, `/start/:name/:rkey`). `capabilities.md`: opening a `/start/:name/:rkey` link while signed in sends the member to the starter pack screen. No universal links, custom schemes, or Android view intents.

**Code.**

- Accepted prefixes are `bsky://`, `bluesky://`, and `https://bsky.app`. `src/lib/routes/linking.ts:33`.
- iOS associated domains include `applinks:bsky.app`, `applinks:staging.bsky.app`, `appclips:bsky.app`, and `appclips:go.bsky.app`, plus webcredentials for `bsky.app` and `bsky.social`. `app.config.js:28`, `app.config.js:34`. Android auto-verifies `https://bsky.app`. `app.config.js:218`.
- `bluesky://intent/...` is not a screen route. Compose opens the composer. `verify-email` consumes a code. `apply-ota` looks up a channel. Age assurance is handled elsewhere. A `/chat/:code` path opens the group-join dialog on top of Home. `src/lib/hooks/useIntentHandler.ts:84`, `src/lib/routes/linking.ts:63`.
- The trending widget opens topic and explore links through the same intent hook. `src/lib/hooks/useIntentHandler.ts:57`.

**Where it belongs.** `how-it-is-built.md`, with the starter-pack path left on CAP-starter-packs.

## M8 Offline and lifecycle — Partial

**Knowledge base.** Network failure is an error row in a few journeys, not a lifecycle. Login: "Unable to contact your service." Signup classifies a failure as `NetworkError`. Messages: a network failure stays pending and can be retried. Nothing on background, relaunch, or an interrupted flow.

**Code.**

- An offline cold start with an expired session stays signed in. Refresh swallows everything except a definitively invalid session, and requests fail until the network returns. A still-valid stored token resumes with no network call. `src/state/session/session-core.ts:295`, `src/state/session/session-core.ts:310`.
- Returning to the foreground after 15 minutes applies a fetched OTA, or checks again. The check is skipped while a pull-request channel is running. `src/lib/hooks/useOTAUpdates.ts:468`.
- Message send treats a network error as recoverable and other failures as not. `src/state/messages/convo/agent.ts:1197` is the line the journey already cites; the cold-start rule above is the one the pages omit.
- Foreground and background are themselves analytics events. `src/analytics/metrics/types.ts:156`.

**Where it belongs.** `how-it-is-built.md`. The per-flow error rows in the journeys can stay.

## M9 Device storage — Partial

**Knowledge base.** `integrations.md`: require-alt-text "is stored on device." `data-model.md`: age-assurance device signals "stay on the device and are keyed by the region they were captured in." `capabilities.md`: the app can hold several accounts. Nothing says what survives logout or reinstall. Drafts are described only by their 1,000-grapheme cap.

**Code.**

- Account sessions (service, DID, handle, email, access and refresh tokens, status) and a block of preferences (color mode, languages, alt text, haptics, hidden posts, external embeds) live in one AsyncStorage blob, `BSKY_STORAGE`. `src/state/persisted/schema.ts:15`, `src/state/persisted/schema.ts:60`, `src/state/persisted/index.ts:17`.
- A separate MMKV store, `bsky_device`, holds device id, font scale, geolocation cache, and policy-update flags. `bsky_account` holds per-account search history, recent GIFs, and cached labeler DIDs. `src/storage/schema.ts:10`, `src/storage/index.ts:150`, `src/storage/index.ts:155`.
- Logging out the current account, or every account, clears that account's tokens and unregisters push. The account row and the device store remain. `src/state/session/reducer.ts:199`, `src/state/session/reducer.ts:223`.
- Drafts are not in that device store. Saving calls `app.bsky.draft.createDraft`. "You've reached the maximum number of drafts" is the server error `DraftLimitReached`. `src/view/com/composer/Composer.tsx:735`. Reinstall removes the app sandbox, including AsyncStorage and MMKV. The only in-app wipe of both is a developer "clear storage" action, which then asks for a restart. `src/state/persisted/index.ts:66`, `src/screens/Settings/Settings.tsx:423`.

**Where it belongs.** `data-model.md`, in "Where the data lives," plus the draft row on the publish journey.

## M10 Native code — Partial

**Knowledge base.** `how-it-is-built.md` lists "Share sheet, push notification extension, clip, widgets, GIF view" as "store features that are not React screens," with a single citation, `modules/BlueskyNSE/README.md`. `OVERVIEW.md` and `_meta.yaml` say native-module internals were not mapped. The NSE readme does not describe the share sheet, the clip, the widget, or the GIF view.

**Code.**

- Share-with-Bluesky is the iOS share sheet. It accepts text, one URL, images, or one video, copies media into the `group.app.bsky` app group, and opens `bluesky://intent/compose`. The main app keeps four images or one video. `modules/Share-with-Bluesky/README.md:9`, `modules/Share-with-Bluesky/README.md:38`.
- `expo-receive-android-intents` is the Android equivalent: `ACTION_SEND` becomes the same `bluesky://intent/compose` link, with files copied into the app cache. `modules/expo-receive-android-intents/README.md:7`.
- BlueskyClip is the iOS App Clip for starter packs (`bsky.app/start/…` and `go.bsky.app/…`). It loads the page in a web view and stores `starterPackUri` for the full app. iPhone only. `modules/BlueskyClip/README.md:7`, `modules/BlueskyClip/README.md:92`.
- `expo-bluesky-swiss-army` is the shared native kit: open a link in another app, reduced motion, install referrer, shared prefs for extensions, which video is on screen, and the iOS "notification settings" button, which deep-links to `bluesky://settings/notifications`. `modules/expo-bluesky-swiss-army/README.md:9`, `modules/expo-bluesky-swiss-army/README.md:148`.

**Where it belongs.** `how-it-is-built.md`, replacing the single native-modules row. Each row needs its own feature, not one shared citation.

## M11 Client-server boundary — Covered

**Knowledge base.** `how-it-is-built.md` states the split in plain language: writes go to the account host, reads of feeds and threads go to the AppView, messages go to the chat service. `data-model.md` lists the nouns from the lexicons (profile, post, follow, threadgate, postgate, list, starter pack, conversation, bookmark, notification, age assurance), with limits and where each record lives. `capabilities.md` adds client decisions the server does not make: optimistic follow, the alt-text preference, and the AppView lag after a post is saved.

**Code.** The citations on those pages match the files.

- The appview client sends `atproto-proxy` on every request. Record helpers force `service: null`, so writes still hit the account host. The PDS client sets no proxy. The chat client proxies to `did:web:api.bsky.chat#bsky_chat`. `src/state/session/clients.ts:13`, `src/state/session/clients.ts:47`, `src/state/session/clients.ts:65`.
- Bookmarks are AppView calls (`app.bsky.bookmark.createBookmark` / `deleteBookmark`), not repo records. `src/state/queries/bookmarks/useBookmarkMutation.ts:33`.
- Post text limit is the lexicon (300 graphemes). The 1,000-grapheme draft cap and the alt-text requirement are client rules. `src/lib/constants.ts:69`, `src/state/persisted/schema.ts:106`.
- On-device age signals are not sent to the server as proof. The comment says the OS gives bounds, not a signed attestation, so the grant is stored on the device and keyed by the region that captured it. `src/ageAssurance/types.ts:12`.

**Where it belongs.** Already on `how-it-is-built.md` and `data-model.md`. Drafts, called out below, are the missing noun.

## M12 Compliance — Partial

**Knowledge base.** Age assurance is explained. `data-model.md` and `capabilities.md`: status is unknown, pending, assured, or blocked; access is unknown, none, safe, or full; access `none` replaces the app; adult content and chat can be turned off. `open-questions.md` says the per-region age table is not in this repo and the math is in `@bsky/sdk`. Signup `is13` / `is18` are flagged as unused. No store-policy constraints (encryption export, privacy nutrition labels, age-range entitlement, location accuracy).

**Code.**

- `takendown` and `deactivated` replace the shell before the age check. Access `none` shows a no-access screen. Failed age-assurance account data shows a data-unavailable screen. `src/view/shell/index.tsx:261`, `src/view/shell/index.tsx:269`.
- Starting assurance requires a country code from geolocation and sends that country and region to `app.bsky.ageassurance.begin`. No country code throws and does not start. `src/ageAssurance/useBeginAgeAssurance.ts:36`, `src/ageAssurance/useBeginAgeAssurance.ts:65`.
- iOS declares the Declared Age Range entitlement. Location is reduced accuracy, while-in-use only, and the copy says it decides regional content and features. Android blocks fine location. `app.config.js:154`, `app.config.js:572`, `app.config.js:217`.
- The iOS privacy manifest reports crash data, performance data, and other diagnostic data as not linked and not used for tracking. The app declares `usesNonExemptEncryption: false`. `app.config.js:81`, `app.config.js:157`. `is13` and `is18` are defined and have no other callers under `src/`. `src/screens/Signup/state.ts:113`.

**Where it belongs.** CAP-moderation in `capabilities.md` for the member-facing gate. The store declarations belong on `how-it-is-built.md`. The open question about the region table can stay.

## M13 Accessibility and localization — Partial

**Knowledge base.** `capabilities.md` CAP-settings names language, appearance, and accessibility as settings screens and does not say what they change. `_meta.yaml` lists "translation catalogs and the localization pipeline" as not covered. `OVERVIEW.md` repeats that translation files were not mapped.

**Code.**

- UI languages the member can pick are the `APP_LANGUAGES` list, from English through Cantonese, including `en-GB`, `pt-BR`, `pt-PT`, `zh-CN`, `zh-TW`, and `zh-HK`. `src/locale/languages.ts:57`. Lingui's source locale is `en`, and the catalog includes those plus `en-CA` and `fr-CA`. `lingui.config.ts:4`.
- The engineering workflow is Crowdin plus Lingui. Proofreaders approve strings before they ship. A nightly job extracts English. Release pulls with `pnpm intl:release`. New languages are two-letter codes, with a manual Crowdin map when two locales would collide. `docs/localization.md:3`, `docs/localization.md:23`, `docs/localization.md:49`, `docs/localization.md:66`.
- Accessibility settings are three toggles: require alt text before posting, larger alt-text badges, and, on native only, disable haptic feedback. `src/screens/Settings/AccessibilitySettings.tsx:57`, `src/screens/Settings/AccessibilitySettings.tsx:80`.
- The app reads the OS reduce-motion setting and screen-reader state. Screen reader is forced off on web because react-native-web reports it as always on. `src/state/a11y.tsx:18`, `src/state/a11y.tsx:56`. In-app font scale steps are stored on the device. `src/alf/fonts.ts:11`. Android RTL is disabled. `app.config.js:303`.

**Where it belongs.** CAP-settings in `capabilities.md` for the toggles and the language list. The Crowdin workflow belongs on `how-it-is-built.md`, which already points at `docs/` for engineers.

## M14 Flags, experiments, analytics — Partial

**Knowledge base.** `integrations.md` has a real table: flags are the `Features` enum, values come from GrowthBook, the app still runs if the fetch fails, and the web can use a snapshot baked into the page. It lists the gates a PM would ask about (Following v2, Atmosphere, group chats, live now, contacts import, gallery, known likers, language detection, starter-pack size, trending values) and says beta settings only lists a flag when a GrowthBook rule targets the beta-user attribute and the app has a description. Journeys name individual events (`post:create`, `profile:follow`, `signup:fieldError`). There is no account of experiments as distinct from on/off gates, and no picture of who receives events.

**Code.**

- Member-facing beta copy exists for exactly two flags: "Social proofing on posts," and "Keep your place in the Following feed," which returns null on web. A flag appears on the Beta screen only when a rule targets the beta-user attribute and that copy exists. `src/analytics/features/index.ts:90`, `src/analytics/features/index.ts:108`, `src/analytics/features/index.ts:178`.
- Following v2 is forced on in e2e builds so the suite does not depend on GrowthBook targeting. `src/features/followingV2/eligibility.ts:55`.
- `post_gallery_embed:enable` does not decide whether a gallery can be posted. It decides whether a legacy image embed uses the expanded gallery layout. Gallery records ignore the gate. `src/components/images/Gallery/maybeApplyGalleryOffsetStyles.ts:28`.
- The metrics catalog includes `experiment:viewed` and `feature:viewed` alongside product events such as `account:loggedIn`, `notifications:openApp`, and `signup:createAccountFailure`. `src/analytics/metrics/types.ts:26`, `src/analytics/metrics/types.ts:39`. Sentry, Bitdrift, and the metrics host are optional and each no-op when its key is missing, which `integrations.md` already says.

**Where it belongs.** `integrations.md`, under "Feature flags and configuration." The event names can stay on the journeys, but the experiment event and who the metrics client sends to belong in that section.

## M15 Device support — Partial

**Knowledge base.** `OVERVIEW.md`: "Minimum browser versions for the web build are listed in `docs/build.md`." The versions are not written out. Nothing on a minimum iOS or Android version, tablets, or form factor.

**Code.**

- iOS deployment target is 16.4. The App Clip readme repeats iOS 16.4+ and iPhone only. `app.config.js:397`, `modules/BlueskyClip/README.md:88`.
- Android `targetSdkVersion` is 36 and `compileSdkVersion` is 37. The app does not set `minSdkVersion` in `app.config.js`. The haptics table states the app's minSdk as 24 (Android 7). `app.config.js:410`, `src/lib/haptics/android.ts:11`.
- `supportsTablet` is true. iPhone orientations are portrait only. iPad allows upside-down and both landscapes. `app.config.js:77`, `app.config.js:85`, `app.config.js:86`.
- Production web minimums are Chrome and Edge 97, Firefox 104, Safari 15.4, Samsung Internet 18, including the Android and iOS variants of those browsers. `package.json:394`, `docs/build.md:14`.

**Where it belongs.** `OVERVIEW.md`, in "Platforms and surfaces," replacing the pointer to `docs/build.md` with the numbers. The iOS and Android floors belong in the same list.

## Non-mobile quality notes

These are places the pages are wrong, vague, or misleading about product behavior that is not specific to phones.

1. **A bookmark is not a heart, and a failed save does toast.** `capabilities.md` CAP-bookmarks: "The heart (the post's saved state) flips immediately and flips back if the call fails. … No toast was found in this mutation." The control is a bookmark icon, labeled "Add to saved posts" / "Remove from saved posts." `src/components/PostControls/BookmarkButton.tsx:48`, `src/components/PostControls/BookmarkButton.tsx:51`. On failure the button shows the cleaned server message as an error toast. `src/components/PostControls/BookmarkButton.tsx:100`. The mutation reverts the saved flag and logs; the toast lives in the button.

2. **The taken-down screen says "suspended," and a `suspended` session does not use that screen.** `capabilities.md` and `data-model.md` treat status `takendown` as a taken-down state whose screen replaces the app and offers an appeal. The screen a member in that state sees is titled "Your account has been suspended," and the appeal step is "Appeal suspension." `src/screens/Takendown.tsx:142`, `src/screens/Takendown.tsx:140`. Separately, `suspended` is a known persisted account status. `src/state/persisted/schema.ts:37`. The shell replaces the app only for `takendown` and `deactivated`. `src/view/shell/index.tsx:261`. A suspended account can still be inside the app; "Account has been suspended" is an error string, not a full-screen gate. `src/lib/strings/errors.ts:71`.

3. **The draft cap is a server error, not a number the client file was missing.** `journeys/publish-a-post.md` leaves an open question: the composer can say the maximum number of drafts was reached, "but the number was not in the section that was read." The string is returned when `app.bsky.draft.createDraft` fails with `DraftLimitReached`. `src/view/com/composer/Composer.tsx:735`. Drafts are account-host records. They are not in the on-device schema, and `data-model.md` does not list them.

4. **`post_gallery_embed:enable` does not turn galleries on.** `integrations.md`: the flag "Gallery embeds." The composer always allows up to 10 images. Four or fewer are stored as the legacy images embed; more than four are stored as a gallery embed. `src/view/com/composer/state/composer.ts:174`, `src/view/com/composer/Composer.tsx:199`. The flag only lets a legacy multi-image embed use the expanded layout. Gallery embeds use that layout either way. `src/components/images/Gallery/maybeApplyGalleryOffsetStyles.ts:28`.

5. **"A few" shut-down feeds is one feed.** `capabilities.md` CAP-home-feeds: "A few feed URIs are listed as shut down, including the-algorithm." `KNOWN_SHUTDOWN_FEEDS` contains one URI, the Skygaze "the-algorithm" generator. `src/lib/constants.ts:196`.
