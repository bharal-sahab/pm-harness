# Scorecard M1–M8 (run3)

Audit of `.pilots/wikipedia-run3/pm/product/` against `wikipedia-ios` and `apps-android-wikipedia`. Citations in the knowledge base are relative to `.pilots/wikipedia/`.

## M1 Surfaces: Partial (full)

**(1) What the knowledge base says**
- `platforms.md` / **Surfaces**: "The product is two native apps: Wikipedia for iOS and Wikipedia for Android. There is no web shell in these checkouts." iOS production bundle id `org.wikimedia.wikipedia`; Android application id `org.wikipedia`.
- `OVERVIEW.md` / **Platforms and surfaces**: "Mobile: iOS app and Android app." Coverage note: "Skipped as noise: … Wikipedia Stickers".
- `platforms.md` / **Native code and extensions**: iOS targets Wikipedia, Experimental, Alpha; extensions Widgets, Notification Service, Continue Reading widget. Android modules `:app`, `:analytics:testkitchen`, `:baselineprofile`; flavors `extra` vs `fdroid`.
- `platforms.md` / **Platform differences** (Widgets row) and `capabilities.md` / **CAP-settings**: iOS and Android widget lists.
- `how-it-is-built.md` / **The building blocks**: Android flavors `dev`, `prod`, `alpha`, `beta`, `fdroid`, `custom`.

**(4) Facts the code shows that the knowledge base lacks**
- Production Wikipedia embeds four extensions, including Wikipedia Stickers (iMessage sticker pack). Experimental and Alpha embed Widgets, Notification Service, and Continue Reading, and omit Stickers. `wikipedia-ios/Wikipedia.xcodeproj/project.pbxproj:2813`, `wikipedia-ios/Wikipedia.xcodeproj/project.pbxproj:2856`, `wikipedia-ios/Wikipedia Stickers/Info.plist:25`.
- Stickers is a Messages payload provider (`com.apple.message-payload-provider`), display name "Wikipedia Stickers". `wikipedia-ios/Wikipedia Stickers/Info.plist:24`.
- TestFlight apps use distinct bundle ids: Experimental `org.wikimedia.wikipedia.tfalpha`, Alpha `org.wikimedia.wikipedia.tfbeta`; App Store Wikipedia is `org.wikimedia.wikipedia`. `wikipedia-ios/Wikipedia.xcodeproj/project.pbxproj:14081`, `wikipedia-ios/Wikipedia.xcodeproj/project.pbxproj:14667`, `wikipedia-ios/Wikipedia.xcodeproj/project.pbxproj:12188`.
- Android flavor-to-store map: `dev` local (`.dev` suffix, beta APIs); `alpha` CI/QA; `beta` Play Wikipedia Beta; `prod` Play and other third-party stores; `fdroid` F-Droid; `custom` injects a channel name. `apps-android-wikipedia/AGENTS.md:12`, `apps-android-wikipedia/app/build.gradle:124`, `apps-android-wikipedia/app/src/custom/AndroidManifest.xml:7`.
- Prod channel metadata is "Google Play"; F-Droid metadata is "F-Droid" and removes FCM, Google Pay activity, and wallet. `apps-android-wikipedia/app/src/prod/AndroidManifest.xml:7`, `apps-android-wikipedia/app/src/fdroid/AndroidManifest.xml:7`.
- Android home-screen widgets actually registered: Search, Featured page, and Reading challenge (launcher label "Random article"). `apps-android-wikipedia/app/src/main/AndroidManifest.xml:418`, `apps-android-wikipedia/app/src/main/AndroidManifest.xml:446`.

**(5) Wrong statements**
- `platforms.md` / **Surfaces**: cites `wikipedia-ios/Wikipedia.xcodeproj/project.pbxproj:12182` for bundle id `org.wikimedia.wikipedia`. Line 12182 is `INFOPLIST_FILE`; the bundle id is line 12188.
- `platforms.md` / **Platform differences** and `capabilities.md` / **CAP-settings**: "Android widgets: Search, Featured article, Reading challenge, Random article" citing `WidgetTypes.kt:3`. The enum includes `RANDOM_ARTICLE`, but the manifest registers three widget receivers; the reading-challenge receiver uses the "Random article" label. `apps-android-wikipedia/app/src/main/AndroidManifest.xml:418`.
- `OVERVIEW.md` / **Coverage and confidence**: treating Wikipedia Stickers as noise skips a shipping iOS surface on the production target. `wikipedia-ios/Wikipedia.xcodeproj/project.pbxproj:2816`.

## M2 Platform differences: Partial (full)

**(1) What the knowledge base says**
- `platforms.md` / **Platform differences**: table of tabs, Places, Search, article tabs, donations, push, widgets, games, read aloud, Year in Review, Discover, Comic, themes, each with iOS and Android citations.
- `capabilities.md`: per-capability **Platform differences** (onboarding, home, search, article tabs, Places, saved, history, editing, suggested edits, talk, watchlist, account, notifications, donations, activity, games, Year in Review, settings, offline, Discover).
- `domain-glossary.md` / **Easily confused**: Places tab vs Places screen; Search tab.

**(4) Facts the code shows that the knowledge base lacks**
- iOS registers for remote notifications at launch; Android creates notification channels at app start and polls unless FCM is subscribed. `wikipedia-ios/Wikipedia/Code/AppDelegate.swift:44`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/WikipediaApp.kt:167`.
- iOS Places is a root tab; Android Places is `PlacesActivity` with no VIEW intent-filter, opened in-app or from a home-screen shortcut. `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:16`, `apps-android-wikipedia/app/src/main/AndroidManifest.xml:350`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/appshortcuts/AppShortcuts.kt:25`.
- iOS restore-on-resume is skipped when "open app on Search tab" is on; Android has no equivalent 24-hour Home reset in the files cited for lifecycle. `wikipedia-ios/Wikipedia/Code/AppDelegate.swift:132`, `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:1457`.
- Android saved-page download can wait for Wi-Fi (`isDownloadOnlyOverWiFiEnabled`); iOS saved downloads are rate-limited to 12 articles per minute. `apps-android-wikipedia/app/src/main/java/org/wikipedia/savedpages/SavedPageSyncService.kt:56`, `wikipedia-ios/Wikipedia/Code/SavedArticlesFetcher.swift:62`.
- iOS Experimental plist includes camera and microphone strings for "Opt-in user testing"; production and Alpha plists do not. `wikipedia-ios/Wikipedia/Experimental-Info.plist:80`.
- Android Search can receive shared or selected text (`SEND` / `PROCESS_TEXT`); iOS Search is a tab plus URL schemes. `apps-android-wikipedia/app/src/main/AndroidManifest.xml:208`.

