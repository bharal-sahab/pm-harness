---
id: PROD-capabilities
type: product-page
title: Wikipedia capabilities
status: draft
updated: 2026-12-30
source_commit: d66122b86613ad694b1f0677ce4885c323b5efef
---

# Capabilities

Each capability is something a user can accomplish. IDs are stable: other artifacts
(PRDs, stories, test plans) reference them.

The product is two native apps: iOS in `wikipedia-ios/` and Android in `apps-android-wikipedia/`. Citations are relative to the workspace that holds both repos.

## Summary

| ID | Capability | Audience | Surface | Confidence |
|----|------------|----------|---------|------------|
| CAP-reading | Read Wikipedia articles | readers | iOS and Android apps | High |
| CAP-search | Search for articles | readers | iOS and Android apps | High |
| CAP-discovery | Discover articles from Home, Places, and related feeds | readers | iOS and Android apps | High |
| CAP-saved | Save articles to reading lists | readers | iOS and Android apps | High |
| CAP-history | Revisit recently read articles | readers | iOS and Android apps | Medium |
| CAP-editing | Edit articles and descriptions | editors | iOS and Android apps | High |
| CAP-talk | Read and reply on talk pages | editors, readers | iOS and Android apps | Medium |
| CAP-account | Log in or create a Wikipedia account | readers, editors | iOS and Android apps | High |
| CAP-watchlist | Watch pages for changes | editors | iOS and Android apps | High |
| CAP-notifications | See account and talk notifications | editors, readers | iOS and Android apps | High |
| CAP-donations | Donate to Wikimedia | donors | iOS and Android apps | High |
| CAP-games | Play Wiki games | readers | iOS and Android apps | Medium |
| CAP-year-in-review | View Year in Review | readers | iOS and Android apps | Medium |
| CAP-widgets | Open Wikipedia from widgets and shortcuts | readers | iOS and Android home screens | Medium |
| CAP-settings | Change language, theme, and app preferences | readers | iOS and Android apps | High |
| CAP-activity | See reading and contribution activity | readers, editors | iOS and Android apps | Medium |

## Reading

### CAP-reading: Read Wikipedia articles

**What it does:** A reader opens an article, follows links, sees a lead image and short description, and can find text on the page. Special pages skip the usual article summary fetch.

**Who uses it:** readers, through the iOS and Android apps.

**Rules and limits:**
- Android article tabs are capped at 100 (`MAX_TABS`) `apps-android-wikipedia/app/src/main/java/org/wikipedia/Constants.kt:46`
- Android can edit an article when protection is empty or the logged-in user is in an allowed editor group `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/Page.kt`
- English Wikipedia descriptions can be edited on any article; other languages need a Wikidata item and a non-local description source `apps-android-wikipedia/app/src/main/java/org/wikipedia/descriptions/DescriptionEditUtil.kt`
- iOS article reading lives in `ArticleViewController` `wikipedia-ios/Wikipedia/Code/ArticleViewController.swift`
- Android loads the article summary from the REST API, then the page HTML `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/PageFragmentLoadState.kt`

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Android cannot load an article while offline | "Article cannot be loaded while offline." | `apps-android-wikipedia/app/src/main/res/values/strings.xml:429` |
| Android shows a previously saved copy | "You are reading an offline version of this article saved on %s." | `apps-android-wikipedia/app/src/main/res/values/strings.xml:431` |
| iOS article download fails | Alert with Retry and Cancel | `wikipedia-ios/Wikipedia/Code/ViewController+ArticleErrorHandling.swift` |

**Switches:** Android image download default on; link previews default on `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/Prefs.kt`. iOS remote app config is checked about every 3 hours `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:25`.

**Related:** [Read an article](journeys/read-article.md), data: Page in [data-model.md](data-model.md)

