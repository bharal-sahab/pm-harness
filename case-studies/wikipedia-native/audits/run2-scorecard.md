# Scorecard M1–M8 (wikipedia-run2)

Audit of `wikipedia-run2/pm/product/` against `wikipedia-ios` and `apps-android-wikipedia`. Citations in the knowledge base are relative to `.pilots/wikipedia/`. Code citations below use the same prefix.

---

## M1 Surfaces: Partial (thin)

**(1) What the knowledge base says**

- `platforms.md` **Surfaces**: "Two native apps: Wikipedia for iOS and Wikipedia for Android." iOS: "App target in `wikipedia-ios/Wikipedia.xcodeproj`, sources under `wikipedia-ios/Wikipedia/`". Android: "App module `apps-android-wikipedia/app/`".
- `platforms.md` **Native code and extensions**: "Targets include WMF framework, widgets, Continue Reading widget, notification service extension, stickers". Android: "Modules `:app`, `:analytics:testkitchen`, `:baselineprofile`".
- `platforms.md` **Releases and updates**: Android flavors `dev`, `alpha`, `beta`, `prod`, `fdroid`, `custom`. Prod "Google Play". F-Droid flavor.
- `platforms.md` **Platform differences** widgets row; `capabilities.md` **CAP-widgets**.
- `OVERVIEW.md` **Platforms and surfaces**: "Mobile. iOS app in `wikipedia-ios/`; Android app in `apps-android-wikipedia/`."

**(4) Facts the code shows that the knowledge base lacks**

- iOS ships three installable apps with distinct bundle IDs: production `org.wikimedia.wikipedia`, Alpha `org.wikimedia.wikipedia.tfbeta`, Experimental `org.wikimedia.wikipedia.tfalpha`. `wikipedia-ios/Wikipedia.xcodeproj/project.pbxproj:12044`, `:14667`, `:14081`.
- Continue Reading is a Today/Notification Center widget (`com.apple.widget-extension`), marked deprecated pending a home-screen rewrite. `wikipedia-ios/ContinueReadingWidget/Info.plist:29`, `wikipedia-ios/ContinueReadingWidget/WMFTodayContinueReadingWidgetViewController.swift:8`.
- Stickers are an iMessage payload provider (`com.apple.message-payload-provider`), not a home-screen surface. `wikipedia-ios/Wikipedia Stickers/Info.plist:25`.
- Android `prod` is documented as Play **and other third-party stores**; `custom` is a signed flavor whose channel string is injected (`customChannel`, default `zzz`). F-Droid and prod share package `org.wikipedia` (no suffix). `apps-android-wikipedia/AGENTS.md:15`, `apps-android-wikipedia/app/build.gradle:145`, `:149`, `apps-android-wikipedia/app/gradle.properties:1`.
- Android launcher shortcuts: Search, Continue reading, Random, Places. `apps-android-wikipedia/app/src/main/java/org/wikipedia/appshortcuts/AppShortcuts.kt:29`. iOS icon shortcuts: Random, Nearby, Search. `wikipedia-ios/Wikipedia/Code/AppDelegate.swift:77`.
- The Android reading-challenge widget is registered with label `@string/random_article_widget_name`. `apps-android-wikipedia/app/src/main/AndroidManifest.xml:447`.

**(5) Wrong statements**

- None that contradict the two-app claim. The Surfaces heading itself omits every extra surface; those appear only as names later.

---

## M2 Platform differences: Partial (full)

**(1) What the knowledge base says**

- `platforms.md` **Platform differences**: tab bars, Places, Search tab, native donate, push, visual editor, games, widgets. Table cites both repos.
- `capabilities.md` repeats per-capability **Platform differences** (Home/Places, Search vs history, visual editor, donate, games, widgets, YiR GPU check).
- `journeys/edit-an-article.md`: "iOS keeps visual editing in the app when the switch is on".
- `how-it-is-built.md`: "The two apps do not share UI code".

**(4) Facts the code shows that the knowledge base lacks**