**(5) Wrong statements**
- `platforms.md` / **Platform differences** Widgets row: Android "Random article" as a fourth installed widget is not what the manifest registers (see M1).
- `platforms.md` / **Platform differences** Themes: cites `wikipedia-ios/WMF Framework/Theme.swift:832`, which is `public enum Identifier`; the four reader themes are cases at 833–836. `capabilities.md` cites 833, which is closer.

## M3 Release model: Partial (full)

**(1) What the knowledge base says**
- `platforms.md` / **Releases and updates**: "Native apps ship through stores. There is no over-the-air update of the app binary." iOS: GitHub Actions V2, Fastlane/Xcode Cloud, Alpha/Beta/App Store, `V2 Deploy Beta` from a release-candidate branch, `V2 Submit App Store` submits a TestFlight build, plist version placeholder `0.0.0`. Android: Fastlane `deploy` builds `assembleRelease` and uploads to Play; flavors listed; Alpha `AlphaUpdateChecker`; F-Droid without closed-source extras.
- `how-it-is-built.md`: F-Droid drops Google Pay and FCM.
- `open-questions.md` #6: general force-update.

**(4) Facts the code shows that the knowledge base lacks**
- iOS V2 workflows: Design Review → Experimental TestFlight (`exp/`); Alpha → Alpha TestFlight (`alphas/`, every merge to `main`); Beta → production TestFlight (`betas/`). `wikipedia-ios/docs/ci.md:40`.
- Alpha default builder is Xcode Cloud unless `ALPHA_BUILDER=github`. `wikipedia-ios/docs/ci.md:62`.
- `V2 Submit App Store` does not build; it submits an existing TestFlight version/build. `wikipedia-ios/.github/workflows/v2_submit_appstore.yml:2`, `wikipedia-ios/docs/ci.md:137`.
- Android GitHub Actions on `main` builds, signs, and publishes the alpha APK to the GitHub release tagged `latest`. `apps-android-wikipedia/.github/workflows/android.yml:7`, `apps-android-wikipedia/.github/workflows/android.yml:51`.
- Android Fastlane `deploy` has no track, flavor, or AAB step in the checked-in Fastfile; Play tracks (internal/open/production) are not defined in this checkout. `apps-android-wikipedia/fastlane/Fastfile:24`.
- Who can ship is only implied by workflow_dispatch and signing secrets; the knowledge base never names the release role. iOS submit is manual dispatch. `wikipedia-ios/.github/workflows/v2_submit_appstore.yml:8`.

**(5) Wrong statements**
- None that contradict the store-only / TestFlight / F-Droid / Fastlane claims. The Android Fastlane citation `fastlane/Fastfile:25` is the `lane :deploy` line and supports the upload claim.

## M4 Versions in the wild: Partial (full)

**(1) What the knowledge base says**
- `platforms.md` / **Versions in the wild**: iOS checked-in marketing version `0.0.0` and build `0`; CI stamps real values; Year in Review on App Store builds requires `yirMinAppVersion`; "No general force-update dialog was found". Android `versionCode` 50626; `versionName` is `{versionCode}-{label}-{yyyy-MM-dd}`; Year in Review requires `yirMinAppVersion` against `VERSION_CODE`; no general force-update dialog.
- `platforms.md` / **Releases and updates**: Android Alpha builds can check for updates with `AlphaUpdateChecker`.
- `open-questions.md` #6.

**(4) Facts the code shows that the knowledge base lacks**
- iOS CI sets `CFBundleShortVersionString` to a UTC date `YYYY.MM.DD` on the app and extension plists, including Stickers. `wikipedia-ios/ci_scripts/ci_pre_xcodebuild.sh:15`.
- iOS Year in Review min-version check uses `CFBundleVersion` (build number) and applies only when the bundle id is `org.wikimedia.wikipedia`. Alpha, Experimental, and local builds skip the gate. Missing `yirMinAppVersion` hides Year in Review on App Store builds (`Int.max`). `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Year In Review/WMFYearInReviewDataController.swift:67`, `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Year In Review/WMFYearInReviewDataController.swift:78`.
- Android Year in Review also hides when OpenGL ES 3.0 is missing, country is in `hideCountryCodes`, or the date is outside the window; missing `yirMinAppVersion` uses `Int.MAX_VALUE`. `apps-android-wikipedia/app/src/main/java/org/wikipedia/yearinreview/data/YearInReviewAvailability.kt:20`.
- Android Alpha update check compares a GitHub `rev-hash.txt` once a day and, if notifications are allowed, posts a notification that opens the latest alpha APK URL. `apps-android-wikipedia/app/src/main/java/org/wikipedia/alphaupdater/AlphaUpdateChecker.kt:26`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/alphaupdater/AlphaUpdateChecker.kt:73`.
- Android `dev` / `alpha` / `beta` application ids are suffixed (`.dev`, `.alpha`, `.beta`); `prod` and `fdroid` keep `org.wikipedia`. `apps-android-wikipedia/app/build.gradle:127`.
- Remote config refresh is version-aware: iOS every 3 hours or app-version change; Android every 6 hours or `VERSION_CODE` change. `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:25`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/RemoteConfigRefreshTask.kt:17`.

