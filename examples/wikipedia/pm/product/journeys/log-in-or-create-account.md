---
id: JRN-log-in-or-create-account
type: journey
title: Log in or create an account
status: draft
updated: 2026-12-30
source_commits:
  ios: d66122b86613ad694b1f0677ce4885c323b5efef
  android: 605cf785dcf36a1f429582e40fc72d99e2f35376
capabilities: [CAP-account, CAP-saved, CAP-watchlist, CAP-notifications]
---

# Journey: Log in or create an account

**Actor:** reader or editor  **Trigger:** the user wants sync, watchlist, notifications, or a named edit  **Outcome:** a permanent Wikipedia session, or a clear error

## The flow

```mermaid
sequenceDiagram
  actor User
  participant App as Wikipedia app
  participant Wiki as MediaWiki login
  User->>App: Open login or create account
  App->>Wiki: Submit credentials
  Wiki-->>App: Pass, 2FA, captcha, or error
  App-->>User: Logged in or challenge
```

## Step by step

| # | What the user does or sees | What the system does | Code |
|---|----------------------------|----------------------|------|
| 1 | Opens login from profile or a gated action | Login screen | `wikipedia-ios/Wikipedia/Code/WMFLoginViewController.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/login/LoginActivity.kt` |
| 2 | Or creates an account | Account creation form | `wikipedia-ios/Wikipedia/Code/WMFAccountCreationViewController.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/createaccount/CreateAccountActivity.kt` |
| 3 | Enters username and password | App submits login or create | `wikipedia-ios/Wikipedia/Code/WMFAccountLoginLogoutFetcher.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/login/LoginActivity.kt` |
| 4 | Completes 2FA, email code, or captcha if asked | Extra challenge UI | `wikipedia-ios/Wikipedia/Code/WMFAccountLoginLogoutFetcher.swift:218`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/login/LoginActivity.kt:323` |
| 5 | Uses sync, watchlist, or notifications | Permanent session unlocks those features | `wikipedia-ios/Wikipedia/Code/WatchlistController.swift:45`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/readinglist/sync/ReadingListSyncAdapter.kt:46` |

**On each app:** Both apps support login, create account, 2FA, captcha, and temporary accounts. iOS stores credentials in the Keychain. Android uses AccountManager. iOS can prompt logged-out readers to create an account from Home, Saved, or an article that was not opened from a deep link.

## Business rules

- Android username cannot contain `# < > [ ] | { } / @` `apps-android-wikipedia/app/src/main/java/org/wikipedia/createaccount/CreateAccountActivity.kt:417`.
- Android password must be at least 8 characters and cannot equal the username `apps-android-wikipedia/app/src/main/java/org/wikipedia/createaccount/CreateAccountActivity.kt:425`.
- iOS create-account requires username, password, and matching confirmation `wikipedia-ios/Wikipedia/Code/WMFAccountCreationViewController.swift:432`.
- Temporary account names start with `~` `wikipedia-ios/Wikipedia/Code/WMFAuthenticationManager.swift:289`.
- Android temporary accounts expire after 90 days `apps-android-wikipedia/app/src/main/java/org/wikipedia/auth/AccountUtil.kt:27`.
- iOS logout warns that local notifications and messages will be deleted `wikipedia-ios/Wikipedia/Code/ProfileCoordinator.swift:333`.
- Android logout prompt: "This will log you out on all devices where you are currently logged in. Do you want to continue?" `apps-android-wikipedia/app/src/main/res/values/strings.xml:181`.

## What can go wrong

| Situation | What the user experiences | What the system does | Code |
|-----------|---------------------------|----------------------|------|
| Wrong password | Server message | Login fails | `wikipedia-ios/Wikipedia/Code/WMFAccountLoginLogoutFetcher.swift:215` |
| Invalid 2FA code | "Invalid code" | Login stays incomplete | `wikipedia-ios/Wikipedia/Code/WMFAccountLoginLogoutFetcher.swift:49` |
| Temporary password | Must set a new password | Login flow asks for retype | `wikipedia-ios/Wikipedia/Code/WMFAccountLoginLogoutFetcher.swift:238` |
| Invalid Android username | "Invalid characters in username" | Create account blocked | `apps-android-wikipedia/app/src/main/res/values/strings.xml:209` |
| Android password too short | "The password must be at least 8 characters" | Create account blocked | `apps-android-wikipedia/app/src/main/res/values/strings.xml:210` |
| IP blocked from creating accounts | "Sorry, your IP address is currently blocked from creating new accounts." | Create account blocked | `apps-android-wikipedia/app/src/main/res/values/strings.xml:241` |
| iOS empty create-account fields | "You must enter a username, password, and password confirmation to create an account." | Submit blocked | `wikipedia-ios/Wikipedia/Code/WMFAccountCreationViewController.swift:445` |
| Watch while not permanently logged in on iOS | Login screen | Watch waits for login | `wikipedia-ios/Wikipedia/Code/WatchlistController.swift:45` |

## Events and notifications

- iOS logout funnel `logout_account` `wikipedia-ios/Wikipedia/Code/ProfileCoordinator.swift:330`.
- Android logout funnel `logout_account` `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/LogoutPreference.kt:50`.
- After login, Android may request notification permission `apps-android-wikipedia/app/src/main/java/org/wikipedia/notifications/NotificationPresenter.kt:51`.

## Open questions

- Does iOS enforce an 8-character password minimum on the client, or only the server?
- What does Android keep of local reading lists after logout? Sync is turned off; local list deletion was not fully traced.