- Article-tab caps differ: iOS default 500 (developer override 5); Android 100. `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Article Tabs/WMFArticleTabsDataController.swift:201`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/Constants.kt:46`. (Journeys mention this; the platforms table does not.)
- Maps: iOS Places uses the in-app Places controller; Android Places is MapLibre. `apps-android-wikipedia/AGENTS.md:35`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/places/PlacesFragment.kt:43`.
- After 24 hours away, iOS can reopen on Home; Android has no matching reset in the files checked. `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:24`, `:1457`.
- Offline reading: Android has "Prefer offline content" and explicit offline article copy; iOS falls back when the article is already saved. `apps-android-wikipedia/app/src/main/res/values/strings.xml:429`, `:470`, `wikipedia-ios/Wikipedia/Code/ArticleViewController.swift:1758`.
- iOS Search tab embeds reading history under the search field; Android Search tab *is* `HistoryFragment`. Both show history until the reader searches. `wikipedia-ios/Wikipedia/Code/SearchViewController.swift:659`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/navtab/NavTab.kt:24`.
- Android Year in Review also requires OpenGL ES 3.0. `apps-android-wikipedia/app/src/main/java/org/wikipedia/yearinreview/data/YearInReviewAvailability.kt:20`.

**(5) Wrong statements**

- `platforms.md` table **Visual editor** iOS "In-app when enabled", and `capabilities.md` **CAP-editing** "iOS visual editor is in-app when enabled", and `journeys/edit-an-article.md` "iOS keeps visual editing in the app": when visual mode is chosen, iOS opens Safari (`useSafari: true`) with `veaction=edit`. `wikipedia-ios/Wikipedia/Code/ArticleViewController+Editing.swift:73`, `:93`, `:110`.
- `platforms.md` **Search tab** "Search-first" on iOS: the root Search tab embeds history as the background view; the keyboard is not forced on first appearance of the root tab. `wikipedia-ios/Wikipedia/Code/SearchViewController.swift:501`, `:659`.

---

## M3 Release model: Partial (full)

**(1) What the knowledge base says**

- `platforms.md` **Releases and updates**: "Store builds only; no over-the-air binary updates." iOS schemes Wikipedia / Alpha / Experimental; Fastlane lanes; GitHub Actions V2 deploy workflows. Android flavors; prod Google Play; F-Droid; Fastlane `deploy`; Alpha APK from GitHub Actions on `main`.
- `platforms.md` **Store and regional rules**: App Store id, phased release; Play package, Beta, F-Droid.
- `open-questions.md` row 7: who may run production store deploys.
- `domain-glossary.md` **Alpha vs Beta**.

**(4) Facts the code shows that the knowledge base lacks**

- iOS production submit does not rebuild: `V2 Submit App Store` submits a TestFlight build already uploaded by `V2 Deploy Beta`. `wikipedia-ios/fastlane/Fastfile:377`, `wikipedia-ios/.github/workflows/v2_submit_appstore.yml:1`, `wikipedia-ios/docs/ci.md:137`.
- iOS hotfix path: `V2 Deploy Hotfix` uploads to **internal** TestFlight only. `wikipedia-ios/.github/workflows/v2_deploy_hotfix.yml:1`.
- Alpha iOS can build on Xcode Cloud or GitHub (`ALPHA_BUILDER`); default is Xcode Cloud. `wikipedia-ios/docs/ci.md:64`.
- Android Fastlane `deploy` runs `clean assembleRelease` then `upload_to_play_store` with no track, rollout, or flavor named in the lane. `apps-android-wikipedia/fastlane/Fastfile:25`.
- Android Alpha is a GitHub Release tagged `latest` (APK + commit hash), not a Play track. `apps-android-wikipedia/.github/workflows/android.yml:51`.
- Repo does not name who may ship; signing uses `~/.sign/signing.properties` and CI secrets. `apps-android-wikipedia/app/build.gradle:14`, `apps-android-wikipedia/.github/workflows/android.yml:29`.

**(5) Wrong statements**

- None that claim over-the-air binaries. "Store builds only" is incomplete: Android Alpha ships as a GitHub APK, and iOS Alpha/Experimental ship via TestFlight, not the public store.

---

## M4 Versions in the wild: Partial (thin)

**(1) What the knowledge base says**

- `platforms.md` **Versions in the wild**: iOS marketing version `0.0.0` until CI stamps `YYYY.MM.DD`; `CFBundleVersion`; YiR uses `yirMinAppVersion` against App Store build number. Android `versionCode` 50626; `versionName` `{code}-{flavor}-{date}`; YiR compares `yirMinAppVersion` to `VERSION_CODE`; "Alpha builds can check for updates".
- `capabilities.md` **CAP-year-in-review**: version gate.
- `platforms.md` **Device and OS support**: iOS 17.6; Android minSdk 24, targetSdk 37.

**(4) Facts the code shows that the knowledge base lacks**

- iOS `yirMinAppVersion` applies only to the App Store bundle `org.wikimedia.wikipedia` with build number > 0. Alpha, Experimental, and local builds skip the gate. `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Year In Review/WMFYearInReviewDataController.swift:77`.
- If `yirMinAppVersion` is missing, both apps hide Year in Review (`Int.max` / `Int.MAX_VALUE`). `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Year In Review/WMFYearInReviewDataController.swift:68`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/yearinreview/data/YearInReviewAvailability.kt:27`.
- Android Alpha update check compares GitHub `rev-hash.txt` to the last seen commit, at most once a day, and if a new hash appears posts a notification that opens the GitHub APK. Needs `POST_NOTIFICATIONS`. `apps-android-wikipedia/app/src/main/java/org/wikipedia/alphaupdater/AlphaUpdateChecker.kt:27`, `:52`, `:73`.
- No in-app forced or suggested store-update flow was found in either app (no Play In-App Updates, no App Store prompt). Minimum **app** version in product terms is the YiR remote-config gate, not a launch block.
- iOS CI stamps the same `YYYY.MM.DD` into widgets, stickers, NSE, and Continue Reading plists. `wikipedia-ios/ci_scripts/ci_pre_xcodebuild.sh:19`.
- Android `dev` points Meta-Wiki and EventGate at beta hosts. `apps-android-wikipedia/app/build.gradle:128`.

**(5) Wrong statements**

- None on the version-string facts. "Alpha builds can check for updates" is true but omits that this is Alpha-only, hash-based, and notification-gated.

---

## M5 Permissions: Partial (thin)

**(1) What the knowledge base says**

- `platforms.md` **Permissions**: iOS location and photo library strings; Experimental camera and microphone for "Opt-in user testing"; Places prompts if location is off. Android: Internet, network state, location (optional), notifications, wake lock, boot completed; Places requests fine/coarse; deny shows `places_permissions_denied`.
- `capabilities.md` **CAP-places** errors: iOS prompt / Settings; Android deny message.
- `capabilities.md` **CAP-notifications**: "Notifications permission denied | Inbox may still work; push does not (likely)".

**(4) Facts the code shows that the knowledge base lacks**

