# Audit M1–M5: platforms

Knowledge base: `.pilots/bluesky/pm/product/` (chiefly `platforms.md`). Source: Bluesky social-app at `.pilots/bluesky/`, ignoring `pm/` and `.agents/`.

Ratings: Covered, Partial, Missing. Substance: `full`, `thin`, or `mention-only`.

## M1 Surfaces

**Rating:** Partial. **Substance:** full.

**What the knowledge base says**

`platforms.md` Surfaces: "Three surfaces ship from this repo." It names one Expo app for iOS and Android (`xyz.blueskyweb.app`), the web app at bsky.app served by `bskyweb/`, and phone add-ons: "an iOS App Clip (`modules/BlueskyClip`), a share extension (`modules/Share-with-Bluesky`), a notification service extension (`modules/BlueskyNSE`), and a trending-topics widget (`modules/TrendingTopicsWidget`)."

Embeds are not in that inventory. `how-it-is-built.md` lists "`bskyembed` | Embeddable post widget". `capabilities.md` CAP-sharing: "The embed script is `https://embed.bsky.app/static/embed.js`."

**Missing specifics**

1. The App Clip is a starter-pack preview that can run without the full app. `modules/BlueskyClip/README.md:3`
2. The notification extension rewrites the push before it is shown (badge count and custom sound) while the main app is not running. `modules/BlueskyNSE/README.md:3`
3. The share extension accepts text, URLs, images, and video from other iOS apps. The knowledge base only names the module. `modules/Share-with-Bluesky/README.md:7`

## M2 Platform differences

**Rating:** Partial. **Substance:** thin.

**What the knowledge base says**

`platforms.md` Platform differences: "Home's newer following behaviour runs on phones only." Also: messages on the web "use a split inbox and thread"; iOS "flushes a pending autocorrect suggestion before a message is sent"; "Image compression is gated separately on web and on native"; age checks "can use on-device signals on iOS 26+ and Android API 23+. Web skips that." It adds an uncited count of `.web.` / `.ios.` / `.android.` / `.native.` files.

`capabilities.md` repeats the messages, compression, age-signal, and share-addon notes under a few capabilities. Most capability sections do not say where behavior differs.

**Missing specifics**

1. Web does not ask for photo-library permission; it uses a file picker and treats access as granted. `src/lib/hooks/usePermissions.ts:29`
2. The push-permission prompt runs only on native. On Android, `canAskAgain` stays true after one in-app denial, so the client blocks a second prompt in the same session. `src/lib/notifications/notifications.ts:248`
3. The trending widget ships on both phones, with different layouts: iOS system families versus an Android 4×3 cell. `app.config.js:330` and `app.config.js:340`

## M3 Release model

**Rating:** Covered. **Substance:** full.

**What the knowledge base says**

`platforms.md` Releases and updates: "Store builds go out through EAS. Profiles include `production` (channel `production`, submitted to the App Store id `6444370199` and the Play production track) and `testflight` (channel `testflight`). Android internal testing uses the `testflight-android` submit track `internal`." Production and TestFlight "turn on over-the-air updates from `https://updates.bsky.app/manifest`, unless `DISABLE_UPDATES` is set." The client "waits 10 seconds before asking the update server." Updates are signed. Web is a separate `pnpm build-web` copied into the Go server. Naming (version, native tag, OTA tag `ota-x.y.z-N`) points at `docs/release-model.md`.

`how-it-is-built.md`: "Over-the-air updates can change JavaScript without a store release, but only for the same app version." "Native add-ons (share extension, App Clip, widgets) need a store build."

**Missing specifics**

1. EAS also has a `development` channel, and the client treats `pull-request-*` channels as manual applies. `eas.json:15` and `src/lib/hooks/useOTAUpdates.ts:41`
2. TestFlight prompts as soon as an update exists. Production does not prompt; it checks quietly. `src/lib/hooks/useOTAUpdates.ts:455`
3. Expo's own check is off (`checkAutomatically: 'NEVER'`). A JavaScript fix still depends on the client's own check. `app.config.js:257`

