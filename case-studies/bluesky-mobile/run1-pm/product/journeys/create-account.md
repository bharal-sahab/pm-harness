---
id: JRN-create-account
type: journey
title: Create an account
status: draft
updated: 2026-11-16
source_commit: 9747031e9b73e33d671f3db94dfc0e917bd7864c
capabilities: [CAP-accounts, CAP-starter-packs]
---

# Journey: Create an account

**Actor:** A new person  **Trigger:** They choose to create an account  **Outcome:** They have a session and onboarding has started, or they are waiting in the signup queue

## The flow

```mermaid
sequenceDiagram
  actor Person
  participant App
  participant Host as AccountHost
  Person->>App: Email, password, birth date, handle
  App->>Host: createAccount
  alt Token scope is signupQueued
    Host-->>App: Queued session
    App-->>Person: Place in line, checked every 60 seconds
  else Account is active
    Host-->>App: Session
    App-->>Person: Onboarding
  end
```

## Step by step

| # | What the user does or sees | What the system does | Code |
|---|----------------------------|----------------------|------|
| 1 | Enters email, password, and birth date | Stays on the info step until those are present and the email format checks out | `src/screens/Signup/state.ts:275` |
| 2 | Chooses a handle | Checks length 3 to 18, allowed characters, and hyphens | `src/screens/Signup/StepHandle/index.tsx:267` `src/lib/strings/handles.ts:64` |
| 3 | Completes a captcha, if the server requires phone verification | Blocks submit until a verification code is present | `src/screens/Signup/state.ts:317` |
| 4 | Submits | Calls `createAccount` with the service URL, email, full handle, password, birth date, optional invite code, and verification code | `src/screens/Signup/state.ts:333` |
| 5 | If the access token scope is `com.atproto.signupQueued` | Shows the queue screen. It asks `checkSignupQueue` immediately and every 60 seconds, and shows place in line and an estimated wait | `src/state/session/session-data.ts:13` `src/screens/SignupQueued.tsx:38` |
| 6 | When the queue says the account is activated, or when create succeeds without a queue | Refreshes the session if needed, then starts onboarding | `src/screens/SignupQueued.tsx:49` `src/screens/Signup/state.ts:357` |
| 7 | Walks through onboarding | Steps are profile, interests, suggested accounts, suggested starter packs, find-contacts intro, find contacts, and finished | `src/screens/Onboarding/state.ts:9` |

Onboarding is started only after `createAccount` succeeds, so a failed attempt in another tab does not leave the person stuck in onboarding. `src/screens/Signup/state.ts:353`

## Business rules

- The default account host is `https://bsky.social`. `src/lib/constants.ts:12`
- A service handle cannot contain a dot in the name portion. The full handle, with the domain, is at most 253 characters. `src/lib/strings/handles.ts:61` `src/lib/strings/handles.ts:66`
- While `signupQueued` is set on the account, the navigator shows the queue screen instead of the rest of the app. `src/view/shell/createNativeStackNavigatorWithAuth.tsx:127`

## What can go wrong

| Situation | What the user experiences | What the system does | Code |
|-----------|---------------------------|----------------------|------|
| Email, password, handle, or birth date missing or email invalid | An inline message and a return to the relevant step | Submit does not call the server | `src/screens/Signup/state.ts:275` |
| Invite code rejected | "Invite code not accepted. Check that you input it correctly and try again." | Returns to the info step | `src/screens/Signup/state.ts:366` |
| Handle problem in the server message | The server's message, on the handle step | Other server messages stay on the info step | `src/screens/Signup/state.ts:377` |
| Expected server codes `InvalidHandle`, `HandleNotAvailable`, `InvalidPassword`, `UnsupportedDomain`, or the text "Email already taken" | The cleaned server message | Logged as an expected failure, not as a crash | `src/screens/Signup/state.ts:252` |
| Network failure | The cleaned error | Classified as `NetworkError` | `src/screens/Signup/state.ts:263` |
| Queue check fails | The wait screen stays up | The error is logged. The 60-second timer keeps running | `src/screens/SignupQueued.tsx:60` |

## Events and notifications

- `signup:fieldError` and `signup:createAccountFailure` are analytics events, not messages to the person. `src/screens/Signup/state.ts:197` `src/screens/Signup/state.ts:392`
- No product notification is sent from this flow in the files that were read.

## Open questions

- `is13` and `is18` exist next to signup state (`getAge` of at least 13 or 18) but nothing else in `src/` calls them. Whether the birth-date step blocks under-13 signups was not found. `src/screens/Signup/state.ts:113`