- Android also declares `WRITE_EXTERNAL_STORAGE` (max SDK 28), account permissions (max SDK 22), and `VIBRATE`. Saving a gallery image asks for storage on API < 29; deny shows `gallery_save_image_write_permission_rationale`. `apps-android-wikipedia/app/src/main/AndroidManifest.xml:15`, `:19`, `:30`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/gallery/GalleryItemFragment.kt:66`.
- Android `POST_NOTIFICATIONS` is requested after onboarding, when logged in, at most hourly, from `NotificationPresenter`; also from games, recommended lists. Deny: notifications are not posted. `apps-android-wikipedia/app/src/main/java/org/wikipedia/notifications/NotificationPresenter.kt:51`, `:132`.
- iOS push permission is asked from Settings and from the notifications inbox, not at first launch. Denied: Settings path refreshes as not granted; inbox still exists. `wikipedia-ios/Wikipedia/Code/SettingsCoordinator.swift:676`, `wikipedia-ios/Wikipedia/Code/NotificationsCenterViewController.swift:1036`, `wikipedia-ios/Wikipedia/Code/WMFNotificationsController.m:77`.
- iOS Places asks once on first visit; later visits skip the alert. If already denied, Enable opens system Settings. Cancel runs a default search. `wikipedia-ios/Wikipedia/Code/PlacesViewController.swift:240`, `:1355`, `:1361`.
- iOS photo-library usage strings are present, but no `PHPhotoLibrary` / `UIImageWriteToSavedPhotosAlbum` call was found in app sources. Year in Review share explicitly excludes Save to Camera Roll. `wikipedia-ios/Wikipedia/Wikipedia-Info.plist:86`, `wikipedia-ios/WikipediaUnitTests/Code/YearInReviewSlideViewModelFactoryTests.swift:1214`.
- Experimental camera/microphone strings exist; no `AVCapture` usage was found in Swift sources. `wikipedia-ios/Wikipedia/Experimental-Info.plist:80`.

**(5) Wrong statements**

- `capabilities.md` **CAP-notifications** deny outcome is marked "likely" and cites only the Android manifest, which does not describe deny behavior.
- `platforms.md` Android permission list omits storage, accounts, and vibrate, which the same manifest declares.

---

## M6 Push notifications: Partial (thin)

**(1) What the knowledge base says**

- `platforms.md` **Push notifications**: iOS `aps-environment`; NSE fills body, fallback "New activity on Wikipedia"; logout unsubscribes Echo. Android: FCM in `src/extra`; `check-echo` schedules a poll; if push is off, poll while logged in; F-Droid removes the FCM service.
- `capabilities.md` **CAP-notifications**: inbox and push; F-Droid stubs; APNs + NSE.
- `journeys/log-in.md`: Android starts notification poll after login.

**(4) Facts the code shows that the knowledge base lacks**

- iOS registers for remote notifications at launch, before the user grants alert permission. Echo subscribe happens after the user opts in. `wikipedia-ios/Wikipedia/Code/AppDelegate.swift:44`, `wikipedia-ios/Wikipedia/Code/WMFNotificationsController.m:106`.
- NSE only enriches the body when the payload body equals the current Echo model version; otherwise it uses the fallback. Talk-page pushes get a bundled subtitle/body. Badge is updated. `wikipedia-ios/NotificationServiceExtension/NotificationService.swift:31`, `:61`, `:89`.
- iOS tap on an Echo push opens Notifications Center; a local `dailyTopRead` tap opens Home then that destination. Foreground Echo pushes refresh the inbox and show banner + list. `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:1946`, `:1969`, `:2000`.
- Android creates two channel groups and many channels (talk, mention, revert, login fail, games, weekly most-read, sync, alpha checker, and others). `apps-android-wikipedia/app/src/main/java/org/wikipedia/notifications/NotificationCategory.kt:26`.
- Android poll interval is 10 minutes (1 minute on `dev`). Boot restarts the poll. Push is "in use" only with Play Services, a token, and a successful Echo subscribe. `apps-android-wikipedia/app/src/main/res/values/dimens.xml:65`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/notifications/NotificationPollBroadcastReceiver.kt:56`, `apps-android-wikipedia/app/src/extra/java/org/wikipedia/push/WikipediaFirebaseMessagingService.kt:60`.
- FCM payload is a wake-up (`checkEchoV1`) that schedules a poll; the service comment says they do not use the notification payload. `apps-android-wikipedia/app/src/extra/java/org/wikipedia/push/WikipediaFirebaseMessagingService.kt:28`.

**(5) Wrong statements**

- `platforms.md` "Android: FCM in `src/extra`": the service class is implemented under `src/extra` for Play flavors, but the service is declared in the **main** manifest and removed only in the F-Droid overlay. `apps-android-wikipedia/app/src/main/AndroidManifest.xml:482`, `apps-android-wikipedia/app/src/fdroid/AndroidManifest.xml:13`.

---

## M7 Deep links: Partial (thin)

**(1) What the knowledge base says**

- `platforms.md` **Links into the app**: iOS schemes `wikipedia` and `wikipedia-official`; associated domains `*.wikipedia.org`; documented links article, content, explore, history, places, saved; wiki `action=history` opens article revision history. Android App Links `https://*.wikipedia.org/wiki/` with `autoVerify`; `wikipedia://`; share/process-text opens Search.
- `integrations.md` **Public interfaces**: deep links open articles and a few tabs.
- `open-questions.md` row 6: `wikipedia://history` vs router `action=history`.
- `journeys/find-and-read-article.md`: trigger includes opening a Wikipedia link.

**(4) Facts the code shows that the knowledge base lacks**

- iOS associated domains also include `wikipedia.org` (no wildcard), beta labs hosts, `webcredentials`, and `activitycontinuation`. `wikipedia-ios/Wikipedia/Wikipedia.entitlements:8`.
- iOS scheme handler maps hosts `content`, `explore`/`home`, `places`, `saved`, `activity` (with `collectPrize` / `join` / `appStoreEvent`), `search`, `random`. Host `history` is not handled. `wikipedia-ios/Wikipedia/Code/NSUserActivity+WMFExtensions.m:114`.
- iOS router also opens talk, user talk, diffs, login, watchlist, reading-list import, and On this day from wiki URLs. `wikipedia-ios/WMF Framework/Router.swift:5`.
- Android App Links also match `http` and `https`, plus `/zh.*` and `/sr.*` path patterns. `apps-android-wikipedia/app/src/main/AndroidManifest.xml:123`.
- Android `wikipedia://` links are rewritten to `https` and opened in `PageActivity`. `veaction=edit` leaves the app for the visual editor. Non-language subdomains (donate, thankyou) go to the browser, except a completed donation return. `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/PageActivity.kt:557`, `:570`, `:623`.
- Android `Special:ReadingLists?limport=` opens a reading-list import preview. `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/PageActivity.kt:613`.

**(5) Wrong statements**

- `platforms.md` lists documented iOS link `history` (`wikipedia://history`) as a handled link. The scheme handler has no `history` host. `wikipedia-ios/docs/url_schemes.md:11`, `wikipedia-ios/Wikipedia/Code/NSUserActivity+WMFExtensions.m:114`. (`open-questions.md` already flags this.)
- `platforms.md` Android "App Links for `https://*.wikipedia.org/wiki/`" omits `http` and the zh/sr path patterns on the same filter.

---

## M8 Offline and lifecycle: Partial (full)

**(1) What the knowledge base says**

