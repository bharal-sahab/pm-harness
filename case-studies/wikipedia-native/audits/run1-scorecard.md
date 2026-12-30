# Audit scorecard: M1–M8

Knowledge base: `.pilots/wikipedia-run/pm/product/`. Code: `wikipedia-ios` and `apps-android-wikipedia`. Citations are relative to `.pilots/wikipedia/`.

## M1 Surfaces: Partial (thin)

**(1) What the knowledge base says**

- `platforms.md` / Surfaces: "Two native apps: Wikipedia for iOS (`wikipedia-ios/`) and Wikipedia for Android (`apps-android-wikipedia/`). iOS also ships widgets, a notification service extension, stickers, and a Continue Reading widget `wikipedia-ios/README.md`. Android ships home-screen widgets `apps-android-wikipedia/app/src/main/java/org/wikipedia/widgets/WidgetTypes.kt`. Android store flavors: dev, alpha, beta, prod, fdroid, and custom `apps-android-wikipedia/AGENTS.md`. iOS schemes include Wikipedia (production), Alpha, and Experimental `wikipedia-ios/README.md`."
- `platforms.md` / Native code and extensions: "iOS extensions: Widgets, ContinueReadingWidget, NotificationServiceExtension, Wikipedia Stickers `wikipedia-ios/README.md`."
- `OVERVIEW.md` / Platforms and surfaces: "Mobile. iOS app in `wikipedia-ios/`; Android app in `apps-android-wikipedia/`."
- `capabilities.md` / CAP-widgets: widgets and shortcuts named; widget kinds not listed.

**(4) Facts the code shows that the knowledge base lacks**

1. Production iOS WidgetKit bundle ships Picture of the Day, Random, On this day, Top read, and Featured article. Search and Lock Screen search widgets compile only under `#if DEBUG`. `wikipedia-ios/Widgets/Extension/Widgets.swift:7-17`
2. Stickers are an iMessage sticker pack (`com.apple.message-payload-provider`) and are embedded only in the production Wikipedia target, not in Alpha or Experimental. `wikipedia-ios/Wikipedia Stickers/Info.plist:25-28`; `wikipedia-ios/Wikipedia.xcodeproj/project.pbxproj:2813-2816`; `wikipedia-ios/Wikipedia.xcodeproj/project.pbxproj:2856-2858`; `wikipedia-ios/Wikipedia.xcodeproj/project.pbxproj:2880-2882`
3. Continue Reading is a separate, deprecated Today-style widget, still labeled "Wikipedia continue reading". `wikipedia-ios/ContinueReadingWidget/WMFTodayContinueReadingWidgetViewController.swift:7-8`; `wikipedia-ios/ContinueReadingWidget/Info.plist:10-18`
4. Android ships three home-screen widgets: Search, Featured page, and Reading challenge. `apps-android-wikipedia/app/src/main/AndroidManifest.xml:418-456`
5. Android `custom` flavor injects a store channel string (default `zzz`) for third-party stores; `prod` is Play plus other third-party stores; `beta` is the separate Play listing `org.wikipedia.beta`. `apps-android-wikipedia/app/build.gradle:149-153`; `apps-android-wikipedia/app/src/custom/AndroidManifest.xml:5-8`; `apps-android-wikipedia/app/gradle.properties:1-2`; `apps-android-wikipedia/AGENTS.md:14-16`
6. F-Droid flavor removes Google Wallet, Firebase messaging service, and Google Pay activity from the merged manifest. `apps-android-wikipedia/app/src/fdroid/AndroidManifest.xml:10-19`

**(5) Wrong statements**

- `platforms.md` cites `wikipedia-ios/README.md` for "a Continue Reading widget". The README lists `{{name}}Widget, {{name}}Notification, {{name}}Stickers` and does not name Continue Reading. `wikipedia-ios/README.md:78`
- `platforms.md` cites `WidgetTypes.kt` as the Android widget surface. That file is an analytics enum (`SEARCH`, `FEATURED_ARTICLE`, `READING_CHALLENGE`, `RANDOM_ARTICLE`). The installed widgets are the three receivers in the manifest. `apps-android-wikipedia/app/src/main/java/org/wikipedia/widgets/WidgetTypes.kt:3-8`; `apps-android-wikipedia/app/src/main/AndroidManifest.xml:418-456`

## M2 Platform differences: Partial (thin)

**(1) What the knowledge base says**

- `platforms.md` / Platform differences: "iOS root tabs are Home, Places, Saved, Activity, Search `wikipedia-ios/Wikipedia/Code/TabBarCoordinator.swift`. Android root tabs are Home, Saved, Search, Activity, More; Places is not a root tab `apps-android-wikipedia/app/src/main/java/org/wikipedia/navtab/NavTab.kt`. Donations: iOS Apple Pay `wikipedia-ios/WMFComponents/Sources/WMFComponents/Components/Donate Form/WMFDonateView.swift`; Android Google Pay in non-F-Droid builds `apps-android-wikipedia/app/src/extra/java/org/wikipedia/donate/GooglePayActivity.kt`. Push: iOS APNs; Android Firebase in `src/extra`, stubbed for F-Droid `apps-android-wikipedia/AGENTS.md`."
- `platforms.md` / Device and OS support: "iOS deployment target 17.6 `wikipedia-ios/Wikipedia.xcodeproj/project.pbxproj:12039`. ... Android minSdk 24, targetSdk 37 `apps-android-wikipedia/app/build.gradle:45`."
- `capabilities.md` / CAP-discovery: "iOS Places is a root tab; Android Places is not a root tab"
- `capabilities.md` / CAP-search: "Android Search tab currently opens History (`HistoryFragment`)"
- `domain-glossary.md` / Easily confused: "Places on iOS vs Android"

**(4) Facts the code shows that the knowledge base lacks**

1. iOS Places uses MapKit; Android Places uses MapLibre. `wikipedia-ios/Wikipedia/Code/PlacesViewController.swift:6`; `apps-android-wikipedia/app/src/main/java/org/wikipedia/places/PlacesFragment.kt:39-44`
2. Android has a dedicated voice-search intent (`RecognizerIntent`); iOS search uses system dictation on the search field. `apps-android-wikipedia/app/src/main/java/org/wikipedia/main/MainFragment.kt:354-359`; `wikipedia-ios/Wikipedia/Code/SearchResultsViewController.swift:693`
3. F-Droid `GooglePayComponent.isGooglePayAvailable` always returns false and donate intents are empty. Play/other flavors include the real Google Pay component. `apps-android-wikipedia/app/src/fdroid/java/org/wikipedia/donate/GooglePayComponent.kt:9-15`; `apps-android-wikipedia/app/src/extra/java/org/wikipedia/donate/GooglePayComponent.kt:21-38`
4. Android Search tab is labeled Search but instantiates `HistoryFragment`. `apps-android-wikipedia/app/src/main/java/org/wikipedia/navtab/NavTab.kt:22-25`
5. iOS native donate form uses `PayWithApplePayButton`; web donate URLs on `donate.wikimedia.org` remain available as another path. `wikipedia-ios/WMFComponents/Sources/WMFComponents/Components/Donate Form/WMFDonateView.swift:46`; `wikipedia-ios/Wikipedia/Code/DonateCoordinator.swift:95-100`
6. Android remote config refreshes after 6 hours or a version-code change; iOS remote app config interval is 3 hours. `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/RemoteConfigRefreshTask.kt:16-18`; `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:25`