**Where in the code:** `wikipedia-ios/Wikipedia/Code/ArticleViewController.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/PageActivity.kt`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/PageFragmentLoadState.kt`

**Confidence:** High - read Android page load path and iOS article entry points.

## Search

### CAP-search: Search for articles

**What it does:** A reader types a query (or uses voice search on Android) and opens a matching article. Recent searches are stored on the device.

**Who uses it:** readers, through the Search tab.

**Rules and limits:**
- Android Search tab currently opens History (`HistoryFragment`) `apps-android-wikipedia/app/src/main/java/org/wikipedia/navtab/NavTab.kt`
- Prefix search and full-text search call the MediaWiki API `apps-android-wikipedia/app/src/main/java/org/wikipedia/dataclient/Service.kt`
- iOS Search is its own tab `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:14`
- Semantic / interleaved search exists as experiments on both apps (likely) `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Experiments/WMFExperimentsDataController.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/search/semantic/SemanticSearchRepository.kt`

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Android search finds nothing | "No results found" | `apps-android-wikipedia/app/src/main/res/values/strings.xml:147` |

**Switches:** iOS experiments `semanticSearch` and `semanticSearchInterleaved` `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Experiments/WMFExperimentsDataController.swift`. Android interleaved search A/B test `apps-android-wikipedia/app/src/main/java/org/wikipedia/search/interleave/InterleaveSearchAbTest.kt`.

**Related:** [Search and open](journeys/search-and-open.md)

**Where in the code:** `apps-android-wikipedia/app/src/main/java/org/wikipedia/search/SearchFragment.kt`, `wikipedia-ios/Wikipedia/Code/SearchTabCoordinator.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/dataclient/Service.kt`

**Confidence:** High - read search tabs, API methods, and empty-result string.

## Discovery

### CAP-discovery: Discover articles from Home, Places, and related feeds

**What it does:** Home shows feed cards such as featured article, top read, On this day, news, because-you-read, and places of interest. Places shows nearby articles on a map. Readers can open a random article.

**Who uses it:** readers, through Home and Places.

**Rules and limits:**
- iOS tabs in order: Home, Places, Saved, Activity, Search `wikipedia-ios/Wikipedia/Code/TabBarCoordinator.swift`
- Android tabs: Home, Saved, Search, Activity, More `apps-android-wikipedia/app/src/main/java/org/wikipedia/navtab/NavTab.kt`
- Places asks for location so it can recommend nearby articles `wikipedia-ios/Wikipedia/Wikipedia-Info.plist:80`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/places/PlacesFragment.kt`
- iOS Places is a root tab; Android Places is not a root tab (likely opened from Home or shortcuts) `wikipedia-ios/Wikipedia/Code/TabBarCoordinator.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/Constants.kt`

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Location permission denied | Places cannot use the device location; map still exists | `apps-android-wikipedia/app/src/main/java/org/wikipedia/places/PlacesFragment.kt` |

**Switches:** iOS `discover` experiment `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Experiments/WMFExperimentsDataController.swift`. Android home personalization `apps-android-wikipedia/app/src/main/java/org/wikipedia/feed/personalization/PersonalizationScreen.kt`.

**Related:** [Search and open](journeys/search-and-open.md), [platforms.md](platforms.md)

**Where in the code:** `apps-android-wikipedia/app/src/main/java/org/wikipedia/feed/HomeFragment.kt`, `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Home/WMFFeedDataController.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/places/PlacesFragment.kt`

**Confidence:** High for tabs and feed modules; Medium for every card's ranking rules.

## Saved

### CAP-saved: Save articles to reading lists

**What it does:** A reader saves articles into lists, can download them for offline reading, and can sync lists after logging in.

**Who uses it:** readers, through the Saved tab.

**Rules and limits:**
- Android: at most 100 reading lists and 5000 articles per list `apps-android-wikipedia/app/src/main/java/org/wikipedia/Constants.kt:44`
- Android default: download reading-list articles is on `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/Prefs.kt:226`
- Saved-page download states: queued for save, saved, queued for delete, queued for forced save `apps-android-wikipedia/app/src/main/java/org/wikipedia/readinglist/database/ReadingListPage.kt`
- Account prompt: log in to sync saved articles across devices `apps-android-wikipedia/app/src/main/res/values/strings.xml:231`
- iOS saved articles data controller `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Saved Articles/WMFSavedArticlesDataController.swift`

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Offline article missing | Hint to add the article to a reading list so it downloads when back online | `apps-android-wikipedia/app/src/main/res/values/strings.xml:430` |
| Sync while logged out | Server `notloggedin`; app tries to log in again | `apps-android-wikipedia/app/src/main/java/org/wikipedia/readinglist/sync/ReadingListSyncAdapter.kt` |

