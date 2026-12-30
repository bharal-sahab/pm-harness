---
id: JRN-login-and-edit
type: journey
title: Log in and edit
status: draft
updated: 2026-12-30
source_commit: d66122b86613ad694b1f0677ce4885c323b5efef
capabilities: [CAP-account, CAP-editing, CAP-reading]
---

# Journey: Log in and edit

**Actor:** editor  **Trigger:** chooses to log in, then edits an article  **Outcome:** the edit is published, or the user sees why it failed

## The flow

```mermaid
sequenceDiagram
  actor Editor
  participant App as Wikipedia app
  participant Wiki as MediaWiki API
  Editor->>App: Enter username and password
  App->>Wiki: Login request
  Wiki-->>App: PASS, FAIL, or extra prompt
  App-->>Editor: Captcha, 2FA, or email code if needed
  Editor->>App: Edit a section and publish
  App->>Wiki: Submit edit
  Wiki-->>App: Success or error
  App-->>Editor: Edit published or Edit failed
```

## Step by step

| # | What the user does or sees | What the system does | Code |
|---|----------------------------|----------------------|------|
| 1 | Opens Log in | Android `LoginActivity` | `apps-android-wikipedia/app/src/main/java/org/wikipedia/login/LoginActivity.kt` |
| 2 | Submits credentials | Login result is PASS, FAIL, or UI prompt | `apps-android-wikipedia/app/src/main/java/org/wikipedia/login/LoginResult.kt` |
| 3 | Completes captcha, two-factor, or email code if asked | App resubmits login with the extra field | `apps-android-wikipedia/app/src/main/java/org/wikipedia/login/LoginActivity.kt:287` |
| 4 | Opens edit on an article | Protection may hide editing | `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/Page.kt` |
| 5 | Publishes | MediaWiki `action=edit` | `apps-android-wikipedia/app/src/main/java/org/wikipedia/dataclient/Service.kt:468` |

## Business rules

- Publishing accepts Terms of Use and CC BY-SA 4.0 `apps-android-wikipedia/app/src/main/res/values/strings.xml:124`
- New account password must be at least 8 characters `apps-android-wikipedia/app/src/main/res/values/strings.xml:210`
- Logged-out edits are attributed to the device IP `apps-android-wikipedia/app/src/main/res/values/strings.xml:126`

## What can go wrong

| Situation | What the user experiences | What the system does | Code |
|-----------|---------------------------|----------------------|------|
| Wrong password or blocked login | Server message | Status FAIL | `apps-android-wikipedia/app/src/main/java/org/wikipedia/login/LoginActivity.kt:315` |
| Two-factor required | Field "Two-factor authentication code" | UI prompt | `apps-android-wikipedia/app/src/main/res/values/strings.xml:162` |
| Email verification required | Field "Email verification code" | UI prompt | `apps-android-wikipedia/app/src/main/res/values/strings.xml:164` |
| Edit rejected | "Edit failed!" | Retry or Cancel | `apps-android-wikipedia/app/src/main/res/values/strings.xml:136` |
| Captcha on edit | Spam-protection prompt | User must enter the words | `apps-android-wikipedia/app/src/main/res/values/strings.xml:153` |

## Events and notifications

- Android logs edit attempt steps `apps-android-wikipedia/app/src/main/java/org/wikipedia/analytics/eventplatform/EditAttemptStepEvent.kt`
- After login, Android starts reading-list sync and notification polling `apps-android-wikipedia/app/src/main/java/org/wikipedia/login/LoginActivity.kt:280`

## Open questions

- Which wikis currently allow logged-out editing is a server rule, not fully listed in the app code.