**(5) Wrong statements**
- `platforms.md` / **Versions in the wild**: cites `apps-android-wikipedia/app/build.gradle:19` for `versionCode` 50626. Line 19 starts `computeVersionName`; `versionCode 50626` is line 47.

## M5 Permissions: Partial (thin)

**(1) What the knowledge base says**
- `platforms.md` / **Permissions**: iOS production plist location and photo library add/read; no camera or microphone on production plist; Places asks for location the first time it appears. Android: internet, network state, notifications, wake lock, optional coarse/fine location; Places runtime request; deny copy; after login Android may request `POST_NOTIFICATIONS`.
- `capabilities.md` / **CAP-places** and **CAP-notifications**: same location and notification-deny outcomes.
- `journeys/log-in-or-create-account.md`: after login, Android may request notification permission.

**(4) Facts the code shows that the knowledge base lacks**
- Android also declares `WRITE_EXTERNAL_STORAGE` (max SDK 28), account permissions (max SDK 22), `VIBRATE`, and `RECEIVE_BOOT_COMPLETED`. `apps-android-wikipedia/app/src/main/AndroidManifest.xml:15`, `apps-android-wikipedia/app/src/main/AndroidManifest.xml:33`.
- Android image download on API 28 and below asks for storage; deny shows "Permission to write to storage on your device is required for saving images." `apps-android-wikipedia/app/src/main/java/org/wikipedia/main/MainFragment.kt:123`, `apps-android-wikipedia/app/src/main/res/values/strings.xml:393`.
- iOS notification permission is requested with alert, sound, and badge when status is not determined; denied returns not allowed. Launch also calls `registerForRemoteNotifications`. `wikipedia-ios/Wikipedia/Code/WMFNotificationsController.m:70`, `wikipedia-ios/Wikipedia/Code/WMFNotificationsController.m:136`, `wikipedia-ios/Wikipedia/Code/AppDelegate.swift:44`.
- iOS location uses when-in-use authorization. If Places already prompted and location is still off, later taps can open system Settings. `wikipedia-ios/WMF Framework/LocationManager.swift:139`, `wikipedia-ios/Wikipedia/Code/PlacesViewController.swift:1354`.
- Android `POST_NOTIFICATIONS` is requested from `BaseActivity.onStart` when the OS is 13+, onboarding is done, the user is logged in, permission is missing, and at least an hour has passed since the last request. Deny: `showNotification` returns false and the notification is not posted. `apps-android-wikipedia/app/src/main/java/org/wikipedia/activity/BaseActivity.kt:259`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/notifications/NotificationPresenter.kt:51`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/notifications/NotificationPresenter.kt:132`.
- Android Places also asks when the reader taps the current-location button, not only on first map open. `apps-android-wikipedia/app/src/main/java/org/wikipedia/places/PlacesFragment.kt:253`.

**(5) Wrong statements**
- `platforms.md` / **Permissions** Android list: "Manifest requests internet, network state, notifications, wake lock, and optional coarse/fine location" omits storage, accounts, vibrate, and boot. The cited manifest lines include those extra permissions. `apps-android-wikipedia/app/src/main/AndroidManifest.xml:15`.
- `capabilities.md` / **CAP-notifications**: "Notification permission denied | Notifications are not shown" citing `NotificationPresenter.kt:57` is the request path; the deny-to-hide path is `showNotification` at line 132.

## M6 Push notifications: Partial (full)

**(1) What the knowledge base says**
- `platforms.md` / **Push notifications**: iOS APNs via `aps-environment`; notification service extension rewrites payloads; fallback body "New activity on Wikipedia". Android Play/dev/beta/alpha use FCM; F-Droid stubs push (`isUsingPush` false) and relies on polling; logged-in users can receive inbox notifications.
- `capabilities.md` / **CAP-notifications**: same wiring; deny means notifications are not shown; Android notifications experiments remote flag.
- `integrations.md`: APNs and FCM rows.

**(4) Facts the code shows that the knowledge base lacks**
- iOS Echo subscribe uses the APNs device token after registration; unsubscribe runs on the same controller. `wikipedia-ios/Wikipedia/Code/WMFNotificationsController.m:106`.
- iOS tap: Echo thread opens Notifications Center; local `dailyTopRead` goes through `LocalNotificationCoordinator`. Foreground Echo pushes refresh the inbox and show banner/list. `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:1946`, `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:1969`, `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Local Notifications/WMFLocalNotificationModels.swift:5`.
- iOS NSE treats payload body as an Echo model version, fetches unread notifications, and can bundle talk-page content; otherwise it uses the fallback body. `wikipedia-ios/NotificationServiceExtension/NotificationService.swift:31`.
- Android FCM `checkEchoV1` only schedules a poll; the service comment says a notification payload is not how they use FCM. Token is stored and subscribed only when logged in. `apps-android-wikipedia/app/src/extra/java/org/wikipedia/push/WikipediaFirebaseMessagingService.kt:28`, `apps-android-wikipedia/app/src/extra/java/org/wikipedia/push/WikipediaFirebaseMessagingService.kt:67`.
- Android channels are created at app start from `NotificationCategory` (system, talk, thanks, revert, mention, games, weekly most read, sync, alpha checker, and others), in two groups. `apps-android-wikipedia/app/src/main/java/org/wikipedia/notifications/NotificationCategory.kt:26`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/WikipediaApp.kt:167`.
- If FCM is active, the poll alarm skips the Echo poll; F-Droid `isUsingPush` is always false so polling continues. Poll also restarts after boot. `apps-android-wikipedia/app/src/main/java/org/wikipedia/notifications/NotificationPollBroadcastReceiver.kt:56`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/notifications/NotificationPollBroadcastReceiver.kt:81`.

**(5) Wrong statements**
- None that contradict APNs / NSE fallback / FCM vs F-Droid stub. The knowledge base under-describes tap handling, channels, and that Android FCM is a poll trigger rather than a displayed payload.