## M4 Versions in the wild

**Rating:** Partial. **Substance:** thin.

**What the knowledge base says**

`platforms.md` Versions in the wild: "The app version in this checkout is `1.138.0` in `package.json`. Expo's runtime version policy is `appVersion`, so an over-the-air update only applies to a matching store version." "A force-update that blocks an old binary was not found." `open-questions.md` asks the same question and records that no force-update screen was found.

`package.json` is `1.138.0`. A search of `src/` found no minimum-version gate or force-update screen. That negative claim matches the code that was read.

**Missing specifics**

1. The running phone build reports `APP_VERSION` as the release semver plus the native build number. `src/env/index.ts:34`
2. Web reports the release semver only, with no build number appended. `src/env/index.web.ts:10`
3. The semver itself is `EXPO_PUBLIC_RELEASE_VERSION` or, if unset, `package.json`. Store version numbers are sourced remotely by EAS, not only from that file. `src/env/common.ts:10` and `eas.json:5`

## M5 Permissions

**Rating:** Partial. **Substance:** thin.

**What the knowledge base says**

`platforms.md` Permissions: iOS strings for "Camera, for profile pictures, posts, and other content", "Photo library, to read images … and to save images", background mode `remote-notification`, and "Location only while the app is in use, approximate, full accuracy off." "Android blocks `ACCESS_FINE_LOCATION`." "A microphone usage string was not found in `app.config.js`."

It does not say when any permission is asked, or what happens on deny. Contacts are not listed.

**Missing specifics**

1. Contacts are declared and asked on the find-friends screen. Denial shows "You've denied access to your contacts" and tells the person to enable it in system settings. `app.config.js:587` and `src/components/contacts/screens/GetContacts.tsx:315`
2. Camera is asked from the composer. If the system will not ask again, the app shows "Permission needed" and offers Open Settings. A denied photo-library save shows a toast instead of saving. `src/lib/hooks/usePermissions.ts:90` and `src/lib/media/save-image.ts:69`
3. Notification permission is requested on native at start-onboarding, login, and home. If status is denied and the OS will not ask again, the client returns and does not register a push token. Location denial in the region dialog says to enable location in system settings. Camera and image-picker microphone permission are set to false, so there is no microphone prompt. `src/lib/notifications/notifications.ts:264`, `src/components/dialogs/DeviceLocationRequestDialog.tsx:87`, and `app.config.js:285`

## Spot-check: 10 citations in `platforms.md`

| # | Citation | Sentence claim | Verdict |
|---|----------|----------------|---------|
| 1 | `app.config.js:66` | Bundle id and Android package `xyz.blueskyweb.app` | Does not support. Line 66 is `name: 'Bluesky'`. Bundle id is line 78. Android package is line 216. |
| 2 | `src/view/shell/bottom-bar/BottomBar.tsx:72` | Tab bar tracks Home, Search, Messages, Notifications, and profile | Supports. Line 72 reads those five tab flags. |
| 3 | `src/features/followingV2/eligibility.ts:10` | Newer Home following behaviour is phones-only; web keeps old refresh | Supports. Line 10 says Following v2 is native-only and web keeps its fetch, refresh, and navigation. |
| 4 | `src/screens/Messages/components/MessageComposer.tsx:204` | iOS flushes a pending autocorrect suggestion before send | Supports. Line 204 is the `IS_IOS` branch that starts that flush. |
| 5 | `eas.json:96` | Android internal testing uses submit track `internal` | Does not support. Line 96 is `"submit": {`. Track `internal` is line 107. |
| 6 | `src/lib/hooks/useOTAUpdates.ts:434` | Client waits 10 seconds before asking the update server | Supports. Line 434 is the `10e3` delay on that check. |
| 7 | `app.config.js:70` | Runtime version policy is `appVersion` | Supports. Line 70 opens `runtimeVersion`; line 71 is `policy: 'appVersion'`. |
| 8 | `app.config.js:96` | Camera usage string for profile pictures, posts, and other content | Supports. Line 96 is `NSCameraUsageDescription` with that string on the next line. |
| 9 | `app.config.js:27` | Universal links for bsky.app and staging.bsky.app, App Clip links for bsky.app and go.bsky.app | Supports. Line 27 starts `ASSOCIATED_DOMAINS`; those four hosts are lines 28–31. |
| 10 | `src/state/session/session-core.ts:299` | Expired tokens: a failed refresh keeps the stale tokens and stays signed in offline | Supports. Line 299 is the comment that says a failed refresh resolves with the stale tokens. |

