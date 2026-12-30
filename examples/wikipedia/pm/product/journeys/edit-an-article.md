---
id: JRN-edit-an-article
type: journey
title: Edit an article
status: draft
updated: 2026-12-30
source_commits:
  ios: d66122b86613ad694b1f0677ce4885c323b5efef
  android: 605cf785dcf36a1f429582e40fc72d99e2f35376
capabilities: [CAP-editing, CAP-account, CAP-suggested-edits]
---

# Journey: Edit an article

**Actor:** editor  **Trigger:** the editor wants to change an article or its description  **Outcome:** the edit is published, or the editor sees why it cannot be

## The flow

```mermaid
sequenceDiagram
  actor Editor
  participant App as Wikipedia app
  participant Wiki as MediaWiki API
  Editor->>App: Tap edit
  App->>Editor: Source editor or visual editor
  Editor->>App: Publish
  App->>Wiki: Submit edit
  Wiki-->>App: Success, captcha, filter, or block
  App-->>Editor: Confirmation or error
```

## Step by step

| # | What the user does or sees | What the system does | Code |
|---|----------------------------|----------------------|------|
| 1 | Opens an article and taps edit | Edit flow starts | `wikipedia-ios/Wikipedia/Code/EditorViewController.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/PageActivity.kt:498` |
| 2 | May choose source or visual editor | Visual editor stays off unless remote config enables it | `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Developer Settings/WMFDeveloperSettingsDataController.swift:512`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/PageActivity.kt:499` |
| 3 | Edits text or a short description | Description has its own screen | `wikipedia-ios/Wikipedia/Code/DescriptionEditViewController.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/descriptions/DescriptionEditActivity.kt` |
| 4 | Publishes | App sends the edit; license is CC BY-SA 4.0 | `wikipedia-ios/Wikipedia/Code/EditSaveViewController.swift`, `apps-android-wikipedia/app/src/main/res/values/strings.xml:124` |
| 5 | Sees success or a blocking error | Captcha, abuse filter, block, or protected page | `wikipedia-ios/Wikipedia/Code/EditSaveViewController.swift:599`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/edit/EditSectionActivity.kt` |

**On each app:** Both apps gate visual editor on remote config. Android can open visual editor in an external browser. iOS can show a choose-editor sheet. Logged-out Android edits warn that they will be attributed to the IP address.

## Business rules

- Publishing is irrevocable under CC BY-SA 4.0 `apps-android-wikipedia/app/src/main/res/values/strings.xml:124`.
- Logged-out Android edits are attributed to the device IP unless the user logs in `apps-android-wikipedia/app/src/main/res/values/strings.xml:125`.
- Temporary account names start with `~` `wikipedia-ios/Wikipedia/Code/WMFAuthenticationManager.swift:289`.
- Android temporary accounts expire after 90 days `apps-android-wikipedia/app/src/main/java/org/wikipedia/auth/AccountUtil.kt:27`.
- Visual editor is off by default when the remote key is missing `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Developer Settings/WMFDeveloperSettingsDataController.swift:512`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/page/PageActivity.kt:499`.

## What can go wrong

| Situation | What the user experiences | What the system does | Code |
|-----------|---------------------------|----------------------|------|
| Captcha or hCaptcha required | Challenge UI | Publish retries after success | `wikipedia-ios/Wikipedia/Code/EditSaveViewController.swift:606` |
| Abuse filter warning | Warning panel; iOS can publish anyway | User may continue | `wikipedia-ios/Wikipedia/Code/EditSaveViewController.swift:654`, `apps-android-wikipedia/app/src/main/res/values/strings.xml:347` |
| Abuse filter disallow | "You cannot publish this edit. Please go back and change it." | Publish blocked | `apps-android-wikipedia/app/src/main/res/values/strings.xml:348`, `wikipedia-ios/Wikipedia/Code/EditSaveViewController.swift:647` |
| User or IP blocked | Blocked panel | Publish blocked | `wikipedia-ios/Wikipedia/Code/EditSaveViewController.swift:672`, `apps-android-wikipedia/app/src/main/res/values/strings.xml:301` |
| Protected page | Error alert | Publish blocked | `wikipedia-ios/Wikipedia/Code/EditSaveViewController.swift:699`, `apps-android-wikipedia/app/src/main/res/values/strings.xml:263` |
| Edit conflict on Android | "The page has already been modified by a different user..." | User must refresh and retry | `apps-android-wikipedia/app/src/main/res/values/strings.xml:327` |
| Spam blacklist on Android | "Links to blocked domains (%s) detected..." | Publish blocked | `apps-android-wikipedia/app/src/main/res/values/strings.xml:260` |

## Events and notifications

- iOS edit attempts log abort on a blocked publish `wikipedia-ios/Wikipedia/Code/EditSaveViewController.swift:693`.
- Android talk replies show a temporary-account notice when posting while logged out or on a temp account `apps-android-wikipedia/app/src/main/java/org/wikipedia/talk/TalkReplyActivity.kt:211`.

## Open questions

- What exact iOS copy appears for an edit conflict? No `edit conflict` string was found in iOS Swift sources.
- Does iOS client-side account creation enforce the same 8-character password minimum as Android?