## M7 Deep links: Partial (thin)

**(1) What the knowledge base says**
- `platforms.md` / **Links into the app**: iOS schemes `wikipedia` and `wikipedia-official`; associated domains `applinks:*.wikipedia.org`; docs list article, explore, history, places, and saved URLs. Android App Links with `autoVerify` for `http`/`https` `*.wikipedia.org` `/wiki/` paths, plus `wikipedia://*.wikipedia.org`; these open `PageActivity`.
- `integrations.md` / **Public interfaces**: same schemes and App Links.
- `journeys/find-and-read-article.md`: reader can open a link.

**(4) Facts the code shows that the knowledge base lacks**
- iOS entitlements also include `applinks:wikipedia.org`, `webcredentials`, `activitycontinuation`, and beta wiki hosts. `wikipedia-ios/Wikipedia/Wikipedia.entitlements:8`.
- iOS handles both `wikipedia` and `wikipedia-official`, and routes hosts including `content`, `explore`/`home`, `places`, `saved`, `activity`, search, settings, and article links. `wikipedia-ios/Wikipedia/Code/NSUserActivity+WMFExtensions.m:115`, `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:1297`.
- iOS `docs/url_schemes.md` also documents `wikipedia://content/...`, which the platforms page omits. `wikipedia-ios/docs/url_schemes.md:9`.
- Android App Links also match `/zh.*` and `/sr.*` path patterns, not only `/wiki/`. `apps-android-wikipedia/app/src/main/AndroidManifest.xml:126`.
- Android `SearchActivity` is exported for shared/selected text; home-screen shortcuts open Search, continue reading, random, and Places. `apps-android-wikipedia/app/src/main/AndroidManifest.xml:207`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/appshortcuts/AppShortcuts.kt:29`.
- iOS cold start handles universal links, custom URLs, and home-screen shortcuts in `SceneDelegate`. `wikipedia-ios/Wikipedia/Code/SceneDelegate.swift:62`.

**(5) Wrong statements**
- `platforms.md` / **Links into the app**: "Docs list article, explore, history, places, and saved URLs" is incomplete; the same doc lists Content URLs. `wikipedia-ios/docs/url_schemes.md:9`.
- `platforms.md` / **Links into the app**: Android "App Links … `/wiki/` paths" omits the zh/sr path patterns on the same intent filter. `apps-android-wikipedia/app/src/main/AndroidManifest.xml:126`.
- `platforms.md` / **Links into the app**: "Associated domains include `applinks:*.wikipedia.org`" is true but omits `applinks:wikipedia.org`. `wikipedia-ios/Wikipedia/Wikipedia.entitlements:12`.

## M8 Offline and lifecycle: Partial (full)

**(1) What the knowledge base says**
- `platforms.md` / **App lifecycle and offline**: iOS after 24 hours away launch shows Home; background modes fetch and processing; saved articles download at most 12 per minute; article cache `isCached`. Android saved pages download in `SavedPageSyncService`; offline files are `OfflineObject`; HTTP from `OfflineCacheInterceptor`; reading-list sync runs as a worker when the account allows it.
- `capabilities.md` / **CAP-offline**: same download/cache facts; Medium confidence; Android download while offline "likely" waits.
- `journeys/save-and-sync-reading-list.md`: saved pages can be downloaded; Android wake lock while syncing.
- `journeys/find-and-read-article.md`: after 24 hours away, iOS shows Home.

**(4) Facts the code shows that the knowledge base lacks**
- iOS Home-on-launch after 24 hours is skipped if "open app on Search tab" is on. Otherwise resume can restore the last article. `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:1457`, `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:1125`.
- iOS background: entering background schedules app refresh and a database housekeeper; refresh can run feed/reading-list fetch and, if enabled, daily top-read local notifications. `wikipedia-ios/Wikipedia/Code/SceneDelegate.swift:107`, `wikipedia-ios/Wikipedia/Code/AppDelegate.swift:136`.
- Android `SavedPageSyncService` is a WorkManager `CoroutineWorker`. Downloads of non-forced pages require the download preference and, if set, Wi-Fi. Offline/timeout/network errors are retried; other errors mark the page done. `apps-android-wikipedia/app/src/main/java/org/wikipedia/savedpages/SavedPageSyncService.kt:46`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/savedpages/SavedPageSyncService.kt:56`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/savedpages/SavedPageSyncService.kt:137`.
- Android `OfflineCacheInterceptor` tries the network first, writes successful cacheable responses, and on `IOException` serves a stored `OfflineObject` when lang/title headers allow. `apps-android-wikipedia/app/src/main/java/org/wikipedia/dataclient/okhttp/OfflineCacheInterceptor.kt:47`.
- Android reading-list sync skips when remote config disables sync, the user is logged out, the account is temporary, or sync is off. `apps-android-wikipedia/app/src/main/java/org/wikipedia/readinglist/sync/ReadingListSyncAdapter.kt:46`.
- iOS saved-article fetcher also backs off when the server is busy (default 60s, max 15 minutes). `wikipedia-ios/Wikipedia/Code/SavedArticlesFetcher.swift:65`.

**(5) Wrong statements**
- `capabilities.md` / **CAP-offline**: "Android has an offline cache interceptor for HTTP" is true; "Download waits / skips until network returns (likely)" is now confirmed: transient network errors do not mark the page saved, so it can retry. `apps-android-wikipedia/app/src/main/java/org/wikipedia/savedpages/SavedPageSyncService.kt:137`.
- `platforms.md` / **App lifecycle and offline**: "After 24 hours away, launch shows Home" omits the Search-tab launch preference. `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:1458`.

## Citation spot-check (`platforms.md`)

| # | Section | Citation | Sentence claim | Result |
|---|---------|----------|----------------|--------|
| 1 | Surfaces | `wikipedia-ios/Wikipedia.xcodeproj/project.pbxproj:12182` | Production bundle id `org.wikimedia.wikipedia` | **off-by-6** (line 12182 is `INFOPLIST_FILE`; bundle id is 12188) |
| 2 | Platform differences | `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:15` | Bottom tabs start with Home (`main`) | **supported** |
| 3 | Platform differences | `apps-android-wikipedia/app/src/main/java/org/wikipedia/navtab/NavTab.kt:12` | Android tabs Home, Saved, Search, Activity, More | **supported** |
| 4 | Platform differences | `wikipedia-ios/Widgets/Extension/Widgets.swift:8` | Production widgets Picture of the Day, Random, On this day, Top read, Featured article; Search DEBUG only | **off-by-1** (line 8 is `@WidgetBundleBuilder`; widgets start at line 9) |
| 5 | Releases and updates | `wikipedia-ios/docs/ci.md:118` | `V2 Deploy Beta` builds from a release-candidate branch named with the ship date | **supported** |
| 6 | Versions in the wild | `apps-android-wikipedia/app/build.gradle:19` | `versionCode` 50626 | **unsupported** (line 19 is `computeVersionName`; `versionCode` is line 47) |
| 7 | Permissions | `wikipedia-ios/Wikipedia/Wikipedia-Info.plist:80` | Location usage "Get article recommendations based on your location" | **supported** |
| 8 | Push notifications | `wikipedia-ios/NotificationServiceExtension/NotificationService.swift:19` | Fallback body "New activity on Wikipedia" | **supported** |

Spot-check summary: 5 supported, 2 off-by-N, 1 unsupported.

# Scorecard: M9–M15 and P1 (run3)

Audit of `wikipedia-run3/pm/product/` against `wikipedia-ios` and `apps-android-wikipedia`. Citations in the knowledge base are relative to `.pilots/wikipedia/`. Ratings: Covered, Partial (full / thin / mention only), Missing.

## M9 Device storage: Partial (thin)

**(1) What the knowledge base says**
- `platforms.md` / **Data on the device**: “iOS: Core Data (WMFData 10, Wikipedia 8, RemoteNotifications 3, Cache 2), Keychain credentials, UserDefaults, app-group container for widgets. Logout warns that local notifications and messages will be deleted and may ask to keep synced saved articles.” “Android: Room `wikipedia.db` version 35, preferences, offline files. Logout removes the account, clears cookies, deletes local notifications, and turns reading-list sync off.”
- `data-model.md` / **Where the data lives**: same stores, plus “Logout on Android clears the account, cookies, and local notifications.”
- `open-questions.md` #4 leaves Android post-logout reading-list retention unanswered.

**(4) Facts the code shows that the knowledge base lacks**
- iOS logout reset keeps local reading lists: `setSyncEnabled:NO shouldDeleteLocalLists:NO` (`wikipedia-ios/Wikipedia/Code/MWKDataStore.m:1062`). The keep/delete prompt is the path that can delete local lists (`wikipedia-ios/Wikipedia/Code/UIViewController+Extensions.swift:248`, `:270`).
- Android logout does not delete reading lists, history, or offline files. It removes the AccountManager account, cookies, and notification rows (`apps-android-wikipedia/app/src/main/java/org/wikipedia/WikipediaApp.kt:260`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/auth/AccountUtil.kt:82`).
- Android backup is on and includes only `wikipedia.db` (`apps-android-wikipedia/app/src/main/AndroidManifest.xml:65`, `apps-android-wikipedia/app/src/main/res/xml/full_backup_rules.xml:3`).
- iOS Keychain items use `kSecAttrAccessibleAfterFirstUnlock` (`wikipedia-ios/Wikipedia/Code/WMFKeychainCredentials.swift:130`). Cache and Event Platform stores are excluded from backup (`wikipedia-ios/WMF Framework/CacheController.swift:27`, `wikipedia-ios/WMF Framework/Event Platform/StorageManager.swift:17`).
- iOS logout also wipes the Remote Notifications Core Data store (`wikipedia-ios/WMF Framework/Remote Notifications/RemoteNotificationsController.swift:110`). iOS login credentials are cleared from the Keychain on reset (`wikipedia-ios/Wikipedia/Code/WMFAuthenticationManager.swift:713`).