**8 of 10 supported.**
# M6–M10 audit

Source checkout compared with `pm/product/`. Ratings: Covered, Partial, Missing. Substance: `full`, `thin`, or `mention-only`.

## M6 Push notifications

**Rating:** Partial. **Substance:** thin.

**What the knowledge base says**

- `platforms.md`: "Phones register with a notification service. The client sends those calls with an atproto proxy of the form `<did>#bsky_notif`." Same page names `google-services.json`, the Expo notifications plugin, iOS background mode `remote-notification`, and that `modules/BlueskyNSE` exists. It says server push decisions are not in the repo, and preferences are `app.bsky.notification.putPreferences`.
- `capabilities.md`: "Push registration is sent to a notification service via an atproto proxy header." Confidence note: "Individual notification types were not listed one by one."
- `journeys/send-message.md`: "Chat push is a separate registration on the notification service `src/lib/constants.ts:296`." That line is `NOTIF_SERVICE` (`#bsky_notif`), the same proxy as other pushes. Chat is a payload `reason`, not a second registration.

**Missing**

1. One `registerPush` body carries `serviceDid`, `platform`, `token`, `appId: 'xyz.blueskyweb.app'`, and `ageRestricted`. `src/lib/notifications/notifications.ts:53`. Logout unregisters that token. `src/state/session/reducer.ts:187`.
2. Reasons include `like`, `repost`, `follow`, `mention`, `reply`, `quote`, `chat-message`, `chat-reaction`, group-chat reasons, `starterpack-joined`, `verified`, and `subscribed-post`. `src/lib/hooks/useNotificationHandler.ts:25`. A tap maps like/repost to the subject post, reply/quote/mention to the new post, follow to the profile, and verified to `/notifications`. `src/lib/hooks/useNotificationHandler.ts:448`. Chat opens the conversation, or the inbox if the person was removed or rejected. `src/lib/hooks/useNotificationHandler.ts:244`.
3. Warm tap: `addNotificationResponseReceivedListener` (`src/lib/hooks/useNotificationHandler.ts:332`), metric `causedBoot: false` (`src/lib/hooks/useNotificationHandler.ts:353`). Cold start: `getLastNotificationResponse()` (`src/Navigation.tsx:1026`), metric `causedBoot: true` (`src/Navigation.tsx:1048`), skipped when a link launched the app. The iOS extension rewrites `chat-message` and `chat-reaction` into a communication notification and increments the badge for other reasons. `modules/BlueskyNSE/NotificationService.swift:48`.

## M7 Deep links

**Rating:** Partial. **Substance:** thin.

**What the knowledge base says**

- `platforms.md`: "URL scheme `bluesky`." Universal links for `bsky.app` and `staging.bsky.app`, App Clip links for `bsky.app` and `go.bsky.app`. "Android opens `https://bsky.app` links in the app." "In-app paths are listed in `src/routes.ts`," with profile, post, messages, and starter-pack examples.
- The native-module table says `expo-receive-android-intents` is "Android share and view intents." It does not say those intents open the composer.

**Missing**