**(5) Wrong statements**

- None that contradict the cited tab, donate, or OS-support facts. The gap is coverage: platform differences are not explained per capability.

## M3 Release model: Partial (thin)

**(1) What the knowledge base says**

- `platforms.md` / Releases and updates: "iOS Fastlane lanes include internal beta, alpha, external beta, beta, submit for review, and App Store submit `wikipedia-ios/fastlane/Fastfile`. Android Fastlane `deploy` uploads to Google Play `apps-android-wikipedia/fastlane/Fastfile`. Android also documents F-Droid and other stores `apps-android-wikipedia/AGENTS.md`. No over-the-air JS update system was found; these are native store apps."
- `how-it-is-built.md` / Technical terms: "**Flavor / scheme**: a named build (prod, beta, F-Droid, Alpha) that can point at different servers or stores."
- `open-questions.md` does not cover who can ship or Play tracks.

**(4) Facts the code shows that the knowledge base lacks**

1. iOS live deploys are GitHub Actions workflows: Design Review (Experimental), Alpha (every merge to `main`), Beta (release-candidate branch). App Store submit takes an existing TestFlight build. `wikipedia-ios/docs/ci.md:35-45`; `wikipedia-ios/docs/ci.md:118-139`; `wikipedia-ios/.github/workflows/v2_submit_appstore.yml:1-5`
2. iOS App Store submit uses phased release and does not auto-release. `wikipedia-ios/fastlane/Fastfile:384-392`
3. Alpha TestFlight uses bundle id `org.wikimedia.wikipedia.tfbeta`; Experimental uses `org.wikimedia.wikipedia.tfalpha`. `wikipedia-ios/fastlane/Fastfile:109`; `wikipedia-ios/fastlane/Fastfile:423`
4. Android CI on push to `main` builds a signed alpha APK and publishes it as GitHub release `latest`. Play tracks (internal/open/production) are not defined in this repo. `apps-android-wikipedia/.github/workflows/android.yml:3-5`; `apps-android-wikipedia/.github/workflows/android.yml:50-58`
5. Android alpha builds check GitHub for a newer commit once a day and notify the user with a download link. `apps-android-wikipedia/app/src/main/java/org/wikipedia/alphaupdater/AlphaUpdateChecker.kt:23-28`; `apps-android-wikipedia/app/src/main/java/org/wikipedia/alphaupdater/AlphaUpdateChecker.kt:71-74`
6. Who can ship is not named in product language: iOS deploys need App Store Connect API secrets and `workflow_dispatch`; Android Play upload is a Fastlane lane with no in-repo track or owner. `wikipedia-ios/fastlane/Fastfile:8-15`; `wikipedia-ios/.github/workflows/v2_deploy_beta.yml:1-3`; `apps-android-wikipedia/fastlane/Fastfile:24-28`

**(5) Wrong statements**

- None that contradict the cited Fastlane lane names. "No over-the-air JS update system" matches these native apps. The Android Fastlane `deploy` lane exists, but the checked-in GitHub workflow ships alpha via GitHub Releases, not Play.

## M4 Versions in the wild: Partial (thin)

**(1) What the knowledge base says**

- `platforms.md` / Versions in the wild: "Android `versionCode` 50626; version name is built from that code plus flavor label and date `apps-android-wikipedia/app/build.gradle:47`. iOS `CFBundleShortVersionString` in the checked-in plist is `0.0.0` (likely overwritten at build) `wikipedia-ios/Wikipedia/Wikipedia-Info.plist:48`. A force-update rule was not found in the files read. iOS remote config is refreshed about every 3 hours `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:25`."
- `open-questions.md` row 1: "Is there a force-update or minimum app version check in production?"
- `open-questions.md` row 7: "What iOS marketing version ships today?"

**(4) Facts the code shows that the knowledge base lacks**

1. iOS CI writes `CFBundleShortVersionString` as UTC `YYYY.MM.DD` into app and extension plists. Checked-in `0.0.0` is a placeholder. `wikipedia-ios/ci_scripts/ci_pre_xcodebuild.sh:15-34`
2. iOS Year in Review on the App Store app requires `CFBundleVersion` >= remote `yirMinAppVersion`; missing min version hides YIR. Alpha/Experimental skip this gate. `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Year In Review/WMFYearInReviewDataController.swift:66-80`
3. Android Year in Review requires `BuildConfig.VERSION_CODE` >= remote `yirMinAppVersion`. `apps-android-wikipedia/app/src/main/java/org/wikipedia/yearinreview/data/YearInReviewAvailability.kt:27`
4. Android version name is `{versionCode}-{label}-{yyyy-MM-dd}`; prod label is `r`. `apps-android-wikipedia/app/build.gradle:19-21`; `apps-android-wikipedia/app/build.gradle:132-133`
5. Android About and feedback emails show `BuildConfig.VERSION_NAME`. `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/AboutActivity.kt:107`; `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/SettingsPreferenceLoader.kt:164`
6. No whole-app forced or suggested store-update prompt was found in either app. The min-version checks found are feature gates for Year in Review.

**(5) Wrong statements**

- None. The `0.0.0` placeholder and Android `versionCode` 50626 match the cited lines. "A force-update rule was not found" is accurate for a store-wide forced update.

## M5 Permissions: Partial (thin)

**(1) What the knowledge base says**

- `platforms.md` / Permissions: "iOS: location (Places recommendations), photo library add/read (save Wikipedia photos) `wikipedia-ios/Wikipedia/Wikipedia-Info.plist:80`. Experimental iOS plist also lists camera and microphone `wikipedia-ios/Wikipedia/Experimental-Info.plist`. Android: internet, network state, notifications, boot completed, wake lock, coarse and fine location; location hardware is not required `apps-android-wikipedia/app/src/main/AndroidManifest.xml:14`. Places asks for location at runtime `apps-android-wikipedia/app/src/main/java/org/wikipedia/places/PlacesFragment.kt`."
- `capabilities.md` / CAP-discovery errors: "Location permission denied | Places cannot use the device location; map still exists"
- `capabilities.md` / CAP-notifications switches: "POST_NOTIFICATIONS permission `apps-android-wikipedia/app/src/main/AndroidManifest.xml:36`"

**(4) Facts the code shows that the knowledge base lacks**