- `platforms.md` **App lifecycle and offline**: iOS scene lifecycle; background refresh every 3 hours and a database housekeeper; saved articles readable offline; after 24 hours away, launch shows Home. Android `ConnectionStateMonitor`; saved pages via `SavedPageSyncService`; recurring tasks refresh remote config.
- `capabilities.md` **CAP-article-reading**: Android offline notices; iOS saved-copy fallback. **CAP-saved-lists**: download for offline. **CAP-home-feed**: 24-hour Home.
- `journeys/find-and-read-article.md` and **save-to-reading-list.md**: offline and download.
- `data-model.md` **Offline object**.

**(4) Facts the code shows that the knowledge base lacks**

- Android download of saved pages can be limited to Wi-Fi, and can be turned off entirely. Forced-save pages still download. Sync is skipped while reading-list sync is running. `apps-android-wikipedia/app/src/main/java/org/wikipedia/savedpages/SavedPageSyncService.kt:51`.
- Android recurring tasks run from `BaseActivity` resume, not only at process start: remote config, daily event, talk/category cleanup, recommended lists; Alpha update checker on Alpha. `apps-android-wikipedia/app/src/main/java/org/wikipedia/activity/BaseActivity.kt:170`.
- iOS background refresh can also schedule local daily top-read notifications when that developer flag is on. Housekeeper does not require network. `wikipedia-ios/Wikipedia/Code/AppDelegate.swift:136`, `:91`.
- iOS 24-hour Home reset is skipped if the reader chose to open on the Search tab, or if a deep link / shortcut is pending. `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:1115`, `:1457`.
- iOS article load uses cache (`returnCacheDataElseLoad` when restoring). Unsaved load failure shows the empty view. `wikipedia-ios/Wikipedia/Code/ArticleViewController.swift:743`, `:1758`.
- Android going online/offline is tracked in `ConnectionStateMonitor` from `WikipediaApp.onCreate`. `apps-android-wikipedia/app/src/main/java/org/wikipedia/WikipediaApp.kt:155`. Poor-network retry copy exists (`card_offline_error_retry`). `apps-android-wikipedia/app/src/main/res/values/strings.xml:26`.

**(5) Wrong statements**

- `platforms.md` "Recurring tasks refresh remote config" cites `RecurringTasksExecutor.kt`, which is correct, but those tasks are started from activity resume (`BaseActivity`), not named in the lifecycle section.
- `platforms.md` iOS "Saved articles can be read offline" cites `SavedArticlesFetcher.swift`, which downloads saved pages; it does not by itself describe the article-view fallback.

---

## Citation spot-check (`platforms.md`, 8 citations across sections)

| # | Section | Citation | Sentence (short) | Result |
|---|---------|----------|------------------|--------|
| 1 | Surfaces | `wikipedia-ios/README.md` | App target / Wikipedia scheme | **supported** (README:18 names `Wikipedia.xcodeproj` and the Wikipedia scheme) |
| 2 | Platform differences | `wikipedia-ios/Wikipedia/Code/TabBarCoordinator.swift` | Root tabs Home, Places, Saved, Activity, Search | **supported** (lines 29–33) |
| 3 | Platform differences | `apps-android-wikipedia/app/src/main/java/org/wikipedia/navtab/NavTab.kt` | Search tab is history-first | **supported** (`SEARCH` builds `HistoryFragment`, line 24) |
| 4 | Releases and updates | `wikipedia-ios/fastlane/Fastfile` | Named lanes including phased App Store submit | **supported** (`internal_beta` :69, `submit_for_review` phased :307) |
| 5 | Versions in the wild | `wikipedia-ios/Wikipedia/Wikipedia-Info.plist` | Marketing version `0.0.0` until CI stamps | **supported** (`CFBundleShortVersionString` = `0.0.0`, lines 48–49) |
| 6 | Permissions | `wikipedia-ios/Wikipedia/Code/PlacesViewController.swift` | Places prompts if location is off | **supported** (lines 240–243, 1347) |
| 7 | Push notifications | `wikipedia-ios/NotificationServiceExtension/NotificationService.swift` | Fallback "New activity on Wikipedia" | **supported** (line 19) |
| 8 | Links into the app | `wikipedia-ios/docs/url_schemes.md` | Documented links include history | **unsupported** as app behavior: the doc lists `wikipedia://history` (line 11), but the scheme handler never maps host `history` (`NSUserActivity+WMFExtensions.m:114`). The citation supports what the *docs* say, not what the app opens. |

Spot-check tally: 7 supported, 1 unsupported (docs vs runtime). No off-by-N line citations in this sample (`platforms.md` cites files without line numbers).

# Audit scorecard: M9–M15 and P1

Knowledge base: `.pilots/wikipedia-run2/pm/product/`
Code: `.pilots/wikipedia/wikipedia-ios` and `.pilots/wikipedia/apps-android-wikipedia`
Citations below are relative to `.pilots/wikipedia/`.

## M9 Device storage: Partial (thin)

**(1) What the knowledge base says**

- `platforms.md` / **Data on the device**: “**iOS:** Core Data, UserDefaults, file cache, Keychain credentials, app group for widgets … Logout clears keychain password and cookies.” “**Android:** Room `wikipedia.db`, SharedPreferences via `Prefs.kt`, AccountManager for the login … Logout removes the account.”
- `data-model.md` / **Where the data lives**: “iOS uses Core Data (`Wikipedia` model, `WMFData` model, article cache) plus Keychain for credentials … Android uses Room (`wikipedia.db`) and SharedPreferences.”
- `open-questions.md` row 4 and `journeys/log-in.md` / **Open questions**: “What does iOS keep on device after logout besides clearing the keychain password?”

**(4) Facts the code shows that the knowledge base lacks**