1. The navigator accepts `bsky://`, `bluesky://`, and `https://bsky.app` only. `src/lib/routes/linking.ts:33`. `staging.bsky.app` is an associated domain (`app.config.js:29`) and is not one of those prefixes. A native link that is not a tab root is stacked on Home. `src/lib/routes/linking.ts:99`.
2. Paths containing `intent/` are not turned into a screen. `src/lib/routes/linking.ts:58`. `compose` opens the composer with text, images, or video; `verify-email`, `age-assurance`, and `apply-ota` are the other handled types. `src/lib/hooks/useIntentHandler.ts:85`. A chat-invite code opens the group-chat join flow. `src/lib/hooks/useIntentHandler.ts:70`.
3. Android `ACTION_SEND` of plain text is rewritten to `bluesky://intent/compose?text=`. `modules/expo-receive-android-intents/android/src/main/java/xyz/blueskyweb/app/exporeceiveandroidintents/ExpoReceiveAndroidIntentsModule.kt:42`. The Expo intent filter itself is `VIEW` of `https://bsky.app`. `app.config.js:218`.

## M8 Offline and lifecycle

**Rating:** Partial. **Substance:** thin.

**What the knowledge base says**

- `platforms.md`: "An offline cold start stays signed in. If the saved tokens are expired, a failed refresh still resolves with those stale tokens, and later requests fail until the network returns." Network failures match error text, including "internet connection appears to be offline." "A full offline reading mode for the home feed was not found in the files read."
- `journeys/send-message.md`: "The network drops. The message stays pending and is marked recoverable."

**Missing**

1. A return from background counts as significant after 30 seconds on iOS and 60 seconds on Android, so short Android picker trips are ignored. `src/lib/appState.ts:60`. Home then checks for new posts if the feed clock is at least 2 minutes old. `src/features/followingV2/home/useNewPostsCheck.ts:16`.
2. The React Query cache is stored per account under `queryClient-<did>`, and serialization includes the Following snapshot, so a relaunch can show the last cached reads. `src/lib/react-query.tsx:188`. While the app is active it rechecks connectivity every 2 seconds if the client thinks it is offline. `src/lib/react-query.tsx:88`.
3. Unsent chat text is an in-memory reducer and dies with the JS runtime. `src/state/messages/message-drafts.tsx:12`. A saved post draft is written with `app.bsky.draft.createDraft` first; local media is copied only after that call succeeds. `src/view/com/composer/drafts/state/queries.ts:171`.

## M9 Device storage

**Rating:** Partial. **Substance:** thin.

**What the knowledge base says**

- `platforms.md`: "Accounts, tokens, and preferences (including "require alt text") are one JSON blob in AsyncStorage." A bad value "drops every saved account and preference and boots signed out." "Other key-value data uses MMKV." "No `expo-secure-store` usage was found. Session tokens live in the AsyncStorage account record."
- `data-model.md` repeats that the session and preferences are in AsyncStorage and that other local stores use MMKV. `open-questions.md` leaves composer drafts unresolved: "Whether a draft survives a reinstall or a second device."

**Missing**

1. Logging out the current account clears that account's `refreshJwt` and `accessJwt` and keeps the account row. `src/state/session/reducer.ts:202`. It also deletes that account's persisted query cache. `src/state/session/index.tsx:365`. Logging out every account clears tokens on every row. `src/state/session/reducer.ts:226`.
2. MMKV id `bsky_device` holds device id, font, geolocation, and widget-install state, and is not part of that logout. `src/storage/index.ts:150`. MMKV id `bsky_account` holds per-account search history, recent GIFs, and cached labelers. `src/storage/schema.ts:88`.
3. Post drafts are server records (`app.bsky.draft.createDraft`). Media files live in the documents directory `bsky-draft-media`. `src/view/com/composer/drafts/state/storage.ts:9`. Media from another `deviceId` is not loaded. `src/view/com/composer/drafts/state/queries.ts:64`. No Keychain or SecureStore usage was found; the session blob is AsyncStorage key `BSKY_STORAGE`. `src/state/persisted/index.ts:17`.

## M10 Native code

**Rating:** Partial. **Substance:** thin.

**What the knowledge base says**

- `platforms.md` lists every folder under `modules/` with a one-line label: App Clip, share into Bluesky, notification service extension, trending widget, Android share and view intents, background notification handling, GIF display, image compression, emoji picker, sheet UI, "small native helpers, including platform info used by persisted state," and profile-header scrolling.
- `how-it-is-built.md`: "Native add-ons (share, App Clip, notifications, widgets)." `OVERVIEW.md` names the same four phone add-ons.