1. iOS asks for When In Use location when Places monitoring starts and status is not determined. If the reader cancels the Places prompt, Places falls back to a default map search. If already denied, the prompt opens system Settings. `wikipedia-ios/WMF Framework/LocationManager.swift:66-75`; `wikipedia-ios/Wikipedia/Code/PlacesViewController.swift:240-247`; `wikipedia-ios/Wikipedia/Code/PlacesViewController.swift:1347-1363`
2. Android Places requests fine and coarse location from the my-location button. Deny shows "Location permission is required to see your location on the map." `apps-android-wikipedia/app/src/main/java/org/wikipedia/places/PlacesFragment.kt:253-258`; `apps-android-wikipedia/app/src/main/java/org/wikipedia/places/PlacesFragment.kt:142-144`; `apps-android-wikipedia/app/src/main/res/values/strings.xml:1911`
3. Android `POST_NOTIFICATIONS` is requested after onboarding, when logged in, at most once an hour. If denied, notifications are not posted. `apps-android-wikipedia/app/src/main/java/org/wikipedia/notifications/NotificationPresenter.kt:51-58`; `apps-android-wikipedia/app/src/main/java/org/wikipedia/notifications/NotificationPresenter.kt:132`
4. Android also declares `WRITE_EXTERNAL_STORAGE` (max SDK 28), `VIBRATE`, and legacy account permissions (max SDK 22). Storage is requested when saving gallery/media files. `apps-android-wikipedia/app/src/main/AndroidManifest.xml:15-16`; `apps-android-wikipedia/app/src/main/AndroidManifest.xml:19-30`; `apps-android-wikipedia/app/src/main/java/org/wikipedia/gallery/GalleryItemFragment.kt:161-164`
5. iOS notification permission is requested from Settings push opt-in and from the notifications inbox. Deny returns unauthorized and Echo subscribe does not proceed. `wikipedia-ios/Wikipedia/Code/SettingsCoordinator.swift:676-704`; `wikipedia-ios/Wikipedia/Code/NotificationsCenterViewController.swift:1036-1048`; `wikipedia-ios/Wikipedia/Code/WMFNotificationsController.m:70-80`
6. Production iOS plist declares photo library add/read with "Save photos from Wikipedia to your photo library". Experimental also declares camera and microphone as "Opt-in user testing". `wikipedia-ios/Wikipedia/Wikipedia-Info.plist:86-89`; `wikipedia-ios/Wikipedia/Experimental-Info.plist:80-89`

**(5) Wrong statements**

- `platforms.md` cites `Wikipedia-Info.plist:80` for location and photo library. Line 80 is `NSLocationAlwaysUsageDescription`. Photo library keys are at lines 86-89. `wikipedia-ios/Wikipedia/Wikipedia-Info.plist:80-89`
- `capabilities.md` says location deny means "map still exists". Android deny shows a permission message and does not center on the user. iOS cancel runs a default Places search. `apps-android-wikipedia/app/src/main/res/values/strings.xml:1911`; `wikipedia-ios/Wikipedia/Code/PlacesViewController.swift:1361-1362`

## M6 Push notifications: Partial (thin)

**(1) What the knowledge base says**

- `platforms.md` / Push notifications: "iOS uses APNs (`aps-environment`) and a notification service extension `wikipedia-ios/Wikipedia/Wikipedia.entitlements`, `wikipedia-ios/NotificationServiceExtension/Info.plist`. Android polls Echo notifications `apps-android-wikipedia/app/src/main/java/org/wikipedia/notifications/PollNotificationWorker.kt` and, on non-F-Droid builds, receives Firebase messages that trigger a poll `apps-android-wikipedia/app/src/extra/java/org/wikipedia/push/WikipediaFirebaseMessagingService.kt`."
- `capabilities.md` / CAP-notifications: poll vs push split; iOS types "talk messages, mentions, thanks, and login-from-new-device alerts"; Android notification settings and `POST_NOTIFICATIONS`.
- `integrations.md`: APNs and FCM rows; "Push 'check Echo' wakes Android notification poll"

**(4) Facts the code shows that the knowledge base lacks**

1. iOS registers for remote notifications at launch. Echo subscribe happens after the user grants permission (Settings or inbox). `wikipedia-ios/Wikipedia/Code/AppDelegate.swift:44`; `wikipedia-ios/Wikipedia/Code/AppDelegate.swift:111-117`; `wikipedia-ios/Wikipedia/Code/WMFNotificationsController.m:106-117`
2. iOS notification service extension fetches unread Echo items, rewrites title/body, sets badge, and falls back to "New activity on Wikipedia" if the payload cannot be resolved. `wikipedia-ios/NotificationServiceExtension/NotificationService.swift:19-32`; `wikipedia-ios/NotificationServiceExtension/NotificationService.swift:41-69`; `wikipedia-ios/NotificationServiceExtension/NotificationService.swift:96-103`
3. iOS tap on an Echo push (`threadIdentifier` = current Echo model) opens the notification center. Local notification taps route through `LocalNotificationCoordinator`. `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:1955-1974`
4. Android Firebase payload type `checkEchoV1` only schedules a poll; the push itself is not shown as the Echo content. Token is subscribed to Echo after login. F-Droid stubs `isUsingPush()` to false. `apps-android-wikipedia/app/src/extra/java/org/wikipedia/push/WikipediaFirebaseMessagingService.kt:28-29`; `apps-android-wikipedia/app/src/extra/java/org/wikipedia/push/WikipediaFirebaseMessagingService.kt:66-70`; `apps-android-wikipedia/app/src/fdroid/java/org/wikipedia/push/WikipediaFirebaseMessagingService.kt:6-8`
5. Android creates per-category channels (talk, mention, thanks, revert, games, weekly most read, sync, and others) at app start. If push is active, the repeating poll alarm skips the poll. Default poll interval is 10 minutes (1 minute on `dev`). `apps-android-wikipedia/app/src/main/java/org/wikipedia/notifications/NotificationCategory.kt:26-41`; `apps-android-wikipedia/app/src/main/java/org/wikipedia/WikipediaApp.kt:167`; `apps-android-wikipedia/app/src/main/java/org/wikipedia/notifications/NotificationPollBroadcastReceiver.kt:80-84`; `apps-android-wikipedia/app/src/main/res/values/dimens.xml:65`
6. Android Echo notification taps open `NotificationActivity`. Direct reply is supported for some talk notifications. `apps-android-wikipedia/app/src/main/java/org/wikipedia/notifications/NotificationPresenter.kt:65`; `apps-android-wikipedia/app/src/main/java/org/wikipedia/notifications/NotificationPollBroadcastReceiver.kt:86-95`

**(5) Wrong statements**

- None in the short `platforms.md` push paragraph. iOS type list in `capabilities.md` is incomplete versus `RemoteNotificationType` (reverts, user rights, page links, email, milestones, and more). `wikipedia-ios/WMF Framework/Remote Notifications/Model/RemoteNotificationType.swift:5-26`

## M7 Deep links: Partial (thin)

**(1) What the knowledge base says**

- `platforms.md` / Links into the app: "iOS schemes `wikipedia` and `wikipedia-official`; associated domains `applinks:*.wikipedia.org` `wikipedia-ios/Wikipedia/Wikipedia-Info.plist:59`, `wikipedia-ios/Wikipedia/Wikipedia.entitlements`. Documented paths include article, explore, history, places, saved `wikipedia-ios/docs/url_schemes.md`. Android opens `https://*.wikipedia.org/wiki/` and `wikipedia://` in `PageActivity` `apps-android-wikipedia/app/src/main/AndroidManifest.xml:114`."
- `integrations.md` / Public interfaces: "iOS `wikipedia://` and universal links for `*.wikipedia.org`; Android App Links for `https://*.wikipedia.org/wiki/`"
- `journeys/read-article.md` step 1: same iOS/Android link claim
- `capabilities.md` / CAP-history: "iOS URL scheme `wikipedia://history` opens History `wikipedia-ios/docs/url_schemes.md`"

