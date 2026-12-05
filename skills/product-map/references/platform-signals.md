# Platform signals: where features live

Use this to find entry points quickly in common stacks. Features are usually exposed in
one place (routes, screens, commands) and implemented in another (services, workflows).

## Web apps

| Stack | Pages / screens | Server logic | Data |
|-------|-----------------|--------------|------|
| Next.js (app router) | `app/**/page.tsx`, `app/**/layout.tsx` | `app/**/route.ts`, server actions | Prisma `schema.prisma`, Drizzle schemas |
| Next.js (pages router) | `pages/**/*.tsx` | `pages/api/**` | as above |
| React SPA (Vite/CRA) | `src/routes`, `src/pages`, router config | calls to an API client | API types |
| Rails | `app/views`, `config/routes.rb` | `app/controllers`, `app/services` | `app/models`, `db/schema.rb` |
| Django | `templates/`, `urls.py` | `views.py`, `services.py` | `models.py`, `migrations/` |
| Angular / Vue / Svelte | `src/app/**/*.component.ts`, `src/views`, `src/routes` | API services | API types |

## Mobile apps

| Stack | Screens | Navigation | Data / API |
|-------|---------|------------|------------|
| React Native / Expo | `src/screens`, `app/` (expo-router) | `navigation/`, `app/_layout.tsx` | API client, `state/`, `store/` |
| iOS (Swift) | `*View.swift`, `*ViewController.swift` | `Coordinator`, `NavigationStack` | `Models/`, `Services/` |
| Android (Kotlin) | `*Fragment.kt`, `*Screen.kt` (Compose), `res/layout` | `nav_graph.xml`, `NavHost` | `data/`, `repository/` |
| Flutter | `lib/**/screens`, `*_page.dart` | `go_router`, `routes.dart` | `lib/**/models`, `services/` |

When `platforms` includes mobile, use this checklist while building
`pm/product/platforms.md` (one investigation pass for the whole app). If a topic is missing
in code, write `Not found in code.` on that page and log it in `open-questions.md`.

| Section | What a PM needs | Expo / React Native | Flutter | Native iOS / Android |
|---------|-----------------|---------------------|---------|----------------------|
| **Surfaces** | Which apps and shells ship (iOS, Android, web wrapper, desktop). | `app.json`, `app.config.*`, `package.json` scripts, `app/` or `src/screens` | `lib/`, `pubspec.yaml` `flutter:` targets | Separate targets or schemes in Xcode / `android/app` |
| **Platform differences** | Same feature, different behavior or UI per OS. | `*.ios.tsx`, `*.android.tsx`, `Platform.OS`, `react-native` platform folders | `dart:io` `Platform`, `Theme.of(context).platform`, per-platform folders | `#if os(iOS)`, product flavors, `res/values-*` |
| **Releases and updates** | Store builds, OTA, channels, who can ship. | `eas.json`, `.github/workflows`, `expo-updates` config in `app.config.*` | Fastlane, Codemagic, `shorebird.yaml`, CI under `.github/` | Xcode archive settings, Play Console tracks, Fastlane `Fastfile` |
| **Versions in the wild** | Min version, force update, version checks. | `expo-updates`, `version` / `runtimeVersion` in config, in-app update modals | `pubspec.yaml` version, package_info, update dialogs in `lib/` | `Info.plist` `CFBundleShortVersionString`, Android `versionCode`, remote config |
| **Permissions** | What the OS may prompt for and when. | `app.config.*` plugins, `expo-*-permissions`, `AndroidManifest.xml` merges | `permission_handler`, `AndroidManifest.xml`, `Info.plist` via Flutter tooling | `Info.plist` usage strings, `AndroidManifest.xml` `<uses-permission>` |
| **Push notifications** | Provider, registration, what gets pushed. | `expo-notifications`, FCM/APNs keys in config, native `google-services.json` | `firebase_messaging`, APNs entitlements in `ios/Runner` | Push capabilities in Xcode, FCM in Gradle, `AppDelegate` handlers |
| **Links into the app** | Schemes, universal links, deep routes. | `scheme`, `associatedDomains` in config, React Navigation linking | `go_router`, `uni_links`, `AndroidManifest` intent filters | URL types in Xcode, `apple-app-site-association`, App Links in manifest |
| **App lifecycle and offline** | Background, offline UX, reconnect. | `AppState`, NetInfo, offline caches in stores, splash in `app/_layout` | `WidgetsBindingObserver`, `connectivity_plus`, local repos | `SceneDelegate` / lifecycle callbacks, Room/Core Data sync flags |
| **Data on the device** | What stays on the phone between sessions. | AsyncStorage, MMKV, SQLite, SecureStore, file dirs in `expo-file-system` | `shared_preferences`, Hive, `sqflite`, `flutter_secure_storage` | Keychain, UserDefaults, SharedPreferences, on-device DB paths |
| **Native code and extensions** | Custom native code, widgets, share sheets. | `modules/`, config plugins, `ios/` and `android/` after prebuild | `android/`, `ios/`, federated plugins under `packages/` | Swift/Kotlin modules, app extensions, Gradle library modules |
| **Device and OS support** | Minimum OS, tablets, excluded devices. | `expo.ios.deploymentTarget`, `expo.android.minSdkVersion`, `supportsTablet` | `ios/Podfile` platform line, `android/app/build.gradle` `minSdk` | Deployment target in Xcode, `minSdkVersion` / `targetSdkVersion` |
| **Store and regional rules** | Store copy limits, IAP regions, geo flags. | Store config docs, `expo-in-app-purchases`, feature flags by country | Store listing in metadata, `intl` / locale gates in code | App Store Connect notes, Play billing country lists, remote flags |

## APIs and platforms

| Signal | What it tells you |
|--------|-------------------|
| `openapi.yaml`, `swagger.json` | Complete list of public operations; best capability inventory |
| `*.graphql`, `schema.graphql` | Types and operations exposed to clients |
| `*.proto` | Service contracts between internal services |
| `routes/`, `controllers/`, `api/` folders | Endpoints grouped by area; folder names often equal capability names |
| `modules/`, `domains/`, `bounded-contexts/` | Business areas; often 1:1 with capability areas |
| `workflows/`, `sagas/`, `jobs/`, `subscribers/` | Multi-step processes, background work, event reactions |
| `migrations/` | History of data changes; recent ones show active product work |
| `feature-flags/`, `flags.ts`, LaunchDarkly/Unleash/Statsig usage | Behavior switches and in-progress features |
| `providers/`, `adapters/`, `integrations/` | Third-party connections |
| `sdk/`, `client/`, `js-sdk/` | What external developers can do |
| `plugins/`, `extensions/`, `widgets/` | Extension points customers build on |
| `.env.example` | Required services and integrations |

## Monorepos

- Workspace config: `package.json` `workspaces`, `pnpm-workspace.yaml`, `turbo.json`, `nx.json`, `lerna.json`.
- Classify each package as **product** (user-facing behavior), **platform** (framework, SDKs,
  shared infra), **tooling** (CLI, lint, build), or **docs/examples**. Map product packages in
  depth, summarize platform packages, list tooling and docs in one table.

## Statuses and rules are the fastest path to behavior

Search for enums and constants to learn real states and limits:

```bash
rg -n "enum \w*Status|Status\s*=\s*\{|status: .*\|" --type ts
rg -n "throw new \w*Error\(|raise \w*Error|ValidationError" <area-folder>
```

Thrown errors with messages are a ready-made list of "what can go wrong".