**Missing**

1. The App Clip is a starter-pack preview and join without installing the full app, for `bsky.app/start/...` and `go.bsky.app/...`. `modules/BlueskyClip/README.md:3`.
2. The notification service extension branches on `reason`: `chat-message` and `chat-reaction` become a communication notification; other reasons only update the badge. `modules/BlueskyNSE/NotificationService.swift:48`. The background-notification module stores sound and badge preferences the extension reads while the app is not running. `modules/expo-background-notification-handler/README.md:3`.
3. `expo-bluesky-swiss-army` also routes the iOS system "notification settings" button into the in-app settings screen. `modules/expo-bluesky-swiss-army/README.md:14`. The home-screen widget is filled from the same trends query as the in-app trending topics, ten items. `src/features/trendingWidget/Sync.native.tsx:31`.
# Audit M11–M15: Bluesky product knowledge base vs app source

Source checkout cited by the knowledge base: `9747031e9b73e33d671f3db94dfc0e917bd7864c`. Ratings compare `pm/product/` to the app outside `pm/` and `.agents/`.

## M11 Client-server boundary

**Rating:** Covered. **Substance:** full.

**What the knowledge base says**

- `data-model.md`: "Bluesky does not keep the social network in a database inside this app. A post, a follow, and a profile are records on the author's account host. The app reads combined views from an app view, and chats from a separate chat service." Record types are named and cited (`app.bsky.feed.post`, `app.bsky.actor.profile`, `chat.bsky.convo.sendMessage`, and others). Hosts: default `https://bsky.social`, app view `https://api.bsky.app`, chat `https://api.bsky.chat`, video `https://video.bsky.app`.
- `how-it-is-built.md`: PDS stores records, the app view assembles feeds, a lexicon is the contract, XRPC is the HTTP shape, and an atproto proxy header sends one call to chat, moderation, or notifications. "A new kind of record needs a lexicon change and a server that stores it."
- `capabilities.md` (CAP-moderation): at most 20 labeling services; reports go to that labeler's service; the default moderation proxy is Bluesky's labeler (`src/lib/constants.ts:287`). It also says the label-preference matrix was not read.

Those host and lexicon claims match `src/lib/constants.ts` (`BSKY_SERVICE` at line 11, `PUBLIC_APPVIEW` at line 247, `CHAT_SERVICE` at line 17, `VIDEO_SERVICE` at line 209, `MOD_PROXY_SERVICE` at line 287).

**Missing specifics**

1. Hide, warn, and filter are decided on the device from the member's moderation preferences. The app builds that options object locally (`src/state/preferences/moderation-opts.tsx:44`) and applies it in the client, for example when filtering notifications (`src/state/queries/notifications/grouped/moderate.ts:128`).
2. A post's `createdAt` is a client-declared timestamp on the record (`lexicons/app/bsky/feed/post.json:80`). The same record caps text at 300 graphemes and 3000 bytes (`lexicons/app/bsky/feed/post.json:28` and `:26`). The knowledge base states the grapheme cap and not the byte cap.
3. None further. The account-host / app-view / chat / video split is already cited.

## M12 Compliance

**Rating:** Partial. **Substance:** thin.

**What the knowledge base says**

- `platforms.md`: "Age checks can use on-device signals on iOS 26+ and Android API 23+. Web skips that and uses another provider." "The client picks a platform id of `web`, `ios`, or `android` and applies the region's `minAccessAge`." "Debug fixtures show region minimums of 13, 16, and 18; the live table is not in the repo." "No in-app purchase or store billing setup was found in `app.config.js` or `eas.json`." Location is approximate, and Android blocks `ACCESS_FINE_LOCATION`.
- `capabilities.md` (CAP-accounts and CAP-moderation): the app floor is 13; under the region's minimum, Next does nothing and a banner states the minimum; no access or a data failure replaces the app. "Web does not use them and falls back to another provider."