**Switches:** `preference_key_download_reading_list_articles` default true; download-only-over-WiFi default false `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/Prefs.kt`.

**Related:** [Save and read offline](journeys/save-and-read-offline.md), data: ReadingList in [data-model.md](data-model.md)

**Where in the code:** `apps-android-wikipedia/app/src/main/java/org/wikipedia/readinglist/ReadingListsFragment.kt`, `wikipedia-ios/Wikipedia/Code/SavedAllArticlesCoordinator.swift`

**Confidence:** High for Android limits and download states; Medium for iOS list sync details.

## History

### CAP-history: Revisit recently read articles

**What it does:** The app records pages the reader opened so they can return to them. Android Search tab currently shows History.

**Who uses it:** readers.

**Rules and limits:**
- Android writes a history entry when a page loads `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/PageFragmentLoadState.kt`
- iOS URL scheme `wikipedia://history` opens History `wikipedia-ios/docs/url_schemes.md`

**Errors users can hit:** No dedicated user-facing history error string was found in the files read. Empty history is a UI state, not an error.

**Switches:** none found.

**Related:** [Read an article](journeys/read-article.md)

**Where in the code:** `apps-android-wikipedia/app/src/main/java/org/wikipedia/history/HistoryFragment.kt`, `wikipedia-ios/docs/url_schemes.md`

**Confidence:** Medium - confirmed history write on Android page load and iOS URL scheme; did not read the full iOS history UI.

## Editing

### CAP-editing: Edit articles and descriptions

**What it does:** A user edits a section or the whole article in wiki markup, adds a summary, and publishes. Description edits follow language rules. Suggested edits offer smaller tasks.

**Who uses it:** editors, and logged-out users where the wiki allows anonymous edits.

**Rules and limits:**
- Publishing agrees to Terms of Use and CC BY-SA 4.0; logged-out edits are attributed to the device IP `apps-android-wikipedia/app/src/main/res/values/strings.xml:124`
- Edits can be marked minor and can add the page to the watchlist `apps-android-wikipedia/app/src/main/java/org/wikipedia/dataclient/Service.kt:468`
- Captcha may be required to publish `apps-android-wikipedia/app/src/main/res/values/strings.xml:153`
- English descriptions are stored on the article; other languages often go through Wikidata `apps-android-wikipedia/app/src/main/java/org/wikipedia/descriptions/DescriptionEditUtil.kt`

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Publish fails | "Edit failed!" with Retry or Cancel | `apps-android-wikipedia/app/src/main/res/values/strings.xml:136` |
| Captcha required | "To help protect against automated spam, please enter the words that appear below" | `apps-android-wikipedia/app/src/main/res/values/strings.xml:153` |
| Publish succeeds | "Edit published!" | `apps-android-wikipedia/app/src/main/res/values/strings.xml:134` |

**Switches:** page protection can block editing `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/Page.kt`.

**Related:** [Log in and edit](journeys/login-and-edit.md)

**Where in the code:** `apps-android-wikipedia/app/src/main/java/org/wikipedia/edit/EditSectionActivity.kt`, `wikipedia-ios/Wikipedia/Code/ArticleViewController+Editing.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/suggestededits/SuggestedEditsTasksActivity.kt`

**Confidence:** High for Android publish path and license strings; Medium for iOS editor internals.

## Talk

### CAP-talk: Read and reply on talk pages

**What it does:** Users read discussion topics on article or user talk pages and can reply. Archived talk pages can be opened.

**Who uses it:** editors and readers.