**(4) Facts the code shows that the knowledge base lacks**

1. iOS associated domains also include `wikipedia.org`, beta labs hosts, `webcredentials`, and `activitycontinuation`. `wikipedia-ios/Wikipedia/Wikipedia.entitlements:7-16`
2. iOS scheme handler accepts `wikipedia` and `wikipedia-official` and routes `content`, `explore`/`home`, `places`, `saved`, `activity`, `search`, `random`, `?search=`, and wiki article URLs. `wikipedia-ios/Wikipedia/Code/NSUserActivity+WMFExtensions.m:114-162`
3. iOS universal links arrive as `NSUserActivity` browsing-web and are processed by `WMFAppViewController`. Widget links can carry `source=widget_*`. `wikipedia-ios/Wikipedia/Code/SceneDelegate.swift:126-166`; `wikipedia-ios/Wikipedia/Code/SceneDelegate.swift:188-215`
4. Android App Links use `autoVerify`, both `http` and `https`, path `/wiki/`, plus `/zh.*` and `/sr.*` patterns. `apps-android-wikipedia/app/src/main/AndroidManifest.xml:114-128`
5. Android also registers `wikipedia://*.wikipedia.org` on `PageActivity`, and SearchActivity accepts shared or processed plain text. `apps-android-wikipedia/app/src/main/AndroidManifest.xml:129-136`; `apps-android-wikipedia/app/src/main/AndroidManifest.xml:208-217`
6. iOS `docs/url_schemes.md` lists `wikipedia://history`, but the scheme switch in `NSUserActivity+WMFExtensions.m` has no `history` host. Article revision history is a different route (`action=history` on a wiki URL). `wikipedia-ios/docs/url_schemes.md:11`; `wikipedia-ios/Wikipedia/Code/NSUserActivity+WMFExtensions.m:119-162`; `wikipedia-ios/WMF Framework/Router.swift:210-218`

**(5) Wrong statements**

- `platforms.md` says documented paths include history, citing `url_schemes.md`. The doc lists `wikipedia://history`, but the iOS scheme handler does not implement a `history` host. `wikipedia-ios/docs/url_schemes.md:11`; `wikipedia-ios/Wikipedia/Code/NSUserActivity+WMFExtensions.m:114-162`
- `capabilities.md` / CAP-history: "iOS URL scheme `wikipedia://history` opens History". Same contradiction with the scheme handler.

## M8 Offline and lifecycle: Partial (thin)

**(1) What the knowledge base says**

- `platforms.md` / App lifecycle and offline: "iOS background modes: fetch and processing `wikipedia-ios/Wikipedia/Wikipedia-Info.plist:126`. If the iOS app was backgrounded more than 24 hours, launch returns to Home `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:24`. Android can keep saved reading-list articles offline `apps-android-wikipedia/app/src/main/java/org/wikipedia/savedpages/SavedPageSyncService.kt`. Offline article copy shows the saved date `apps-android-wikipedia/app/src/main/res/values/strings.xml:431`."
- `journeys/save-and-read-offline.md`: Android download default on; offline unsaved article cannot load
- `journeys/read-article.md` / What can go wrong: offline unsaved article; iOS download fail Retry
- `capabilities.md` / CAP-saved: download reading-list articles default on; download-only-over-WiFi default off

**(4) Facts the code shows that the knowledge base lacks**

1. iOS downloads saved articles through `SavedArticlesFetcher`, including images, and pauses when the server is busy. `wikipedia-ios/Wikipedia/Code/SavedArticlesFetcher.swift:5-8`; `wikipedia-ios/Wikipedia/Code/SavedArticlesFetcher.swift:90`
2. Android serves a cached offline object when the network call fails; a successful response can also be written to offline storage. `apps-android-wikipedia/app/src/main/java/org/wikipedia/dataclient/okhttp/OfflineCacheInterceptor.kt:46-60`; `apps-android-wikipedia/app/src/main/java/org/wikipedia/dataclient/okhttp/OfflineCacheInterceptor.kt:72-83`
3. Android download of reading-list articles respects "download only over WiFi" (default off) and the download-articles switch (default on). Forced saves still proceed. `apps-android-wikipedia/app/src/main/java/org/wikipedia/savedpages/SavedPageSyncService.kt:55-58`; `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/Prefs.kt:223-227`
4. iOS Home-on-launch uses time since resign-active of at least 24 hours, unless the reader chose to open on Search. `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:1457-1461`; `wikipedia-ios/Wikipedia/Code/AppDelegate.swift:129-133`
5. iOS background: on enter background it schedules app refresh (~3 hours) and a database housekeeper; on foreground it cancels pending background tasks. `wikipedia-ios/Wikipedia/Code/SceneDelegate.swift:99-111`; `wikipedia-ios/Wikipedia/Code/AppDelegate.swift:20`; `wikipedia-ios/Wikipedia/Code/AppDelegate.swift:80-87`
6. Android reboot receiver restarts notification polling and re-arms experiment alarms. iOS article fetch failure shows Retry/Cancel. `apps-android-wikipedia/app/src/main/java/org/wikipedia/notifications/NotificationPollBroadcastReceiver.kt:60-72`; `wikipedia-ios/Wikipedia/Code/ViewController+ArticleErrorHandling.swift:5-16`

**(5) Wrong statements**

- `platforms.md` says launch returns to Home if the app "was backgrounded more than 24 hours". The check uses resign-active time, and Search-tab preference can skip Home. `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:1457-1461`
- `capabilities.md` / `journeys/read-article.md` present "Article cannot be loaded while offline." as the Android article-load failure. That string is shown on the link-preview offline error, combined with the reading-list hint. `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/linkpreview/LinkPreviewErrorView.kt:32-35`; `apps-android-wikipedia/app/src/main/res/values/strings.xml:429-430`

## Citation spot-check (`platforms.md`)

| # | Section | Citation | Sentence (short) | Result |
|---|---------|----------|------------------|--------|
| 1 | Surfaces | `wikipedia-ios/README.md` | iOS ships widgets, NSE, stickers, and a Continue Reading widget | unsupported (README names widget/notification/sticker extensions; Continue Reading is not named) `wikipedia-ios/README.md:78` |
| 2 | Platform differences | `wikipedia-ios/Wikipedia/Code/TabBarCoordinator.swift` | iOS root tabs Home, Places, Saved, Activity, Search | supported `wikipedia-ios/Wikipedia/Code/TabBarCoordinator.swift:29-44` |
| 3 | Releases and updates | `wikipedia-ios/fastlane/Fastfile` | lanes include internal beta, alpha, external beta, beta, submit for review, App Store submit | supported `wikipedia-ios/fastlane/Fastfile:69`; `wikipedia-ios/fastlane/Fastfile:95`; `wikipedia-ios/fastlane/Fastfile:216`; `wikipedia-ios/fastlane/Fastfile:257`; `wikipedia-ios/fastlane/Fastfile:294`; `wikipedia-ios/fastlane/Fastfile:377` |
| 4 | Versions in the wild | `apps-android-wikipedia/app/build.gradle:47` | Android `versionCode` 50626 | supported `apps-android-wikipedia/app/build.gradle:47` |
| 5 | Versions in the wild | `wikipedia-ios/Wikipedia/Wikipedia-Info.plist:48` | `CFBundleShortVersionString` is `0.0.0` | supported `wikipedia-ios/Wikipedia/Wikipedia-Info.plist:48-49` |
| 6 | Permissions | `wikipedia-ios/Wikipedia/Wikipedia-Info.plist:80` | location and photo library add/read | off-by-6 lines for photo library (location keys start at 80; photo keys at 86-89) |
| 7 | Links into the app | `apps-android-wikipedia/app/src/main/AndroidManifest.xml:114` | Android opens `https://*.wikipedia.org/wiki/` and `wikipedia://` in `PageActivity` | supported `apps-android-wikipedia/app/src/main/AndroidManifest.xml:114-136` |
| 8 | App lifecycle and offline | `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:24` | backgrounded more than 24 hours, launch returns to Home | supported for the 24-hour constant; the Home rule is applied at lines 1457-1461 |