The floor, platform id, and OS gates match `src/ageAssurance/const.ts:14` and `:40`. Debug ages 13, 16, and 18 are in `src/ageAssurance/debug.ts` (lines 50, 95, and 64). Signup returns early when under the region minimum (`src/screens/Signup/StepInfo/index.tsx:118`). Taken-down, deactivated, data-unavailable, and no-access branches match `src/view/shell/index.tsx:261`–`:269`. No billing entries showed up in `app.config.js` or `eas.json`.

**Missing specifics**

1. The other provider is KWS. The client comment says unsupported versions, including web, skip the device flow and fall back to KWS (`src/ageAssurance/const.ts:38`). The notice button is "Verify now using KWS" (`src/ageAssurance/components/DeviceSignalsNotice.tsx:34`).
2. The live region table is the server method `app.bsky.ageassurance.getConfig`, called on the public app view (`src/ageAssurance/data.tsx:106`). The knowledge base says the config comes from the server and that the live table is not in the repo, and it does not name this call.
3. Store constraints that are in the Expo config and not described: export compliance is set with `usesNonExemptEncryption: false` (`app.config.js:81`), and the image-picker blocks the microphone with `microphonePermission: false` (`app.config.js:285`).

## M13 Accessibility and localization

**Rating:** Partial. **Substance:** mention-only.

**What the knowledge base says**

- `capabilities.md` (CAP-settings): "A member changes language, appearance, accessibility, content filters, notification preferences, interests, app icon, app passwords, and beta features." No locale list, no translation tool, and no accessibility control is named. The code pointer is the settings route list.
- `how-it-is-built.md`: the `docs` row is "Build, OTA, localization, and the release model," with no link to the localization doc.
- Alt text is covered as a composer rule (optional unless the member turns on "require alt text," maximum 2,000 characters), not as the accessibility screen.

**Missing specifics**

1. Translations are managed in Crowdin and implemented with Lingui (`docs/localization.md:7` and `:10`). Proofreaders approve strings before they ship; a nightly job extracts English `messages.po`.
2. The in-app language list is the `AppLanguage` enum (`src/locale/languages.ts:7`). Settings splits app language, primary language, and content languages (`src/screens/Settings/LanguageSettings.tsx:107`, `:141`, and `:177`).
3. The accessibility screen's toggles are "Require alt text before posting" (`src/screens/Settings/AccessibilitySettings.tsx:59`), a larger alt-text badge, and, on native only, "Disable haptic feedback." Font size (Smaller / Default / Larger) is on the appearance screen (`src/screens/Settings/AppearanceSettings.tsx:163`).

## M14 Flags, experiments, analytics

**Rating:** Partial. **Substance:** thin.

**What the knowledge base says**

- `integrations.md`: GrowthBook is "On/off switches for in-progress features," using `EXPO_PUBLIC_GROWTHBOOK_API_HOST` and a client key. A table names `AtmosphereScreenEnable`, `GroupChatsDisable`, `LiveNowBetaDisable`, `ShareDestinationsEnable`, and `PostGalleryEmbedEnable`, each with "Whatever GrowthBook returns" as the default. "GrowthBook defaults for the switches above are not in this repository. The client only asks whether each one is enabled." Sentry and Bitdrift are separate rows.
- `capabilities.md`: `following_v2:enable` is always on in end-to-end builds (`src/features/followingV2/eligibility.ts:60`). `AATest` is checked during navigation startup (`src/Navigation.tsx:1111`).
- Scattered metrics: `post:create` (`journeys/publish-post.md`, `src/view/com/composer/Composer.tsx:1150`), a sign-up success metric (`journeys/create-account.md`), and `bookmarks:view` (`capabilities.md`, `src/screens/Bookmarks.tsx:51`).

The named flags exist on `Features` (`src/analytics/features/types.ts:13`–`:27`). Following v2 is forced on when `IS_E2E` is set (`src/features/followingV2/eligibility.ts:60`). `AATest` is read once at startup with the comment "temp, just testing" (`src/Navigation.tsx:1111`). Flag values are not hardcoded in the repo. The client does cache GrowthBook in MMKV (`src/analytics/features/index.ts:16`).