**(5) Wrong statements**
- `data-model.md` Article and History cite `wikipedia-ios/Wikipedia/Code/ArticleData.xcdatamodeld/ArticleData 2.xcdatamodel/contents` as current iOS page/history storage. The current-version plist is empty (`wikipedia-ios/Wikipedia/Code/ArticleData.xcdatamodeld/.xccurrentversion:5`), and the Xcode project does not reference `ArticleData`. Live stores are WMFData 10 (`wikipedia-ios/WMFData/Sources/WMFData/Resources/WMFData.xcdatamodeld/.xccurrentversion:6`) and Wikipedia 8 (`wikipedia-ios/WMF Framework/Wikipedia.xcdatamodeld/.xccurrentversion:6`). History page views live on `CDPageView` (`wikipedia-ios/WMFData/Sources/WMFData/Resources/WMFData.xcdatamodeld/WMFData 10.xcdatamodel/contents:96`).

## M10 Native code and extensions: Partial (thin)

**(1) What the knowledge base says**
- `platforms.md` / **Native code and extensions**: “iOS: App targets Wikipedia, Experimental, Alpha. Extensions include Widgets, Notification Service, and Continue Reading widget. Local packages: WMFData, WMFComponents; legacy WMF Framework.” “Android: Gradle modules `:app`, `:analytics:testkitchen`, `:baselineprofile`. Widgets are in the app module. Flavor source sets `extra` vs `fdroid` swap Google services.”
- `how-it-is-built.md` / **The building blocks** maps WMFData, WMFComponents, WMF Framework, and Android `app` folders to product work.
- `OVERVIEW.md` skips “Wikipedia Stickers” and “Test Kitchen internals” as noise.