**Rules and limits:**
- Android talk uses DiscussionTools API calls `apps-android-wikipedia/app/src/main/java/org/wikipedia/dataclient/Service.kt:706`
- iOS talk UI is `TalkPageViewController` `wikipedia-ios/Wikipedia/Code/TalkPageViewController.swift`

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Talk page fails to load | iOS talk error state view | `wikipedia-ios/Wikipedia/Code/TalkPageErrorStateView.swift` |

**Switches:** none found.

**Related:** [domain-glossary.md](domain-glossary.md)

**Where in the code:** `apps-android-wikipedia/app/src/main/java/org/wikipedia/talk/TalkTopicsActivity.kt`, `wikipedia-ios/Wikipedia/Code/TalkPageViewController.swift`

**Confidence:** Medium - located entry points and APIs; did not trace every reply error.

## Account

### CAP-account: Log in or create a Wikipedia account

**What it does:** A user logs in with username and password, may complete captcha, two-factor, or email verification, or creates an account. Temporary accounts exist on some wikis.

**Who uses it:** readers and editors.

**Rules and limits:**
- Android password must be at least 8 characters; password cannot equal username; email is optional `apps-android-wikipedia/app/src/main/res/values/strings.xml:204`
- Login can require a two-factor code or an email verification code `apps-android-wikipedia/app/src/main/java/org/wikipedia/login/LoginActivity.kt`
- iOS checks which wikis have temporary accounts enabled `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Temp Accounts/WMFTempAccountDataController.swift`

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Invalid username characters | "Invalid characters in username" | `apps-android-wikipedia/app/src/main/res/values/strings.xml:209` |
| Password too short | "The password must be at least 8 characters" | `apps-android-wikipedia/app/src/main/res/values/strings.xml:210` |
| Passwords differ | "Passwords don't match" | `apps-android-wikipedia/app/src/main/res/values/strings.xml:207` |
| Login FAIL | Server message shown to the user | `apps-android-wikipedia/app/src/main/java/org/wikipedia/login/LoginActivity.kt:315` |
| Account create fails | "Could not create account" | `apps-android-wikipedia/app/src/main/res/values/strings.xml:211` |

**Switches:** hCaptcha or image captcha depending on server prompt `apps-android-wikipedia/app/src/main/java/org/wikipedia/login/LoginActivity.kt`.

**Related:** [Log in and edit](journeys/login-and-edit.md)