**Missing specifics**

1. Product metrics are queued and POSTed to `METRICS_API_HOST + '/t'` (`src/analytics/metrics/client.ts:14`). The default host is `https://events.bsky.app` (`src/env/common.ts:90`). The knowledge base names a few event strings and not this pipeline.
2. GrowthBook's host defaults to that metrics host plus `/gb`, and the client key falls back to a string in the repo (`src/env/common.ts:96` and `:102`). Remote GrowthBook still decides who is in a gate; the key is not only an unset env var.
3. The flag enum also has value configs and gates the table omits, including `starter_packs:config`, trending values, image-compression gates, and `aa-test` (`src/analytics/features/types.ts:30`–`:34`). `aa-test` is the only experiment-style read called out, and only as a startup check.

## M15 Device support

**Rating:** Covered. **Substance:** full.

**What the knowledge base says**

- `platforms.md`: "iOS deployment target 16.4." "iPhone is portrait only. iPad allows portrait and landscape, and tablets are supported." "Android `targetSdkVersion` 36 and compile SDK 37." "A comment in the haptics helper says the app's Android min SDK is 24. That number is not set in `app.config.js`." Spoken name on iOS is "Blue Sky."
- `open-questions.md` repeats the Android minimum as unresolved because the generated `android/` project is not in the repo.

Those match `app.config.js:397` (deployment target `16.4`), `:77` (`supportsTablet: true`), the iPhone and iPad orientation arrays in the same `infoPlist`, `:410` (`compileSdkVersion: 37`) and `:411` (`targetSdkVersion: 36`), and `:102` (`CFBundleSpokenName: 'Blue Sky'`). `src/lib/haptics/android.ts:11` says "our minSdk (24)". The `expo-build-properties` Android block sets compile and target SDK only.

**Missing specifics**

1. Web and wide layouts use width breakpoints of phone 500, mobile 800, tablet 1300, and right nav 1100 (`src/alf/breakpoints.shared.ts:8`–`:11`).
2. iPad is detected at runtime with `Platform.isPad` (`src/env/index.ts:47`). On a tablet-or-desktop width, a signed-in native session and the web app drop the bottom bar (`src/lib/hooks/useBottomBarOffset.ts:12`).
3. None further for a store minimum OS. No `minSdkVersion` is set next to the Android compile and target SDK (`app.config.js:410`).

## Errors

1. `how-it-is-built.md` says the video daily cap is a case where "the app shows the server's sentence and does not know the number," citing `src/view/com/composer/state/video.ts:511`. Line 511 is the server string `User is not allowed to upload videos`, and the app returns its own sentence, "You are not allowed to upload videos." The daily limits are later (`video.ts:525` and `:529`) and also replace the server text with app copy ("too many bytes" / "too many videos") that does not include a number. The "does not know the number" part holds for those two branches. "Shows the server's sentence" does not, and the cited line is not the daily cap.

2. `data-model.md` says "On the phone and in the browser, the session and preferences are kept in AsyncStorage," citing `src/state/persisted/index.ts:1`. The native module writes AsyncStorage (`src/state/persisted/index.ts:80`). The web module writes `localStorage` (`src/state/persisted/index.web.ts:163`).

3. `platforms.md` says accounts, tokens, and preferences "are one JSON blob in AsyncStorage," citing `src/state/persisted/index.ts:80`. That is the native file. The web build uses `src/state/persisted/index.web.ts:163` (`localStorage.setItem`).

4. `integrations.md` says Sentry crash reports are "Off unless a build has `SENTRY_AUTH_TOKEN`," citing `app.config.js:49`. `SENTRY_AUTH_TOKEN` only sets `USE_SENTRY` for the Expo plugin (`app.config.js:48`). The runtime switch is `enabled: !env.IS_DEV && !!env.SENTRY_DSN` (`src/logger/sentry/setup/index.ts:8`). The DSN is `EXPO_PUBLIC_SENTRY_DSN` (`src/env/common.ts:107`).