- iOS logout turns reading-list sync off and leaves local lists in place, then asks whether to keep synced articles on the device. `wikipedia-ios/Wikipedia/Code/MWKDataStore.m:1062`, `wikipedia-ios/Wikipedia/Code/UIViewController+Extensions.swift:249`, `wikipedia-ios/WMFLocalizations/Sources/WMFNativeLocalizations/CommonStrings.swift:302`
- Android logout removes the AccountManager account, clears cookies, deletes all Room notifications, and strips Year in Review editing stats. Reading lists and history stay in `wikipedia.db`. `apps-android-wikipedia/app/src/main/java/org/wikipedia/WikipediaApp.kt:260`
- Android Auto Backup is on and includes only `wikipedia.db`. SharedPreferences, AccountManager, and downloaded saved-page files are outside that backup rule. `apps-android-wikipedia/app/src/main/AndroidManifest.xml:65`, `apps-android-wikipedia/app/src/main/res/xml/full_backup_rules.xml:2`
- iOS excludes the legacy `sites` article-cache folder from backup. Keychain items use `kSecAttrAccessibleAfterFirstUnlock`. `wikipedia-ios/Wikipedia/Code/MWKDataStore.m:753`, `wikipedia-ios/Wikipedia/Code/WMFKeychainCredentials.swift:130`
- iOS stores more than the two Core Data models named in the knowledge base: also `ArticleData`, `RemoteNotifications`, `Cache`, `PersistentCache`, and `EventPlatformEvents`. Widgets and the notification extension share JSON files through the app group. `wikipedia-ios/Wikipedia.xcodeproj/project.pbxproj:15973`, `wikipedia-ios/WMFData/Sources/WMFData/Store/WMFSharedContainerCache.swift:8`
- Android also keeps some Home feed settings in DataStore, separate from `Prefs.kt`. `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/SettingsRepository.kt:10`

**(5) Wrong statements**

- `platforms.md` / **Data on the device**: “Logout clears keychain password and cookies.” Incomplete as a product answer: logout also stops list sync and leaves saved lists unless the reader chooses delete. `wikipedia-ios/Wikipedia/Code/MWKDataStore.m:1062`
- `platforms.md` / **Data on the device**: “Logout removes the account.” Incomplete: Android also deletes the notification inbox and clears cookies. `apps-android-wikipedia/app/src/main/java/org/wikipedia/WikipediaApp.kt:271`

## M10 Native code and extensions: Partial (thin)

**(1) What the knowledge base says**

- `platforms.md` / **Native code and extensions**: “**iOS:** Targets include WMF framework, widgets, Continue Reading widget, notification service extension, stickers … Local packages WMFData, WMFComponents.” “**Android:** Modules `:app`, `:analytics:testkitchen`, `:baselineprofile` … Test Kitchen is not yet wired into the app.”
- `how-it-is-built.md` / **The building blocks**: WMFData is the “iOS networking and storage layer”; WMFComponents is “Shared iOS UI”; Android `app` is “Almost all Android product code.”
- `how-it-is-built.md` / **Technical terms you will hear**: “**Test Kitchen:** analytics/experiment library; on Android it is not yet in the app.”

**(4) Facts the code shows that the knowledge base lacks**

- iOS also ships local packages `WMFLocalizations` (UI strings and Translatewiki strings) and `WMFTestKitchen` (analytics and experiments). `wikipedia-ios/WMFLocalizations/Package.swift:7`, `wikipedia-ios/WMFTestKitchen/Package.swift:7`, `wikipedia-ios/Wikipedia.xcodeproj/project.pbxproj:5862`
- Product app targets are Wikipedia, Alpha, and Experimental. Shared code for the app and extensions lives in the WMF framework. Command-line targets `localization` and `languages` update strings and Wikipedia language lists. `wikipedia-ios/Wikipedia.xcodeproj/project.pbxproj:8637`, `wikipedia-ios/README.md:75`
- Continue Reading is its own widget extension, separate from the main Widgets bundle. Stickers are an iMessage sticker pack. `wikipedia-ios/ContinueReadingWidget/Info.plist:10`, `wikipedia-ios/Wikipedia.xcodeproj/project.pbxproj:8292`
- Android `:app` already depends on `:analytics:testkitchen`, and Year in Review, widgets, login, and onboarding call `TestKitchenAdapter`. `apps-android-wikipedia/app/build.gradle:197`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/analytics/testkitchen/TestKitchenAdapter.kt:36`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/yearinreview/presentation/YearInReviewActivity.kt:58`
- `:baselineprofile` is a startup-performance module, not a user-facing feature. `apps-android-wikipedia/settings.gradle.kts:23`
- iOS WMFData’s job is networking, persistence, and caching for features; WMFComponents holds shared SwiftUI, including donate, games, and history. `wikipedia-ios/AGENTS.md:6`

**(5) Wrong statements**

- `platforms.md`, `how-it-is-built.md`, `OVERVIEW.md` / **Coverage and confidence**, and `open-questions.md` row 8: Android Test Kitchen is “not yet in the app” / “not yet wired.” The app module implements Test Kitchen and sends experiment events. `apps-android-wikipedia/AGENTS.md:8` is stale relative to `apps-android-wikipedia/app/build.gradle:197` and `apps-android-wikipedia/app/src/main/java/org/wikipedia/yearinreview/presentation/YearInReviewActivity.kt:58`.
- `how-it-is-built.md` cites `wikipedia-ios/WMFComponents/README.md` for “Donate, games, history screens.” That README is a one-line stub. The screens live under `wikipedia-ios/WMFComponents/Sources/WMFComponents/Components/`.

## M11 Client-server boundary: Partial (thin)

**(1) What the knowledge base says**

- `how-it-is-built.md` / **The big picture**: “Each app talks to Wikipedia, Wikidata, Commons, and donate.wikimedia.org.”
- `how-it-is-built.md` / **The building blocks**: “Page Content Service: Server that returns article HTML. Article layout changes may be server-side.”
- `integrations.md` / **Third-party services**: MediaWiki APIs, PCS, Wikidata, Commons, donate config.
- `open-questions.md` rows 1, 3, 5, and 9 send several server-message and fallback questions to engineering.

**(4) Facts the code shows that the knowledge base lacks**

