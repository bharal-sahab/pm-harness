---
id: JRN-create-account
type: journey
title: Create an account
status: draft
updated: 2026-11-16
source_commit: 9747031e9b73e33d671f3db94dfc0e917bd7864c
capabilities: [CAP-accounts]
---

# Journey: Create an account

**Actor:** A visitor  **Trigger:** They choose to sign up  **Outcome:** They have a session on the default host, bsky.social, and onboarding starts

## The flow

```mermaid
sequenceDiagram
  actor Visitor
  participant App as BlueskyApp
  participant Host as AccountHost
  Visitor->>App: Email, password, birth date
  App->>App: Check age and password length
  Visitor->>App: Choose a handle
  App->>Host: createAccount
  Host-->>App: Session or an error
  App->>App: Start onboarding
```

## Step by step

| # | What the user does or sees | What the system does | Code |
|---|----------------------------|----------------------|------|
| 1 | Opens sign-up. The first step asks for email, password, and birth date. | The flow has three steps: details, handle, verification. The default host is `https://bsky.social`. | `src/screens/Signup/state.ts:18` |
| 2 | Enters a password and a birth date. | Passwords under 8 characters are rejected. Under the region's minimum age, Next does nothing and a banner states that age. The app's own floor is 13. | `src/screens/Signup/StepInfo/index.tsx:163` |
| 3 | Continues to a handle. | The handle is combined with the host's user domain. | `src/screens/Signup/state.ts:337` |
| 4 | Completes verification when the server asks for it. | Phone verification runs only when the server description says it is required. An invite code is required only when the server says so. | `src/screens/Signup/state.ts:317` |
| 5 | Lands in the app. | `createAccount` runs, then onboarding starts. If the account is queued, a waiting screen can show a place in line. | `src/screens/Signup/state.ts:357` |

## Business rules

- Default host is bsky.social, not a host the visitor types, unless they are on the sign-in form's manual-provider path `src/lib/constants.ts:14`.
- Region age comes from age-assurance config. The banner uses that number, not a fixed "13" `src/screens/Signup/StepInfo/index.tsx:330`.
- Expected server failures include an invalid handle, a taken handle, an invalid password, and an unsupported domain `src/screens/Signup/state.ts:255`.

## What can go wrong

| Situation | What the user experiences | What the system does | Code |
|-----------|---------------------------|----------------------|------|
| Email missing or invalid | "Please enter your email." or "Your email appears to be invalid." They stay on the details step. | Sign-up does not call the server. | `src/screens/Signup/state.ts:275` |
| Invite code rejected | "Invite code not accepted. Check that you input it correctly and try again." | Returns them to the details step. | `src/screens/Signup/state.ts:361` |
| Email already taken | The server message is shown. The client treats the text "Email already taken" as an expected failure. | Does not report it as an unexpected crash. | `src/screens/Signup/state.ts:262` |
| Network failure | The cleaned error is shown. | Classified as a network error, not sent to the crash reporter as unexpected. | `src/screens/Signup/state.ts:263` |
| Under the region's age | Next does nothing. A banner states the minimum age. | No account is created. | `src/screens/Signup/StepInfo/index.tsx:118` |

## Events and notifications

- The sign-up flow logs field errors and a success metric with how long sign-up took `src/screens/Signup/state.ts:197`.
- No member-facing email or push is sent by the app itself at this step. The account host may send its own mail. That mail is not in this repo.

## Open questions

- What does the visitor see when the new account's status is `suspended`? The shell only swaps in special screens for `takendown` and `deactivated` `src/view/shell/index.tsx:261`.