**(4) Facts the code shows that the knowledge base lacks**
- iOS also ships WMFTestKitchen and WMFLocalizations packages (`wikipedia-ios/WMFTestKitchen/Package.swift:7`, `wikipedia-ios/WMFLocalizations/Package.swift:7`). WMFData depends on WMFTestKitchen (`wikipedia-ios/WMFData/Package.swift:20`).
- Production Wikipedia embeds Widgets, Notification Service, Continue Reading, and Stickers (`wikipedia-ios/Wikipedia.xcodeproj/project.pbxproj:2813`). Stickers is a Messages sticker pack (`wikipedia-ios/Wikipedia.xcodeproj/project.pbxproj:8305`).
- WMFData data controllers own tabs, Discover, games, Year in Review, donation reminders, and semantic search (`wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Article Tabs/WMFArticleTabsDataController.swift:1`, `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Discover/WMFDiscoverDataController.swift:6`).
- WMFComponents holds the modern screens for those features (`wikipedia-ios/WMFComponents/Package.swift:6`).
- Android Test Kitchen is a real library (`apps-android-wikipedia/analytics/testkitchen/src/main/java/org/wikimedia/testkitchen/TestKitchenClient.kt:1`). The app fetches experiments and instruments (`apps-android-wikipedia/app/src/main/java/org/wikipedia/dataclient/Service.kt:266`).

**(5) Wrong statements**
- None that contradict the listed targets and modules. The section is incomplete: Stickers, WMFTestKitchen, and WMFLocalizations are omitted.

## M11 Client-server boundary: Partial (thin)