- Reading-list caps are server rules. iOS reads `readinglists-config` from Meta siteinfo (`maxListsPerUser`, `maxEntriesPerList`) and falls back to 100 / 5000. Android hard-codes 100 / 5000 in the client. `wikipedia-ios/Wikipedia/Code/MWKDataStore.m:908`, `wikipedia-ios/Wikipedia/Code/ReadingListsController.swift:860`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/Constants.kt:44`
- Feature switches come from the Page Content Service path `feed/configuration` in production. Staging iOS reads `test.wikipedia.org` `MediaWiki:AppsFeatureConfig.json`. `wikipedia-ios/WMFData/Sources/WMFData/Extensions/URL+API.swift:125`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/dataclient/RestService.kt:232`
- Donation amounts, Apple Pay / Google Pay country lists, and email-opt-in countries come from `donate.wikimedia.org` `MediaWiki:AppsDonationConfig.json`. The apps enforce those lists locally. `apps-android-wikipedia/app/src/main/java/org/wikipedia/dataclient/donate/DonationConfigHelper.kt:17`, `wikipedia-ios/Wikipedia/Code/DonateCoordinator.swift:470`
- If Apple Pay is unavailable for the country or device, iOS opens the web donation flow. If Google Pay is unavailable, Android does the same. `wikipedia-ios/Wikipedia/Code/DonateCoordinator.swift:203`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/donate/DonateDialog.kt:79`
- Wiki protection, abuse filters, captcha, and login failure text come from MediaWiki. Android shows the abuse-filter wiki message. `apps-android-wikipedia/app/src/main/java/org/wikipedia/edit/EditSectionActivity.kt:458`
- Year in Review collective stats, active dates, hide-country lists, and min app version are remote-config values. The apps decide whether to show the entry point. `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Year In Review/WMFYearInReviewDataController.swift:66`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/yearinreview/data/YearInReviewAvailability.kt:26`

**(5) Wrong statements**

- `capabilities.md` / **CAP-saved-lists**: “Default max 100 lists and 5000 articles per list on both apps.” iOS treats those numbers as fallbacks until Meta siteinfo supplies `readinglists-config`. `wikipedia-ios/Wikipedia/Code/MWKDataStore.m:946`
- `open-questions.md` row 5: “If Apple Pay is off for a country, does iOS always fall back to web donate?” The code falls back to the web donation URL when the native form cannot be built. `wikipedia-ios/Wikipedia/Code/DonateCoordinator.swift:203`

## M12 Compliance and store rules: Partial (thin)

**(1) What the knowledge base says**

- `platforms.md` / **Store and regional rules**: App Store id, phased release, privacy manifest APIs, Apple Pay country list, Year in Review hide-by-country; Play / Beta / F-Droid packages; Google Pay country list.
- `integrations.md` / **Third-party services**: Apple Pay merchant, Google Pay, F-Droid stubs.
- `journeys/donate.md` / **Business rules**: min/max amounts and country lists from donation config.
- `open-questions.md` row 7: who may run production store deploys.

**(4) Facts the code shows that the knowledge base lacks**

- Neither app uses StoreKit in-app purchase or Google Play Billing. Donations go through Apple Pay / Google Pay or the web form. A search of the iOS tree finds no `StoreKit` / `SKPayment`; Android has no `BillingClient`.
- iOS Apple Pay form states “Apple is not in charge of raising money for this purpose” and shows the Wikimedia donor-privacy fine print. `wikipedia-ios/Wikipedia/Code/DonateCoordinator.swift:522`
- Some countries require an email opt-in on the donate form. `wikipedia-ios/WMFComponents/Sources/WMFComponents/Components/Donate Form/WMFDonateViewModel.swift:290`, `apps-android-wikipedia/app/src/extra/java/org/wikipedia/donate/GooglePayViewModel.kt:58`
- Year in Review can hide donate in listed countries on both apps. `wikipedia-ios/WMFData/Sources/WMFData/Models/Developer Settings/WMFFeatureConfigResponse.swift:42`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/yearinreview/data/YearInReviewRepository.kt:55`
- iOS declares `ITSAppUsesNonExemptEncryption` false (export compliance). `wikipedia-ios/Wikipedia/Wikipedia-Info.plist:70`
- Both apps show a Data & Privacy onboarding screen that says usage data is anonymous and links the privacy policy and terms. `wikipedia-ios/Wikipedia/Localizations/en.lproj/Localizable.strings:150`, `apps-android-wikipedia/app/src/main/res/values/strings.xml:1357`

**(5) Wrong statements**

- None that directly contradict store or payment code. The gap is omission: the knowledge base never states that donations are not store in-app purchases.

## M13 Accessibility and localization: Partial (mention only)

**(1) What the knowledge base says**

- `capabilities.md` / **CAP-settings**: “Choose Wikipedia languages, color theme, text size, and which feed cards appear.” “Translation needs at least 2 languages on Android.”
- `OVERVIEW.md` / **Coverage and confidence**: “Skipped tests, baseline profiles, Android Test Kitchen (not in the app yet), and localization dumps.”
- `journeys/edit-an-article.md` mentions a VoiceOver announcement on iOS network error. There is no accessibility section and no translation-workflow section.

**(4) Facts the code shows that the knowledge base lacks**

- iOS strings go through Translatewiki: developers add keys, Translatewiki opens a PR, CI syncs into `WMFLocalizations`. `wikipedia-ios/docs/localization.md:138`
- iOS language variants are maintained by hand in `wikipedia-language-variants.json` and `MediaWikiAcceptLanguageMapping.json`. Android variants live in `preference_language_variants`. `wikipedia-ios/docs/languages.md:5`, `wikipedia-ios/Wikipedia/Code/wikipedia-language-variants.json:1`, `apps-android-wikipedia/app/src/main/res/values/languages_list.xml:1543`
- iOS `knownRegions` lists well over 100 UI locales. Android ships a `values-*` folder per translated UI language and `supportsRtl`. `wikipedia-ios/Wikipedia.xcodeproj/project.pbxproj:8488`, `apps-android-wikipedia/app/src/main/AndroidManifest.xml:68`
- iOS hides the suggested-edits feed card when VoiceOver is running, when the user has 50 or fewer edits, or when the user is blocked. `wikipedia-ios/Wikipedia/Code/WMFSuggestedEditsContentSource.m:47`
- Both apps let the reader change article text size. iOS also follows Dynamic Type and caps some game UI at extra-extra-extra-large. `wikipedia-ios/Wikipedia/Code/NSUserDefaults+WMFApplicationDefaults.swift:49`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/Prefs.kt:153`, `wikipedia-ios/Wikipedia/Code/WMFDailyGameExploreCell.swift:90`
- Android treats TalkBack-style touch exploration as accessibility enabled. `apps-android-wikipedia/app/src/main/java/org/wikipedia/util/DeviceUtil.kt:120`