**Where in the code:** `apps-android-wikipedia/app/src/main/java/org/wikipedia/login/LoginActivity.kt`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/createaccount/CreateAccountActivity.kt`

**Confidence:** High for Android login and create-account validation.

## Watchlist

### CAP-watchlist: Watch pages for changes

**What it does:** A logged-in user stars a page to follow edits, optionally for a limited time, and reviews the watchlist.

**Who uses it:** editors.

**Rules and limits:**
- Watch expiry options: never, 1 week, 1 month, 3 months, 6 months `apps-android-wikipedia/app/src/main/java/org/wikipedia/watchlist/WatchlistExpiry.kt`
- Watch API needs a watch token `apps-android-wikipedia/app/src/main/java/org/wikipedia/dataclient/Service.kt:691`
- Watch status is fetched only when online and logged in `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/PageFragmentLoadState.kt:162`

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Not logged in | Watch status is not requested | `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/PageFragmentLoadState.kt:162` |

**Switches:** expiry choice at watch time `apps-android-wikipedia/app/src/main/java/org/wikipedia/watchlist/WatchlistExpiry.kt`.

**Related:** [data-model.md](data-model.md)

**Where in the code:** `apps-android-wikipedia/app/src/main/java/org/wikipedia/watchlist/WatchlistActivity.kt`, `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Watchlist/WMFWatchlistDataController.swift`

**Confidence:** High for expiry options and login requirement.

## Notifications

### CAP-notifications: See account and talk notifications

**What it does:** Logged-in users see Echo notifications (talk messages, mentions, thanks, reverted edits, login alerts). The apps poll for unread items; Play/App Store builds can also receive push.

**Who uses it:** editors and logged-in readers.

**Rules and limits:**
- Android polls last unread notification time, then fetches notifications `apps-android-wikipedia/app/src/main/java/org/wikipedia/notifications/PollNotificationWorker.kt`
- Google Play / non-F-Droid builds include Firebase push `apps-android-wikipedia/app/src/extra/java/org/wikipedia/push/WikipediaFirebaseMessagingService.kt`
- iOS notification types include talk messages, mentions, thanks, and login-from-new-device alerts `wikipedia-ios/WMF Framework/Remote Notifications/Model/RemoteNotificationType.swift`
- Logged-out Android users can be shown a notice if their temporary user talk page has a new message `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/PageFragmentLoadState.kt:226`

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Poll while login expired | Worker sees `login-required` and tries to refresh the session | `apps-android-wikipedia/app/src/main/java/org/wikipedia/notifications/PollNotificationWorker.kt:32` |

**Switches:** Android notification settings activity `apps-android-wikipedia/app/src/main/AndroidManifest.xml:145`. POST_NOTIFICATIONS permission `apps-android-wikipedia/app/src/main/AndroidManifest.xml:36`.

**Related:** [platforms.md](platforms.md)

**Where in the code:** `apps-android-wikipedia/app/src/main/java/org/wikipedia/notifications/NotificationActivity.kt`, `wikipedia-ios/WMF Framework/Remote Notifications/RemoteNotificationsController.swift`

**Confidence:** High for poll vs push split; Medium for every notification filter.

## Donations

### CAP-donations: Donate to Wikimedia

**What it does:** A donor can give through the app. iOS uses Apple Pay. Android Google Play builds use Google Pay. Donation reminders can appear after reading.

**Who uses it:** donors.

**Rules and limits:**
- Android Google Pay amount has a minimum and a maximum; amounts above the max must go to major gifts `apps-android-wikipedia/app/src/main/res/values/strings.xml:1898`
- Currency follows GeoIP country when available `apps-android-wikipedia/app/src/main/java/org/wikipedia/donate/DonateUtil.kt`
- iOS Apple Pay merchant id `merchant.com.adyen.wikimedia` `wikipedia-ios/Wikipedia/Wikipedia-Info.plist:78`
- F-Droid flavor stubs closed-source Google Pay (`src/extra`) `apps-android-wikipedia/AGENTS.md`

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Amount below minimum | "Please select an amount (minimum %s)" | `apps-android-wikipedia/app/src/main/res/values/strings.xml:1898` |
| Amount above in-app maximum | "We cannot accept donations greater than %s through our app..." | `apps-android-wikipedia/app/src/main/res/values/strings.xml:1899` |

**Switches:** iOS `donationReminderV4` experiment `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Experiments/WMFExperimentsDataController.swift`. Android donation reminder A/B test `apps-android-wikipedia/app/src/main/java/org/wikipedia/donate/donationreminder/DonationReminderAbTest.kt`.

**Related:** [Donate](journeys/donate.md)

**Where in the code:** `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Donor Experience/WMFDonateDataController.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/donate/DonateDialog.kt`

**Confidence:** High for payment rails and Android amount strings; Medium for campaign targeting rules.

## Games

### CAP-games: Play Wiki games

**What it does:** Readers can play Wiki games such as the On this day game, reached from Home or the games hub.

**Who uses it:** readers.

**Rules and limits:**
- iOS games data controller can fail with `insufficientQuestions` `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Games/WMFGamesDataController.swift`
- Android games live under `org.wikipedia.games` `apps-android-wikipedia/AGENTS.md`

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Not enough questions | Game session cannot start (`insufficientQuestions`) | `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Games/WMFGamesDataController.swift:22` |

**Switches:** none found beyond feed module presence.

**Related:** [OVERVIEW.md](OVERVIEW.md)

**Where in the code:** `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Games/WMFGamesDataController.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/games`

**Confidence:** Medium - confirmed modules exist; did not play through scoring rules.

## Year in Review

### CAP-year-in-review: View Year in Review

**What it does:** Once a year the app can show a recap of reading days, top articles, edits, and related stats, with a prompt to log in for a fuller view.

**Who uses it:** readers.

**Rules and limits:**
- iOS Year in Review availability comes from remote app config `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:1777`
- Account encourage copy: Year in Review is a reason to create an account `apps-android-wikipedia/app/src/main/res/values/strings.xml:220`

**Errors users can hit:** No dedicated Year in Review error string was confirmed in this pass. If remote config has not loaded, iOS entry points wait `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:1777`.

**Switches:** iOS experiments `yirLoginPrompt` and `yirEndCards` `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Experiments/WMFExperimentsDataController.swift`.

**Related:** [CAP-account](#CAP-account-log-in-or-create-a-wikipedia-account)

**Where in the code:** `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Year In Review/WMFYearInReviewDataController.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/yearinreview`

**Confidence:** Medium - confirmed data controllers and remote-config gate; did not read every slide rule.

## Widgets

### CAP-widgets: Open Wikipedia from widgets and shortcuts

**What it does:** Home-screen widgets and shortcuts open search, continue reading, featured content, Places, or a random article.

**Who uses it:** readers.

**Rules and limits:**
- iOS widgets and a Continue Reading widget share an app group `wikipedia-ios/Widgets/WidgetsExtension.entitlements`
- Android shortcuts: continue reading, randomizer, search, Places `apps-android-wikipedia/app/src/main/java/org/wikipedia/Constants.kt:22`
- iOS URL schemes `wikipedia` and `wikipedia-official` `wikipedia-ios/Wikipedia/Wikipedia-Info.plist:59`

**Errors users can hit:** No widget-specific error string was confirmed. If the app cannot open a link, the OS handles the failure.

**Switches:** none found.

**Related:** [platforms.md](platforms.md)

**Where in the code:** `wikipedia-ios/Widgets`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/widgets/WidgetTypes.kt`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/appshortcuts/AppShortcuts.kt`

**Confidence:** Medium - confirmed widget targets and shortcut constants.

## Settings

### CAP-settings: Change language, theme, and app preferences

**What it does:** Users pick Wikipedia languages, appearance, image loading, and other preferences. First launch shows onboarding.

**Who uses it:** readers.

**Rules and limits:**
- Both apps offer Light, Sepia, Dark, and Black themes `apps-android-wikipedia/app/src/main/java/org/wikipedia/theme/Theme.kt`, `wikipedia-ios/Wikipedia/Code/ReadingThemesControlsViewController.swift`
- Translation tools unlock after at least 2 languages `apps-android-wikipedia/app/src/main/java/org/wikipedia/Constants.kt:47`
- iOS onboarding maps OS language to Wikipedia language variants `wikipedia-ios/docs/languages.md`

**Errors users can hit:** No settings save error string was confirmed.

**Switches:** many Prefs keys on Android `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/Prefs.kt`.

**Related:** [domain-glossary.md](domain-glossary.md)

**Where in the code:** `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/SettingsActivity.kt`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/onboarding/InitialOnboardingActivity.kt`

**Confidence:** High for themes and language docs; Medium for every preference default.

## Activity

### CAP-activity: See reading and contribution activity

**What it does:** The Activity tab shows reading time, topics, and contribution reach. Account prompts mention this tab as a reason to log in.

**Who uses it:** readers and editors.

**Rules and limits:**
- iOS Activity is tab index 3 (`recent`) `wikipedia-ios/Wikipedia/Code/WMFAppViewController.swift:18`
- Android Activity tab is `ActivityTabFragment` `apps-android-wikipedia/app/src/main/java/org/wikipedia/navtab/NavTab.kt:27`

**Errors users can hit:** No Activity-specific error string was confirmed.

**Switches:** none found.

**Related:** [CAP-account](#CAP-account-log-in-or-create-a-wikipedia-account)

**Where in the code:** `wikipedia-ios/Wikipedia/Code/ActivityTabViewController.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/activitytab/ActivityTabFragment.kt`

**Confidence:** Medium - confirmed tab entry points; did not trace every metric formula.