Spot-check tally: 6 supported, 1 off-by-6 lines, 1 unsupported.

# Scorecard: M9–M15 and P1

Audit of `.pilots/wikipedia-run/pm/product/` against `wikipedia-ios` and `apps-android-wikipedia`. Citations in the knowledge base are relative to `.pilots/wikipedia/`.

---

## M9 Device storage: Partial (thin)

**(1) What the knowledge base says**

- `platforms.md` / **Data on the device**: "Android: Room database, SharedPreferences via `Prefs.kt`, DataStore for some settings. iOS: Core Data, UserDefaults, shared cache, Keychain for credentials. Login credentials stay on device."
- `data-model.md` / **Where the data lives**: "The Android app stores reading lists, history, and offline files in a Room database on the device. The iOS app uses Core Data plus UserDefaults and a shared file cache."
- `how-it-is-built.md` / **Technical terms you will hear**: "Core Data / Room: the on-device databases on iOS and Android."

**(4) Facts the code shows that the knowledge base lacks**

- iOS keeps several Core Data models, not one store: the shared Wikipedia model holds reading lists and articles (`wikipedia-ios/WMF Framework/Wikipedia.xcdatamodeld/Wikipedia.xcdatamodel/contents:3`); WMFData has its own model for page views and Year in Review (`wikipedia-ios/WMFData/Sources/WMFData/Resources/WMFData.xcdatamodeld/WMFData.xcdatamodel/contents:3`); article tabs, games, cache, notifications, and Event Platform each have further models.
- iOS login username and password live in the Keychain as generic passwords, readable after first unlock (`wikipedia-ios/Wikipedia/Code/WMFKeychainCredentials.swift:73`, `wikipedia-ios/Wikipedia/Code/WMFKeychainCredentials.swift:130`). Logout deletes those Keychain values and cookies (`wikipedia-ios/Wikipedia/Code/WMFAuthenticationManager.swift:713`).
- After iOS logout, reading-list sync is turned off and local lists are kept until the reader answers "Keep saved articles on device?" Choosing not to keep deletes local lists only (`wikipedia-ios/Wikipedia/Code/MWKDataStore.m:1062`, `wikipedia-ios/Wikipedia/Code/UIViewController+Extensions.swift:265`).
- Android login lives in the system AccountManager, not in Room (`apps-android-wikipedia/app/src/main/java/org/wikipedia/auth/AccountUtil.kt:164`). Logout removes the account, cookies, and local notifications, and leaves reading lists, history, and offline files (`apps-android-wikipedia/app/src/main/java/org/wikipedia/WikipediaApp.kt:260`).
- Android backup is on, and the backup rule includes only `wikipedia.db` (`apps-android-wikipedia/app/src/main/AndroidManifest.xml:65`, `apps-android-wikipedia/app/src/main/res/xml/full_backup_rules.xml:3`). iOS article and list files live in the shared app-group container used by widgets (`wikipedia-ios/Wikipedia/Code/NSFileManager+WMFGroup.m:8`).
- Android Room `wikipedia.db` version 35 holds history, recent searches, reading lists, notifications, offline objects, games, and feed interests (`apps-android-wikipedia/app/src/main/java/org/wikipedia/database/AppDatabase.kt:47`).

**(5) Wrong statements**

- None that the cited lines contradict. The storage names are right; logout, reinstall, backup, and the split between Keychain and AccountManager are missing.

---

## M10 Native code and extensions: Partial (thin)

**(1) What the knowledge base says**

- `platforms.md` / **Native code and extensions**: "Both apps are native (Swift/Objective-C and Kotlin). iOS extensions: Widgets, ContinueReadingWidget, NotificationServiceExtension, Wikipedia Stickers. Android library modules include `analytics/testkitchen`, which AGENTS.md says is not yet integrated into the app."
- `how-it-is-built.md` / **The building blocks**: table of iOS app target, WMFData, WMF Framework, Android `app`, `dataclient`, and `src/extra`.
- `how-it-is-built.md` / **Repository tour**: folders for iOS screens, WMFData, widgets, Android features, `src/extra`, and `analytics/testkitchen`.

**(4) Facts the code shows that the knowledge base lacks**

- iOS ships three app targets: Wikipedia (production), Alpha, and Experimental (`wikipedia-ios/Wikipedia.xcodeproj/project.pbxproj:8238`, `wikipedia-ios/Wikipedia.xcodeproj/project.pbxproj:8369`, `wikipedia-ios/Wikipedia.xcodeproj/project.pbxproj:8388`). The shared WMF framework is what widgets and the notification extension reuse (`wikipedia-ios/Wikipedia.xcodeproj/project.pbxproj:8268`).
- Local Swift packages besides WMFData: WMFComponents (SwiftUI screens such as donate, watchlist, developer settings), WMFLocalizations (translated strings), and WMFTestKitchen (instrumentation) (`wikipedia-ios/WMFComponents/Package.swift:6`, `wikipedia-ios/WMFLocalizations/Package.swift:6`, `wikipedia-ios/WMFTestKitchen/Package.swift:6`).
- Android Gradle modules are `:app`, `:analytics:testkitchen`, and `:baselineprofile` (`apps-android-wikipedia/settings.gradle.kts:21`). The app module depends on Test Kitchen (`apps-android-wikipedia/app/build.gradle:197`).
- F-Droid stubs live in `app/src/fdroid` (Google Pay always unavailable, empty donate intent) (`apps-android-wikipedia/app/src/fdroid/java/org/wikipedia/donate/GooglePayComponent.kt:9`).
- iOS article tabs, Which came first?, and Year in Review data sit in WMFData controllers, while the reader-facing screens often sit in WMFComponents (`wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Article Tabs/WMFArticleTabsDataController.swift:16`).

**(5) Wrong statements**