**(5) Wrong statements**

- `OVERVIEW.md` skipped “localization dumps,” but the product still needs the Translatewiki workflow, variant files, and UI-language coverage. Those facts are in the repos and are not dumps.

## M14 Flags, experiments, analytics: Partial (thin)

**(1) What the knowledge base says**

- `integrations.md` / **Feature flags and configuration**: table of `visualEditorEnabled`, semantic search, `disableReadingListSync`, Year in Review, Discover, donation reminder, Android notification experiments.
- `how-it-is-built.md` / **What makes changes easy or hard here**: “Remote config can ship or hide Year in Review, visual editor, and search experiments without a store release.”
- `how-it-is-built.md` / **Technical terms**: Test Kitchen “on Android it is not yet in the app.”
- `open-questions.md` row 8: “Is Test Kitchen already sending events from the iOS app in production?”

**(4) Facts the code shows that the knowledge base lacks**

- Wikimedia editors control the remote JSON. Apps fetch it on a timer (iOS every 3 hours, Android every 6 hours or on version change) and keep the last copy if a fetch fails. `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:25`, `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Developer Settings/WMFDeveloperSettingsDataController.swift:525`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/RemoteConfigRefreshTask.kt:16`
- iOS assigns readers to named experiments in `WMFExperimentsDataController` (Discover, donation reminder, semantic search, Year in Review cards, and others). Android assigns buckets in `ABTest` subclasses and reports exposure through Test Kitchen. `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Experiments/WMFExperimentsDataController.swift:38`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/analytics/ABTest.kt:16`
- Both apps have in-app Developer Settings that can force experiments, Year in Review, and analytics destinations. `wikipedia-ios/Wikipedia/Code/ProfileCoordinator.swift:207`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/dev/DeveloperSettingsFragment.kt:20`
- iOS Test Kitchen marks App Store builds as `prod` and TestFlight / Alpha / Experimental as `dev`. `wikipedia-ios/WMF Framework/TestKitchenAdapter.swift:32`
- Android remote config also gates Read Aloud (`readAloudLeadSectionEnabled`) and notification experiments by language. `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/RemoteConfig.kt:61`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/feed/readaloud/ReadAloudLeadSectionABTest.kt:24`
- Android `disableReadingListSync` is an `androidv1` key. iOS still has a method that reads `disableReadingListSync`, but the current remote-config refresh path does not call it. `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/RemoteConfig.kt:37`, `wikipedia-ios/Wikipedia/Code/MWKDataStore.m:940`

**(5) Wrong statements**

- Same Test Kitchen claim as M10: Android Test Kitchen is in the shipping app. `apps-android-wikipedia/app/build.gradle:197`
- `capabilities.md` / **CAP-saved-lists** and `journeys/save-to-reading-list.md`: “Remote config can disable reading-list sync on Android.” That is true for Android. It is not documented that iOS currently refreshes feature config without applying that kill switch. `wikipedia-ios/Wikipedia/Code/MWKDataStore.m:921`

## M15 Device support: Partial (full)

**(1) What the knowledge base says**

- `platforms.md` / **Device and OS support**: “**iOS:** Deployment target 17.6; iPhone and iPad (`TARGETED_DEVICE_FAMILY` 1,2) … Xcode 16+.” “**Android:** minSdk 24, targetSdk 37 … Tablet dimens under `values-sw600dp`.”
- `OVERVIEW.md` / **In one paragraph**: “phone or tablet.”

**(4) Facts the code shows that the knowledge base lacks**

- minSdk 24 means Android 7.0. targetSdk 37 is the compile/target API in this checkout. `apps-android-wikipedia/app/build.gradle:45`
- Android also has 10-inch tablet dimens (`values-sw720dp`) and landscape dimens, plus Samsung multi-window metadata. `apps-android-wikipedia/app/src/main/res/values-sw720dp/dimens.xml:1`, `apps-android-wikipedia/app/src/main/AndroidManifest.xml:75`
- iOS reports form factor Phone vs Tablet to analytics. iPad Settings uses a large title on regular width on iOS 18. `wikipedia-ios/Wikipedia/Code/WikipediaAppUtils.m:17`, `wikipedia-ios/Wikipedia/Code/SettingsTabViewController.swift:193`
- Year in Review on Android is hidden on devices without OpenGL ES 3.0. `apps-android-wikipedia/app/src/main/java/org/wikipedia/yearinreview/data/YearInReviewAvailability.kt:20`
- Local Swift packages target iOS 17 (WMFData, WMFComponents, WMFTestKitchen) or iOS 16 (WMFLocalizations), while the app deployment target is 17.6. `wikipedia-ios/WMFData/Package.swift:8`, `wikipedia-ios/WMFLocalizations/Package.swift:9`
- Widgets and the main app share the same 17.6 deployment target and iPhone+iPad device family. `wikipedia-ios/Wikipedia.xcodeproj/project.pbxproj:11575`

**(5) Wrong statements**

- None on the version numbers. The knowledge base cites 17.6, minSdk 24, targetSdk 37, and iPhone+iPad correctly.

## P1 Parity: Partial (full)

**(1) What the knowledge base says**

- `platforms.md` / **Platform differences**: table of tabs, Places, Search, native donate, push, visual editor, games, widgets.
- `capabilities.md`: each capability has an **iOS / Android** pair and a **Platform differences** line.
- There is no single feature-by-feature parity page that a PM can scan.

**(4) Facts the code shows that the knowledge base lacks**