**(1) What the knowledge base says**
- `how-it-is-built.md` / **The big picture**: “Each app talks to Wikipedia and Wikimedia APIs for articles, search, login, edits, and sync.”
- `integrations.md` / **Third-party services** lists MediaWiki APIs and Page Content Service as required.
- `open-questions.md` sends iOS password minimum (#2), iOS temp-account sync (#3), Android lists after logout (#4), and force-update (#6) to engineering. Several of those answers are already in the apps.

**(4) Facts the code shows that the knowledge base lacks**
- Apps decide local UI, storage, and experiment buckets. Servers return login, captcha, abuse-filter, and reading-list limit errors (`wikipedia-ios/WMF Framework/ReadingListsAPIController.swift:13`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/dataclient/Service.kt:353`).
- Remote feature switches come from REST `feed/configuration` (`wikipedia-ios/WMFData/Sources/WMFData/Extensions/URL+API.swift:129`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/dataclient/RestService.kt:232`).
- Reading-list 100 / 5000 defaults can be overwritten from server config on iOS (`wikipedia-ios/Wikipedia/Code/ReadingListsController.swift:858`). Android hard-codes the same defaults (`apps-android-wikipedia/app/src/main/java/org/wikipedia/Constants.kt:44`) and also models wiki `readinglists-config` (`apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/SiteInfo.kt:9`).
- Payments go to Wikimedia payments APIs, not store billing (`apps-android-wikipedia/app/src/extra/java/org/wikipedia/donate/GooglePayComponent.kt:23`, `wikipedia-ios/Wikipedia/Code/DonateCoordinator.swift:8`).
- iOS create-account client checks empty fields and matching passwords only (`wikipedia-ios/Wikipedia/Code/WMFAccountCreationViewController.swift:445`). Android also enforces 8 characters locally (`apps-android-wikipedia/app/src/main/java/org/wikipedia/createaccount/CreateAccountActivity.kt:425`).
- iOS reading-list sync requires a permanent account (`wikipedia-ios/Wikipedia/Code/SettingsCoordinator.swift:876`). Android skips sync for temporary accounts (`apps-android-wikipedia/app/src/main/java/org/wikipedia/readinglist/sync/ReadingListSyncAdapter.kt:46`).

**(5) Wrong statements**
- `open-questions.md` #2 asks whether iOS enforces an 8-character password minimum, and the “where we looked” note already records that the iOS client has no 8-character check. The remaining unknown is server policy, which the apps cannot answer. That row is still listed as open after the client half was traced.
- `open-questions.md` #3 asks whether iOS skips reading-list sync for temporary accounts. Settings sync requires `authStateIsPermanent` (`wikipedia-ios/Wikipedia/Code/SettingsCoordinator.swift:876`).
- `open-questions.md` #4 asks what Android keeps of local reading lists after logout. Logout removes the account and turns sync off; it does not call reading-list deletion (`apps-android-wikipedia/app/src/main/java/org/wikipedia/WikipediaApp.kt:260`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/LogoutPreference.kt:63`).

## M12 Compliance and store rules: Partial (thin)

**(1) What the knowledge base says**
- `platforms.md` / **Store and regional rules**: iOS privacy manifest, Apple Pay merchant IDs, Year in Review and donate hide-by-country. Android store listing under `fastlane/metadata/android/`, F-Droid without closed-source packages, donation reminder country `NL`, Year in Review country hide.
- `journeys/donate.md` / **Business rules**: Apple Pay prompt, F-Droid Google Pay unavailable, Android reminder NL / max 2 / until 2026-11-09.

**(4) Facts the code shows that the knowledge base lacks**
- Neither app uses StoreKit or Play Billing. Donations are Apple Pay / Google Pay / web (`wikipedia-ios/Wikipedia/Wikipedia.entitlements:18`, `apps-android-wikipedia/app/src/extra/java/org/wikipedia/donate/GooglePayComponent.kt:21`). No `StoreKit` or `BillingClient` matches in product code.
- iOS declares `ITSAppUsesNonExemptEncryption` false (`wikipedia-ios/Wikipedia/Wikipedia-Info.plist:70`).
- iOS donation reminder is campaign `US_2026_11`, gated by `iosv1.donationReminderExperimentEnabled`, with reminders through 2027-02-16 (`wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Donor Experience/WMFDonationReminderDataController.swift:100`, `:111`, `:459`).
- Android reminder is NL-only, max 2 prompts, through 2026-11-09 (`apps-android-wikipedia/app/src/main/java/org/wikipedia/donate/donationreminder/DonationReminderHelper.kt:18`).
- Year in Review hide lists are server-sent `hideCountryCodes` and `hideDonateCountryCodes` on both apps (`wikipedia-ios/WMFData/Sources/WMFData/Models/Developer Settings/WMFFeatureConfigResponse.swift:41`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/RemoteConfig.kt:121`).

**(5) Wrong statements**
- `platforms.md` Store and regional rules and `journeys/donate.md` treat Android NL as the donation-reminder rule for the product. iOS uses a different campaign, remote flag, and end dates (`wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Donor Experience/WMFDonationReminderDataController.swift:100`).
- `open-questions.md` #5 asks which countries see the iOS reminder by default. The iOS code keys the experiment to campaign `US_2026_11` and a remote enable flag, not a country list.

## M13 Accessibility and localization: Partial (thin)

**(1) What the knowledge base says**
- `capabilities.md` / **CAP-onboarding**: iOS onboarding language steps; Android needs two languages to unlock translation; variants in `wikipedia-language-variants.json`.
- `data-model.md` / **Language**: “language code, optional variant”; iOS cites variants JSON and `docs/languages.md`.
- No dedicated accessibility or translation-workflow section. `OVERVIEW.md` skips “generated localizations” as noise.

**(4) Facts the code shows that the knowledge base lacks**
- iOS strings ship in 112 `Localizable.strings` locales under WMFLocalizations (`wikipedia-ios/WMFLocalizations/Sources/WMFNativeLocalizations/Resources/en.lproj/Localizable.strings`). Android has 161 `values-*` string folders including `values-qq` comments.
- iOS translation workflow is Translatewiki: extract, volunteer translate, `twn` PR, `scripts/sync_localizations.sh` (`wikipedia-ios/docs/localization.md:138`). Android CI runs `scripts/missing-qq.py` (`apps-android-wikipedia/.github/workflows/android.yml:18`).
- Language variants are manual: `wikipedia-language-variants.json` and `MediaWikiAcceptLanguageMapping.json` (`wikipedia-ios/docs/languages.md:6`).
- iOS Dynamic Type flows through `WMFFont` (`wikipedia-ios/WMFComponents/Sources/WMFComponents/Style/WMFFont.swift:65`). Android uses `textSizeMultiplier` (`apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/Prefs.kt:153`).
- VoiceOver labels exist on Year in Review (`wikipedia-ios/Wikipedia/Code/YearInReviewSlideViewModelFactory.swift:82`). Android exposes TalkBack via AccessibilityManager (`apps-android-wikipedia/app/src/main/java/org/wikipedia/util/DeviceUtil.kt:120`) and `supportsRtl` (`apps-android-wikipedia/app/src/main/AndroidManifest.xml:68`).

**(5) Wrong statements**
- `capabilities.md` CAP-games says “Android gates by language list” as the platform difference. iOS also gates Which Came First to the same nine language codes (`wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Games/WMFGamesDataController.swift:264`, `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Home/WMFHomeDataController.swift:348`).

## M14 Flags, experiments, analytics: Partial (full)

**(1) What the knowledge base says**
- `integrations.md` / **Feature flags and configuration**: visual editor, semantic search, Discover, reading-list sync disable, `yirv3`, `yirMinAppVersion`, read-aloud, donation reminder, refresh intervals.
- `how-it-is-built.md` names remote config, Event Platform, and Test Kitchen.
- `OVERVIEW.md` skips “Test Kitchen internals except where the apps already call Test Kitchen.”

**(4) Facts the code shows that the knowledge base lacks**
- Both apps fetch the same REST configuration document (`wikipedia-ios/WMFData/Sources/WMFData/Extensions/URL+API.swift:129`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/RemoteConfigRefreshTask.kt:22`). Last fetched config does not expire (`wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Developer Settings/WMFDeveloperSettingsDataController.swift:525`).
- Developer settings can force experiments and unreleased features (Comic, Discover, YiR, donation reminder) (`wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Developer Settings/WMFDeveloperSettingsDataController.swift:416`, `:461`). Android unlocks developer settings from About (`apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/AboutActivity.kt:266`).
- Android A/B tests include interleaved search, read-aloud, donation reminder, notifications, and YiR end screen (`apps-android-wikipedia/app/src/main/java/org/wikipedia/search/interleave/InterleaveSearchAbTest.kt:16`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/yearinreview/data/YearInReviewEndScreenABTest.kt:7`).
- Test Kitchen fetches experiments and instruments from the API (`apps-android-wikipedia/app/src/main/java/org/wikipedia/dataclient/Service.kt:266`). iOS uses `TestKitchenAdapter` (`wikipedia-ios/WMF Framework/TestKitchenAdapter.swift:8`).
- Event Platform still samples streams when sending (`wikipedia-ios/WMF Framework/Event Platform/EventPlatformClient.swift:67`).

**(5) Wrong statements**
- `integrations.md` names the iOS interleaved flag `iosv1.semanticSearchInterleaved`. The remote JSON key is `semanticSearchv3` (`wikipedia-ios/WMFData/Sources/WMFData/Models/Developer Settings/WMFFeatureConfigResponse.swift:261`). The iOS developer-settings comment still says the interleaved kill switch is a local flag pending a remote key (`wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Developer Settings/WMFDeveloperSettingsDataController.swift:355`).

## M15 Device support: Partial (full)

**(1) What the knowledge base says**
- `platforms.md` / **Device and OS support**: “iOS: Production Wikipedia target deployment is iOS 17.6. `TARGETED_DEVICE_FAMILY` is `1,2` (iPhone and iPad). Some other configs, including a UITests macOS-related config, still show 16.6.” “Android: `minSdk` 24, `targetSdk` 37. Tablet dimens exist under `values-sw600dp`.”

**(4) Facts the code shows that the knowledge base lacks**
- iPhone orientations are portrait and landscape; iPad also allows upside-down (`wikipedia-ios/Wikipedia/Wikipedia-Info.plist:144`). `UIRequiresFullScreen` is false, so iPad multitasking is allowed (`wikipedia-ios/Wikipedia/Wikipedia-Info.plist:140`).
- iPad layout uses regular horizontal size class (`wikipedia-ios/Wikipedia/Code/PlacesViewController.swift:982`, `wikipedia-ios/Wikipedia/Code/SettingsTabViewController.swift:194`).
- WMFData, WMFComponents, and WMFTestKitchen require iOS 17 (`wikipedia-ios/WMFData/Package.swift:8`). WMFLocalizations still lists iOS 16 (`wikipedia-ios/WMFLocalizations/Package.swift:9`).
- Android Year in Review requires OpenGL ES 3.0 (`apps-android-wikipedia/app/src/main/java/org/wikipedia/yearinreview/data/YearInReviewAvailability.kt:20`). Some activities lock portrait (`apps-android-wikipedia/app/src/main/AndroidManifest.xml:179`).
- Android tablet resources exist at `values-sw600dp` (`apps-android-wikipedia/app/src/main/res/values-sw600dp/dimens.xml:4`). Baseline profile minSdk is 28 (`apps-android-wikipedia/baselineprofile/build.gradle.kts:19`).

**(5) Wrong statements**
- None on the stated minimums. `platforms.md` correctly reports iOS 17.6 and Android minSdk 24 / targetSdk 37. The UITests 16.6 configs are macOS UITests (`wikipedia-ios/Wikipedia.xcodeproj/project.pbxproj:12403`).

## P1 Parity: Partial (thin)

**(1) What the knowledge base says**
- `platforms.md` / **Platform differences** is the closest parity table (tabs, Places, Search, tabs cap, donations, push, widgets, games, read aloud, Year in Review, Discover, Comic, themes).
- `capabilities.md` marks most capabilities “iOS and Android apps,” with Places as “iOS tab; Android Places screen.”
- There is no single feature-by-feature parity page that a PM can use as the source of truth, and several rows in the platforms table are incomplete.

**(4) Facts the code shows that the knowledge base lacks**
- iOS last-tab deletion is currently always allowed because `shouldShowMoreDynamicTabsV2` returns true (`wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Article Tabs/WMFArticleTabsDataController.swift:159`).
- Which Came First is language-gated on both apps to de, en, fr, pt, ru, es, ar, zh, tr (`wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Games/WMFGamesDataController.swift:264`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/games/WikiGames.kt:12`).
- Donation reminders exist on both apps with different campaigns and dates (iOS `US_2026_11` through Feb 2027; Android NL through 2026-11-09).
- Read aloud is Android-only in this checkout (no iOS ReadAloud / AVSpeech match).
- Comic is iOS developer-settings only (`wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Comic/WMFComicDataController.swift:26`).

**(5) Wrong statements**
- `platforms.md` Platform differences and `data-model.md` Article tab: “Last tab cannot be deleted unless dynamic-tabs v2.” The property now always returns true, so the last tab can be deleted (`wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Article Tabs/WMFArticleTabsDataController.swift:159`). `capabilities.md` still says last-tab deletion is gated by an experiment flag (`capabilities.md:156`).
- `capabilities.md` CAP-games: “Android gates by language list” implies iOS does not. iOS uses the same nine codes.

### Parity table (10 user-facing features, from code)

| Feature | iOS (code) | Android (code) | KB correct? |
|---------|------------|----------------|-------------|
| Places map | Yes, root tab, MapKit | Yes, `PlacesActivity`, MapLibre | Yes |
| Article tabs | Yes; last tab deletable while v2 flag is true | Yes; hard cap 100 | No: KB still says last tab cannot be deleted unless v2 |
| Reading lists + sync | Yes; 100 / 5000 defaults; sync needs permanent account | Yes; 100 / 5000; temp accounts skip sync | Partial: limits yes; iOS temp-account sync left as open question |
| Watchlist | Yes; permanent account | Yes; watchlist API | Yes |
| Talk pages | Yes | Yes | Yes |
| Donations | Apple Pay / other; not IAP | Google Pay except F-Droid | Yes on payment rails; reminder rules incomplete for iOS |
| Donation reminders | Yes; campaign `US_2026_11` | Yes; NL, max 2, until 2026-11-09 | Partial: Android NL cited; iOS campaign omitted |
| Which Came First game | Yes; 9 languages | Yes; same 9 languages | Partial: KB says only Android gates by language |
| Read aloud | No | Yes; lead-section A/B | Yes |
| Year in Review | Yes; `yirMinAppVersion` on App Store | Yes; plus OpenGL ES 3.0 | Yes |

## Balance between the two apps

The knowledge base usually names both apps, but several capabilities are written from one app’s rules.

- **Donation reminders:** Android NL / date / max-2 rules are cited. iOS reminder campaign, remote flag, and 2027 window are missing. Open question #5 treats iOS countries as unknown.
- **Games language gate:** Android language list is cited; iOS uses the same list but the KB presents the gate as an Android difference.
- **Suggested edits:** Android hub (including vandalism patrol) is named; iOS is described as image recommendations and growth tasks. Both exist.
- **Discover:** iOS experiment gates are detailed; Android For You modules are named without equivalent enrollment rules.
- **Read aloud:** correctly Android-only.
- **Comic:** correctly iOS developer-only.
- **Localization workflow:** neither app’s Translatewiki path is in the PM pages; iOS has `docs/localization.md`, Android has `values-qq`.
- **Logout storage:** iOS keep-articles prompt is described; Android list retention was left open even though logout does not delete lists.
- **Journeys** generally cite both apps. `journeys/donate.md` is Android-heavy on reminder geography.

**Biggest balance problem:** donation-reminder rules are written as an Android NL experiment, while iOS runs a separate `US_2026_11` reminder campaign that the knowledge base never describes.