- `platforms.md` / **Native code and extensions** and `how-it-is-built.md` / **Repository tour** say Android Test Kitchen is "not yet integrated into the app" / "not yet in the app". The app module implements `project(':analytics:testkitchen')` (`apps-android-wikipedia/app/build.gradle:197`) and production code calls `TestKitchenAdapter` (`apps-android-wikipedia/app/src/main/java/org/wikipedia/analytics/ABTest.kt:41`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/analytics/eventplatform/EventPlatformClient.kt:14`).

---

## M11 Client-server boundary: Partial (thin)

**(1) What the knowledge base says**

- `how-it-is-built.md` / **The big picture**: "Each app talks to Wikimedia servers for articles, search, login, edits, and notifications. Each app also keeps a local store so history, saved lists, and some articles work on the device."
- `integrations.md` / **Third-party services**: MediaWiki API, Page Content Service, Wikidata, Commons, payment rails, push, maps, hCaptcha, Lift Wing.
- `open-questions.md` rows 1–3, 5–6, 8 send force-update, live donation amounts, F-Droid donate, iOS list limits, temporary-account wikis, and experiment launch status to engineering.

**(4) Facts the code shows that the knowledge base lacks**

- Both apps fetch a remote feature config from `/api/rest_v1/feed/configuration`. That file turns Year in Review, semantic search, Discover, visual editor, hCaptcha hosts, and Android reading-list sync on or off (`apps-android-wikipedia/app/src/main/java/org/wikipedia/dataclient/RestService.kt:232`, `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Developer Settings/WMFDeveloperSettingsDataController.swift:538`).
- Temporary-account availability is a wiki `siteinfo` flag (`siprop=autocreatetempuser`), not an app constant (`wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Temp Accounts/WMFTempAccountDataController.swift:92`).
- Donation min/max amounts, presets, and which countries may use Apple Pay come from Wikimedia donate config JSON (`apps-android-wikipedia/app/src/main/java/org/wikipedia/dataclient/donate/DonationConfigHelper.kt:17`, `wikipedia-ios/Wikipedia/Code/DonateCoordinator.swift:470`).
- Android reading-list sync can be killed remotely (`disableReadingListSync`) even when the reader is logged in (`apps-android-wikipedia/app/src/main/java/org/wikipedia/readinglist/sync/ReadingListSyncAdapter.kt:46`).
- iOS reading-list caps default to 100 lists and 5000 articles per list, the same numbers Android hard-codes; the iOS values can be overwritten from config (`wikipedia-ios/Wikipedia/Code/ReadingListsController.swift:860`, `wikipedia-ios/Wikipedia/Code/ReadingListsController.swift:874`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/Constants.kt:44`).
- Year in Review show/hide, dates, and country blocks come from that remote config; without `yirMinAppVersion` the store apps hide the feature (`wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Year In Review/WMFYearInReviewDataController.swift:66`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/yearinreview/data/YearInReviewAvailability.kt:27`).

**(5) Wrong statements**

- `open-questions.md` row 5 says iOS reading-list size limits were not found. Defaults are 100 lists and 5000 articles per list (`wikipedia-ios/Wikipedia/Code/ReadingListsController.swift:860`, `wikipedia-ios/Wikipedia/Code/ReadingListsController.swift:874`).
- `capabilities.md` / **CAP-saved** and `journeys/save-and-read-offline.md` present the 100 / 5000 limits as Android-only. iOS uses the same defaults.

---

## M12 Compliance and store rules: Partial (thin)

**(1) What the knowledge base says**

- `platforms.md` / **Store and regional rules**: "Android F-Droid flavor excludes closed-source packages; that code lives in `src/extra`. Donation currency uses GeoIP country. iOS Alpha points at staging by default. Store listing copy is not in these repos."
- `capabilities.md` / **CAP-donations**: Apple Pay on iOS; Google Pay on non-F-Droid Android; min/max amount strings; merchant id.
- `journeys/donate.md` / **Business rules**: amounts above the max point to `benefactors@wikimedia.org`; F-Droid excludes Google Pay.

**(4) Facts the code shows that the knowledge base lacks**

- iOS native Apple Pay is offered only when donate config lists the GeoIP country in `countryCodeApplePayEnabled` and the device can pay (`wikipedia-ios/Wikipedia/Code/DonateCoordinator.swift:471`). Otherwise the app opens `https://donate.wikimedia.org/` (`wikipedia-ios/Wikipedia/Code/DonateCoordinator.swift:95`).
- The iOS Apple Pay form shows store-required copy: "Apple is not in charge of raising money for this purpose," plus donor-policy and recurring-gift text (`wikipedia-ios/Wikipedia/Code/DonateCoordinator.swift:521`).
- F-Droid `GooglePayComponent.isGooglePayAvailable` always returns false (`apps-android-wikipedia/app/src/fdroid/java/org/wikipedia/donate/GooglePayComponent.kt:9`). Donate still has a web URL constant (`apps-android-wikipedia/app/src/main/java/org/wikipedia/dataclient/donate/DonationConfigHelper.kt:14`).
- iOS declares `ITSAppUsesNonExemptEncryption` false and ships an Apple privacy manifest for UserDefaults, disk space, and file timestamps (`wikipedia-ios/Wikipedia/Wikipedia-Info.plist:70`, `wikipedia-ios/Wikipedia/Resources/PrivacyInfo.xcprivacy:5`).
- Year in Review can be hidden by country, and donate prompts inside Year in Review can be hidden by a second country list (`apps-android-wikipedia/app/src/main/java/org/wikipedia/yearinreview/data/YearInReviewAvailability.kt:27`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/yearinreview/data/YearInReviewRepository.kt:55`).
- Android listing copy lives in `apps-android-wikipedia/fastlane/metadata/android/` (titles, descriptions, screenshots). iOS has no matching metadata tree in this repo.

**(5) Wrong statements**

- `platforms.md` / **Store and regional rules**: "Store listing copy is not in these repos." Android store listing copy is in `apps-android-wikipedia/fastlane/metadata/android/`.

---

## M13 Accessibility and localization: Partial (mention only)

**(1) What the knowledge base says**

- `capabilities.md` / **CAP-settings**: "iOS onboarding maps OS language to Wikipedia language variants `wikipedia-ios/docs/languages.md`." "Translation tools unlock after at least 2 languages."
- `OVERVIEW.md` / **Coverage and confidence**: skipped "generated language JSON".
- No dedicated accessibility heading. Themes are covered; VoiceOver, TalkBack, Dynamic Type, and the Translatewiki workflow are not.

**(4) Facts the code shows that the knowledge base lacks**

- iOS UI strings ship in 112 `Localizable.strings` locale folders under WMFLocalizations (`wikipedia-ios/WMFLocalizations/Sources/WMFNativeLocalizations/Resources/en.lproj/Localizable.strings`). Android ships 161 `values-*/strings.xml` locale folders plus the default `values/strings.xml`.
- iOS translation workflow: developers add `WMFLocalizedString` keys; Translatewiki volunteers translate; a `twn` branch PR is imported by GitHub Action into WMFLocalizations (`wikipedia-ios/docs/localization.md:138`).
- Language variants (Chinese, Serbian, and others) are a separate, manual list from UI translation (`wikipedia-ios/docs/languages.md:5`, `apps-android-wikipedia/app/src/main/res/values/languages_list.xml:1543`).
- iOS follows Dynamic Type (`adjustsFontForContentSizeCategory`) (`wikipedia-ios/Wikipedia/Code/WMFDynamicTypeExtentions.swift:16`). Android uses an in-app text-size multiplier (`apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/Prefs.kt:153`).
- Android declares RTL support (`apps-android-wikipedia/app/src/main/AndroidManifest.xml:68`) and treats TalkBack as accessibility plus touch exploration (`apps-android-wikipedia/app/src/main/java/org/wikipedia/util/DeviceUtil.kt:120`). iOS watchlist alerts stay longer and post VoiceOver layout changes (`wikipedia-ios/Wikipedia/Code/WatchlistController.swift:116`).
- Which came first? is limited to a fixed language set on both apps (`wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Games/WMFGamesDataController.swift:265`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/games/WikiGames.kt:10`).

**(5) Wrong statements**

- `capabilities.md` / **CAP-games**: "Readers can play Wiki games such as the On this day game." Both apps title the game "Which came first?" (`apps-android-wikipedia/app/src/main/res/values/strings.xml:1954`, `wikipedia-ios/WMFLocalizations/Sources/WMFNativeLocalizations/CommonStrings.swift:152`).

---

## M14 Flags, experiments, analytics: Partial (thin)

**(1) What the knowledge base says**

- `integrations.md` / **Feature flags and configuration**: iOS experiments `semanticSearch`, `discover`, `donationReminderV4`, `yirLoginPrompt` / `yirEndCards`; iOS remote config about every 3 hours; Android A/B tests assigned on device; flavor flags.
- `how-it-is-built.md` / **What makes changes easy or hard here**: "Many limits and experiments live in remote config or A/B tests."
- `OVERVIEW.md` / **Coverage and confidence**: "Skipped UI tests, fixtures, generated language JSON, and `analytics/testkitchen`."

**(4) Facts the code shows that the knowledge base lacks**

- iOS experiments also include `moreDynamicTabsV2` and `semanticSearchInterleaved`. Buckets are rolled on device from a percentage and stored; developer settings can force a bucket (`wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Experiments/WMFExperimentsDataController.swift:38`, `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Experiments/WMFExperimentsDataController.swift:146`).
- Remote config is the Wikimedia `feed/configuration` JSON. iOS refreshes about every 3 hours or on app-version change (`wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:25`). Android refreshes every 6 hours or on version-code change (`apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/RemoteConfigRefreshTask.kt:16`).
- Android A/B assignment is local random (`apps-android-wikipedia/app/src/main/java/org/wikipedia/analytics/ABTest.kt:29`); exposure is sent through Test Kitchen (`apps-android-wikipedia/app/src/main/java/org/wikipedia/analytics/ABTest.kt:41`).
- Both apps have a Developer Settings screen that can force experiments, Year in Review, and (on iOS) send analytics to labs (`wikipedia-ios/Wikipedia/Code/ProfileCoordinator.swift:204`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/dev/DeveloperSettingsActivity.kt:8`). Android shows it when developer settings are enabled, defaulting on for dev releases (`apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/Prefs.kt:101`).
- Event Platform stream sampling is controlled by Meta wiki `streamconfigs`, not by the app binary (`wikipedia-ios/WMF Framework/Event Platform/EventPlatformClient.swift:223`). Android Event Platform imports Test Kitchen stream config types (`apps-android-wikipedia/app/src/main/java/org/wikipedia/analytics/eventplatform/EventPlatformClient.kt:12`).
- iOS remote flags include `visualEditorEnabled`, `discoverExperimentEnabled`, `donationReminderExperimentEnabled`, and semantic-search language lists (`wikipedia-ios/WMFData/Sources/WMFData/Models/Developer Settings/WMFFeatureConfigResponse.swift:150`). Android remote flags include `visualEditorEnabled`, `readAloudLeadSectionEnabled`, and notification experiments (`apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/RemoteConfig.kt:56`).

**(5) Wrong statements**

- Same Test Kitchen claim as M10: `platforms.md` and `how-it-is-built.md` say it is not in the Android app. It is a dependency and is called from A/B exposure and feature instruments (`apps-android-wikipedia/app/build.gradle:197`).
- `integrations.md` lists iOS remote config as "Year in Review availability and other remote settings" without naming the shared `feed/configuration` document both apps read.

---

## M15 Device support: Partial (thin)

**(1) What the knowledge base says**

- `platforms.md` / **Device and OS support**: "iOS deployment target 17.6. iPad has extra portrait-upside-down orientation. Android minSdk 24, targetSdk 37."
- `platforms.md` / **Surfaces**: two native phone apps; widgets mentioned separately.

**(4) Facts the code shows that the knowledge base lacks**

- iOS targets both iPhone and iPad (`TARGETED_DEVICE_FAMILY = "1,2"`) (`wikipedia-ios/Wikipedia.xcodeproj/project.pbxproj:11589`). The app does not require full screen, so iPad split view is allowed (`wikipedia-ios/Wikipedia/Wikipedia-Info.plist:140`).
- iPhone orientations are portrait and both landscapes; iPad adds portrait upside down (`wikipedia-ios/Wikipedia/Wikipedia-Info.plist:144`).
- Android compile SDK is 37 with minor API 2 (`apps-android-wikipedia/app/build.gradle:24`). minSdk 24 is Android 7.0.
- Android has tablet dimension sets for sw600dp (about 7-inch tablets) in portrait and landscape (`apps-android-wikipedia/app/src/main/res/values-sw600dp/dimens.xml:5`).
- Year in Review on Android requires OpenGL ES 3.0 (`apps-android-wikipedia/app/src/main/java/org/wikipedia/yearinreview/data/YearInReviewAvailability.kt:20`). Pinning a widget requires Android 8 (`apps-android-wikipedia/app/src/main/java/org/wikipedia/util/DeviceUtil.kt:130`).
- A few Android account screens lock to portrait (`apps-android-wikipedia/app/src/main/AndroidManifest.xml:179`). WMFComponents and WMFData packages declare iOS 17, while the app target is 17.6 (`wikipedia-ios/WMFComponents/Package.swift:8`, `wikipedia-ios/Wikipedia.xcodeproj/project.pbxproj:12039`).

**(5) Wrong statements**

- None in the version numbers. iPad support is reduced to one orientation line; phone-and-tablet targeting, split view, and Android tablet layouts are missing.

---

## P1 Parity: Partial (thin)

**(1) What the knowledge base says**

- `capabilities.md` / **Summary**: every capability row lists surface "iOS and Android apps" (widgets: "iOS and Android home screens").
- `platforms.md` / **Platform differences**: tab order, Places as iOS root tab, Apple Pay vs Google Pay, APNs vs Firebase.
- `domain-glossary.md` / **Easily confused**: "Places on iOS vs Android: iOS Places is a root tab. Android Places is a feature, not a root tab."
- There is no feature-by-feature parity table with citations in both repos.

**(4) Facts the code shows that the knowledge base lacks**

- iOS article tabs exist, with a normal cap of 500 (developer force to 5) (`wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Article Tabs/WMFArticleTabsDataController.swift:202`). The knowledge base only states Android `MAX_TABS` 100 (`apps-android-wikipedia/app/src/main/java/org/wikipedia/Constants.kt:46`).
- Dedicated voice search is an Android speech intent (`apps-android-wikipedia/app/src/main/java/org/wikipedia/main/MainFragment.kt:354`). iOS search uses keyboard dictation (`wikipedia-ios/Wikipedia/Code/SearchResultsViewController.swift:117`).
- iOS reading-list defaults match Android 100 / 5000 (`wikipedia-ios/Wikipedia/Code/ReadingListsController.swift:860`).
- Android widgets: search, featured article, reading challenge, random (`apps-android-wikipedia/app/src/main/java/org/wikipedia/widgets/WidgetTypes.kt:3`). iOS has a Widgets extension plus Continue Reading (`wikipedia-ios/Wikipedia.xcodeproj/project.pbxproj:8151`).
- Watchlist and talk pages exist on both (`wikipedia-ios/Wikipedia/Code/WatchlistCoordinator.swift`, `wikipedia-ios/Wikipedia/Code/TalkPageViewController.swift:12`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/watchlist/WatchlistActivity.kt:7`). Capability pages cite both entry points, but journeys for login/edit and save/offline are Android-only.
- Temporary accounts exist on Android as well as iOS (`apps-android-wikipedia/app/src/main/java/org/wikipedia/auth/AccountUtil.kt:50`). The glossary cites only the iOS controller.

**(5) Wrong statements**

- `capabilities.md` / **CAP-games** describes an "On this day game" for both apps. The shipped game title is "Which came first?" on both.
- `open-questions.md` row 5 treats iOS list limits as unknown; the code defaults match Android.
- `OVERVIEW.md` capability map and `capabilities.md` summary mark games, Year in Review, widgets, and Activity as present on both, which matches the code, but they do not show the per-app differences a PM needs (tab caps, voice search, F-Droid donate, Places placement).

---

## Parity table (10 user-facing features, from code)

| Feature | iOS (code) | Android (code) | Knowledge base |
|---------|------------|----------------|----------------|
| Read articles | Yes `wikipedia-ios/Wikipedia/Code/ArticleViewController.swift` | Yes `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/PageActivity.kt` | Correct: both |
| Search | Yes, own tab `wikipedia-ios/Wikipedia/Code/SearchTabCoordinator.swift` | Yes; Search tab hosts History `apps-android-wikipedia/app/src/main/java/org/wikipedia/navtab/NavTab.kt:22` | Correct on tabs; Android History quirk noted |
| Places / nearby | Yes, root tab `wikipedia-ios/Wikipedia/Code/TabBarCoordinator.swift:30` | Yes, not a root tab `apps-android-wikipedia/app/src/main/java/org/wikipedia/places/PlacesFragment.kt` | Correct |
| Saved / reading lists | Yes `wikipedia-ios/Wikipedia/Code/SavedCoordinator.swift` | Yes `apps-android-wikipedia/app/src/main/java/org/wikipedia/readinglist/ReadingListsFragment.kt` | Partial: limits written as Android-only |
| Article tabs | Yes, cap 500 `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Article Tabs/WMFArticleTabsDataController.swift:202` | Yes, cap 100 `apps-android-wikipedia/app/src/main/java/org/wikipedia/Constants.kt:46` | Incomplete: iOS tabs and cap omitted |
| Dedicated voice search | No dedicated control; dictation only `wikipedia-ios/Wikipedia/Code/SearchResultsViewController.swift:117` | Yes `apps-android-wikipedia/app/src/main/java/org/wikipedia/main/MainFragment.kt:354` | Correct: CAP-search says Android |
| Watchlist | Yes `wikipedia-ios/Wikipedia/Code/WatchlistCoordinator.swift` | Yes `apps-android-wikipedia/app/src/main/java/org/wikipedia/watchlist/WatchlistActivity.kt:7` | Correct: both |
| Talk pages | Yes `wikipedia-ios/Wikipedia/Code/TalkPageViewController.swift:12` | Yes `apps-android-wikipedia/app/src/main/java/org/wikipedia/talk/TalkTopicsActivity.kt` | Correct: both |
| Native in-app donate | Apple Pay when country and device allow `wikipedia-ios/Wikipedia/Code/DonateCoordinator.swift:471` | Google Pay except F-Droid stub `apps-android-wikipedia/app/src/fdroid/java/org/wikipedia/donate/GooglePayComponent.kt:9` | Mostly correct; F-Droid web path left as open question |
| Which came first? game | Yes, language-gated `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Games/WMFGamesDataController.swift:268` | Yes, language-gated `apps-android-wikipedia/app/src/main/java/org/wikipedia/games/WikiGames.kt:10` | Wrong name: "On this day game" |
| Year in Review | Yes, remote-gated `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Year In Review/WMFYearInReviewDataController.swift:66` | Yes, remote-gated `apps-android-wikipedia/app/src/main/java/org/wikipedia/yearinreview/data/YearInReviewAvailability.kt:27` | Correct that both have it; gates under-explained |
| Home-screen widgets | Yes `wikipedia-ios/Wikipedia.xcodeproj/project.pbxproj:8151` | Yes `apps-android-wikipedia/app/src/main/java/org/wikipedia/widgets/WidgetTypes.kt:3` | Correct: both |

(The required table is 10 features; Year in Review and widgets are extra confirmation rows.)

---

## Balance between the two apps

The knowledge base names both apps on overview, platforms, and the capability summary. Depth is uneven.

**Android-only writeups where iOS has the same feature**

- `journeys/save-and-read-offline.md`: every step cites Android. iOS saved lists, offline keep-on-device, and sync exist (`wikipedia-ios/Wikipedia/Code/SavedCoordinator.swift`, `wikipedia-ios/Wikipedia/Code/ReadingListsController.swift`).
- `journeys/login-and-edit.md`: login, captcha, 2FA, and publish cite Android only. iOS has login, temp accounts, and editing (`wikipedia-ios/Wikipedia/Code/WMFAuthenticationManager.swift`, `wikipedia-ios/Wikipedia/Code/ArticleViewController+Editing.swift`).
- `journeys/search-and-open.md` and `journeys/read-article.md`: result tap, empty state, history write, and offline error strings are Android. iOS search and article error handling exist.
- `data-model.md`: Page, Reading list, History, Account, Watchlist, Edit, and Talk topic are defined from Android models. iOS Core Data reading lists and WMFData watchlist/talk are not used as the definition.
- `capabilities.md` rules: reading-list limits, edit license, captcha, password rules, watch expiry, and notification poll are Android citations. iOS is often only an entry-point file.

**iOS-heavier spots**

- Temporary accounts in the glossary cite only `WMFTempAccountDataController`. Android has temporary accounts (`apps-android-wikipedia/app/src/main/java/org/wikipedia/auth/AccountUtil.kt:50`).
- Year in Review remote-config gate is described from iOS `WMFAppViewController`; Android has its own availability class.

**Biggest balance problem:** journeys and data-model rules are written from Android, so a PM cannot see the iOS path for save/offline, login/edit, search, or reading.

---

## Ratings summary

| Area | Rating |
|------|--------|
| M9 Device storage | Partial (thin) |
| M10 Native code and extensions | Partial (thin) |
| M11 Client-server boundary | Partial (thin) |
| M12 Compliance and store rules | Partial (thin) |
| M13 Accessibility and localization | Partial (mention only) |
| M14 Flags, experiments, analytics | Partial (thin) |
| M15 Device support | Partial (thin) |
| P1 Parity | Partial (thin) |