- Visual editor on iOS, when remote config enables it, opens Safari (`veaction=edit`), the same pattern as Android’s external browser. `wikipedia-ios/Wikipedia/Code/ArticleViewController+Editing.swift:73`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/PageActivity.kt:501`
- Read Aloud of the lead section exists on Android behind remote config and an A/B test. iOS has no matching feature in this checkout. `apps-android-wikipedia/app/src/main/java/org/wikipedia/feed/readaloud/ReadAloudLeadSectionABTest.kt:24`
- Article-tab caps differ: iOS default 500, Android 100. `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Article Tabs/WMFArticleTabsDataController.swift:201`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/Constants.kt:46`
- iOS Continue Reading widget is a separate extension. Android widgets are Search, Featured page, and Reading challenge. `wikipedia-ios/ContinueReadingWidget/Info.plist:10`, `apps-android-wikipedia/app/src/main/AndroidManifest.xml:418`
- Temporary accounts expire after 90 days on both apps. The knowledge base cites only Android. `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:1080`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/auth/AccountUtil.kt:27`
- Suggested edits exist on both apps. iOS shows the feed card only for a permanent account with more than 50 edits and VoiceOver off. `wikipedia-ios/Wikipedia/Code/WMFSuggestedEditsContentSource.m:39`, `apps-android-wikipedia/app/src/main/AndroidManifest.xml:156`

**(5) Wrong statements**

- `platforms.md` / **Platform differences**, `capabilities.md` / **CAP-editing**, and `journeys/edit-an-article.md`: “iOS visual editor is in-app when enabled.” iOS opens the visual editor in Safari. `wikipedia-ios/Wikipedia/Code/ArticleViewController+Editing.swift:93`
- `platforms.md` visual-editor row cites `wikipedia-ios/Wikipedia/Code/ArticleViewController+Editing.swift` for an in-app editor. That file calls `presentVisualEditorInBrowser`.

## Parity table (10 user-facing features, from code)

| Feature | iOS (code) | Android (code) | Knowledge base correct? |
|---------|------------|----------------|-------------------------|
| Places / nearby | Yes, root tab `wikipedia-ios/Wikipedia/Code/TabBarCoordinator.swift:30` | Yes, More menu `apps-android-wikipedia/app/src/main/java/org/wikipedia/navtab/MenuNavTabDialog.kt` | Yes |
| Reading lists + sync | Yes `wikipedia-ios/Wikipedia/Code/ReadingListsController.swift` | Yes `apps-android-wikipedia/app/src/main/java/org/wikipedia/readinglist/sync/ReadingListSyncAdapter.kt` | Yes, except list limits treated as fixed on iOS |
| Visual editor | Yes, Safari when `visualEditorEnabled` `wikipedia-ios/Wikipedia/Code/ArticleViewController+Editing.swift:73` | Yes, external browser when chosen `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/PageActivity.kt:501` | No: iOS described as in-app |
| Suggested edits | Yes, gated feed card `wikipedia-ios/Wikipedia/Code/WMFSuggestedEditsContentSource.m:47` | Yes `apps-android-wikipedia/app/src/main/java/org/wikipedia/suggestededits/SuggestionsActivity.kt` | Partial: mentioned, gates missing |
| Which Came First game | Yes `wikipedia-ios/WMFComponents/Sources/WMFComponents/Components/Games/Which Came First/Core/WMFWhichCameFirstView.swift` | Yes, plus Games hub `apps-android-wikipedia/app/src/main/java/org/wikipedia/games/GamesHubActivity.kt` | Yes |
| Year in Review | Yes, remote-config gated `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Year In Review/WMFYearInReviewDataController.swift:66` | Yes, plus OpenGL ES 3.0 check `apps-android-wikipedia/app/src/main/java/org/wikipedia/yearinreview/data/YearInReviewAvailability.kt:20` | Yes |
| Home-screen widgets | Yes, different set including Continue Reading `wikipedia-ios/Widgets/Extension/Widgets.swift:8` | Yes, Search / Featured / Reading challenge `apps-android-wikipedia/app/src/main/AndroidManifest.xml:418` | Yes |
| Temporary accounts | Yes, 90-day toast `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:1080` | Yes, 90-day expiry `apps-android-wikipedia/app/src/main/java/org/wikipedia/auth/AccountUtil.kt:27` | Partial: 90 days cited only for Android |
| Read Aloud | No matching feature found | Yes, remote-config + A/B `apps-android-wikipedia/app/src/main/java/org/wikipedia/feed/readaloud/ReadAloudLeadSectionABTest.kt:24` | Missing from the knowledge base |
| Article tabs | Yes, max 500 `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Article Tabs/WMFArticleTabsDataController.swift:201` | Yes, max 100 `apps-android-wikipedia/app/src/main/java/org/wikipedia/Constants.kt:46` | Yes (journey page) |
| Native donate | Apple Pay, else web `wikipedia-ios/Wikipedia/Code/DonateCoordinator.swift:203` | Google Pay except F-Droid, else web `apps-android-wikipedia/app/src/fdroid/java/org/wikipedia/donate/GooglePayComponent.kt:10` | Yes |

## Balance between the two apps

The knowledge base usually names both apps for core reading, saving, login, donate, and Year in Review. The imbalance shows up in flags, storage after logout, and a few shared rules:

- **Test Kitchen / experiments:** iOS Test Kitchen is mentioned; Android is described as not yet in the app. Code shows both apps send Test Kitchen events.
- **Temporary-account 90-day expiry:** cited only from Android `AccountUtil.kt`. iOS shows the same 90-day message.
- **Logout and saved lists:** iOS keep-or-delete prompt is missing; Android logout cleanup of notifications is missing. Open question 4 asks engineering for facts the iOS code already answers.
- **Discover:** iOS Discover experiment is documented; Android Discover reading list (`recommended_reading_list_*` strings) is not treated as the same product area.
- **Read Aloud:** Android-only in code, and absent from the knowledge base, so a PM cannot see the gap.
- **Visual editor:** both apps open a browser; the knowledge base describes iOS as in-app.
- **Localization and accessibility:** skipped or mention-only for both apps, so neither platform’s language workflow or VoiceOver/TalkBack behavior is usable for a PM.
- **Journeys** often cite Android strings for errors (edit conflict, offline gallery) and leave the iOS copy as an open question.

Biggest balance problem: Android Test Kitchen and several shared rules (90-day temporary accounts, browser visual editor) are written as iOS-only or Android-not-ready, while the Android app already ships them.
