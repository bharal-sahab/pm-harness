---
id: PROD-platforms
type: product-page
title: Bluesky platforms
status: draft
updated: 2026-11-16
source_commit: 9747031e9b73e33d671f3db94dfc0e917bd7864c
---

# Platforms (for PMs)

How Bluesky ships on phones and on the web. One pass for the whole app. The native `ios/` and `android/` projects are not in the repo; Expo generates them at prebuild time `package.json` script `prebuild`.

## Surfaces

Three surfaces ship from this repo.

- **iOS and Android apps**, one Expo app named Bluesky, bundle id and Android package `xyz.blueskyweb.app` `app.config.js:66`.
- **Web app** at bsky.app. A Go service in `bskyweb/` serves the built web bundle `README.md:13`.
- **Add-ons on the phones**, not separate products: an iOS App Clip (`modules/BlueskyClip`), a share extension (`modules/Share-with-Bluesky`), a notification service extension (`modules/BlueskyNSE`), and a trending-topics widget (`modules/TrendingTopicsWidget`).

Phones use a tab shell. The tab bar tracks Home, Search, Messages, Notifications, and your profile `src/view/shell/bottom-bar/BottomBar.tsx:72`. Web uses one flat stack. Its Search screen is titled Explore `src/Navigation.tsx:908`.

## Platform differences

- Home's newer following behaviour runs on phones only. Web can render the new Home file while the switch is on, but the new refresh and positioning behaviour stays off `src/features/followingV2/eligibility.ts:10`.
- Messages on the web use a split inbox and thread `src/Navigation.tsx:945`.
- iOS flushes a pending autocorrect suggestion before a message is sent, so the corrected word is what goes out `src/screens/Messages/components/MessageComposer.tsx:204`.
- Image compression is gated separately on web and on native `src/lib/media/image/compressToFit.web.ts:21`.
- The repo has many web-only files (111 paths containing `.web.`) and smaller sets of `.ios.`, `.android.`, and `.native.` files. The survey counted them; they are the mechanical split between the three surfaces.
- Age checks can use on-device signals on iOS 26+ and Android API 23+. Web skips that and uses another provider `src/ageAssurance/const.ts:28`.

## Releases and updates

Store builds go out through EAS. Profiles include `production` (channel `production`, submitted to the App Store id `6444370199` and the Play production track) and `testflight` (channel `testflight`). Android internal testing uses the `testflight-android` submit track `internal` `eas.json:96`.

Production and TestFlight builds turn on over-the-air updates from `https://updates.bsky.app/manifest`, unless `DISABLE_UPDATES` is set `app.config.js:45`. The client schedules a check and waits 10 seconds before asking the update server `src/lib/hooks/useOTAUpdates.ts:434`. Updates are signed when enabled `app.config.js:248`.

Web is a separate build (`pnpm build-web`) copied into the Go server `bskyweb/README.md:25`. The release naming scheme (version, native tag, OTA tag `ota-x.y.z-N`) is documented in `docs/release-model.md:3`.

## Versions in the wild

The app version in this checkout is `1.138.0` in `package.json`. Expo's runtime version policy is `appVersion`, so an over-the-air update only applies to a matching store version `app.config.js:70`.

A force-update that blocks an old binary was not found in the code that was read. The client checks for an over-the-air update and logs a failure if the check throws for a reason other than the network `src/lib/hooks/useOTAUpdates.ts:429`.

## Permissions

Declared on iOS in the Expo config:

- Camera, for profile pictures, posts, and other content `app.config.js:96`
- Photo library, to read images for the same uses, and to save images `app.config.js:98`
- Background mode `remote-notification` `app.config.js:93`
- Location only while the app is in use, approximate, full accuracy off. The string says Bluesky uses approximate location to decide content and features for the region `app.config.js:573`

Android blocks `ACCESS_FINE_LOCATION` `app.config.js:217`. A microphone usage string was not found in `app.config.js`.

## Push notifications

Phones register with a notification service. The client sends those calls with an atproto proxy of the form `<did>#bsky_notif` `src/lib/constants.ts:290`. The Android app expects a `google-services.json` file `app.config.js:215`. The Expo notifications plugin is registered in the same config `app.config.js:418`. iOS lists remote notifications as a background mode `app.config.js:93`. A native notification service extension lives in `modules/BlueskyNSE`.

What the server decides to push is not in this repo. Preferences the member sets are `app.bsky.notification.putPreferences` `lexicons/app/bsky/notification/putPreferences.json`.

## Links into the app

- URL scheme `bluesky` `app.config.js:68`
- Universal links for `bsky.app` and `staging.bsky.app`, plus App Clip links for `bsky.app` and `go.bsky.app` `app.config.js:27`
- Password autofill is associated with `bsky.app` and `bsky.social` `app.config.js:34`
- Android opens `https://bsky.app` links in the app `app.config.js:218`
- In-app paths are listed in `src/routes.ts`. Examples: `/profile/:name`, `/profile/:name/post/:rkey`, `/messages/:conversation`, `/starter-pack/:name/:rkey`.

## App lifecycle and offline

An offline cold start stays signed in. If the saved tokens are expired, a failed refresh still resolves with those stale tokens, and later requests fail until the network returns `src/state/session/session-core.ts:299`. The app does not bounce the person to the sign-in screen just because the phone is offline.

Network failures are recognized by matching the error text. One pattern is "internet connection appears to be offline" `src/lib/network-error.ts:14`.

A full offline reading mode for the home feed was not found in the files read.

## Data on the device

- Accounts, tokens, and preferences (including "require alt text") are one JSON blob in AsyncStorage under the app's storage key `src/state/persisted/index.ts:80` and `src/state/persisted/schema.ts:15`.
- A bad value in that blob can fail the whole parse, which drops every saved account and preference and boots signed out `src/state/persisted/schema.ts:21`.
- Other key-value data uses MMKV `src/storage/index.ts:2`.
- No `expo-secure-store` usage was found. Session tokens live in the AsyncStorage account record.

## Native code and extensions

Custom native modules under `modules/`:

| Module | What a PM should know |
|--------|------------------------|
| `modules/BlueskyClip` | iOS App Clip |
| `modules/Share-with-Bluesky` | Share into Bluesky from other apps |
| `modules/BlueskyNSE` | Notification service extension |
| `modules/TrendingTopicsWidget` | Home-screen trending widget |
| `modules/expo-receive-android-intents` | Android share and view intents |
| `modules/expo-background-notification-handler` | Background notification handling |
| `modules/expo-bluesky-gif-view` | GIF display |
| `modules/expo-bluesky-image-compressor` | Image compression |
| `modules/expo-emoji-picker` | Emoji picker |
| `modules/bottom-sheet` | Sheet UI |
| `modules/expo-bluesky-swiss-army` | Small native helpers, including platform info used by persisted state |
| `modules/react-native-scroll-forwarder` | Profile-header scrolling |

## Device and OS support

- iOS deployment target 16.4 `app.config.js:397`
- iPhone is portrait only. iPad allows portrait and landscape, and tablets are supported `app.config.js:77`
- Android `targetSdkVersion` 36 and compile SDK 37 `app.config.js:410`
- A comment in the haptics helper says the app's Android min SDK is 24 `src/lib/haptics/android.ts:11`. That number is not set in `app.config.js`. The generated `android/` project is not in the repo.
- Spoken name on iOS is "Blue Sky" `app.config.js:102`

## Store and regional rules

No in-app purchase or store billing setup was found in `app.config.js` or `eas.json`.

Regional behaviour that was found is age assurance. The client picks a platform id of `web`, `ios`, or `android` and applies the region's `minAccessAge` `src/ageAssurance/const.ts:21`. Location used for that is approximate `app.config.js:575`. Debug fixtures show region minimums of 13, 16, and 18; the live table is not in the repo `src/ageAssurance/debug.ts:50`.
