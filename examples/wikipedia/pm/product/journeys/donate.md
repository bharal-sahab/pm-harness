---
id: JRN-donate
type: journey
title: Donate
status: draft
updated: 2026-12-30
source_commits:
  ios: d66122b86613ad694b1f0677ce4885c323b5efef
  android: 605cf785dcf36a1f429582e40fc72d99e2f35376
capabilities: [CAP-donations]
---

# Journey: Donate

**Actor:** donor  **Trigger:** the donor taps donate, a campaign, or a donation reminder  **Outcome:** a payment is started through Apple Pay, Google Pay, or another method, or the donor sees that in-app pay is unavailable

## The flow

```mermaid
sequenceDiagram
  actor Donor
  participant App as Wikipedia app
  participant Pay as Payment provider
  Donor->>App: Tap donate or reminder
  App->>Donor: Choose payment method
  Donor->>Pay: Confirm payment
  Pay-->>App: Success or failure
  App-->>Donor: Confirmation or error
```

## Step by step

| # | What the user does or sees | What the system does | Code |
|---|----------------------------|----------------------|------|
| 1 | Taps donate from profile, article, or a reminder | Donate flow starts | `wikipedia-ios/Wikipedia/Code/DonateCoordinator.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/donate/DonateDialog.kt` |
| 2 | Sees a payment-method prompt | iOS asks "Donate with Apple Pay?"; Android can use Google Pay | `wikipedia-ios/Wikipedia/Code/DonateCoordinator.swift:242`, `apps-android-wikipedia/app/src/extra/java/org/wikipedia/donate/GooglePayComponent.kt` |
| 3 | Chooses Apple Pay, Google Pay, or another method | Payment UI opens | `wikipedia-ios/Wikipedia/Wikipedia.entitlements:18`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/donate/DonateViewModel.kt` |
| 4 | Completes or cancels payment | App records the outcome | `wikipedia-ios/Wikipedia/Code/DonateCoordinator.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/donate/DonateDialog.kt` |

**On each app:** iOS uses Apple Pay with Adyen merchant IDs. Android Google Pay lives in `src/extra` and is stubbed on F-Droid (`isGooglePayAvailable` returns false). Donation reminders exist on both apps; Android's reminder experiment is limited to country `NL`.

## Business rules

- iOS prompt: "Donate with Apple Pay?" / "Donate with Apple Pay or choose other payment method." `wikipedia-ios/Wikipedia/Code/DonateCoordinator.swift:242`.
- iOS payments entitlement uses Adyen merchant IDs `wikipedia-ios/Wikipedia/Wikipedia.entitlements:18`.
- Android F-Droid Google Pay is unavailable `apps-android-wikipedia/app/src/fdroid/java/org/wikipedia/donate/GooglePayComponent.kt:9`.
- Android donation reminder: at most 2 prompts, country `NL`, until 2026-11-09 `apps-android-wikipedia/app/src/main/java/org/wikipedia/donate/donationreminder/DonationReminderHelper.kt:18`.
- iOS has a Donation reminders settings row `wikipedia-ios/WMFComponents/Sources/WMFComponents/Components/Settings/WMFSettingsViewModel.swift:92`.
- Year in Review can hide donate in configured countries `wikipedia-ios/WMFData/Sources/WMFData/Models/Developer Settings/WMFFeatureConfigResponse.swift:42`.

## What can go wrong

| Situation | What the user experiences | What the system does | Code |
|-----------|---------------------------|----------------------|------|
| F-Droid Android build | Google Pay unavailable | Stub returns false | `apps-android-wikipedia/app/src/fdroid/java/org/wikipedia/donate/GooglePayComponent.kt:9` |
| Google Pay check fails | Donate UI error state | ViewModel error | `apps-android-wikipedia/app/src/main/java/org/wikipedia/donate/DonateViewModel.kt:18` |
| Donor is outside reminder country on Android | Reminder does not appear | Country list is `NL` only | `apps-android-wikipedia/app/src/main/java/org/wikipedia/donate/donationreminder/DonationReminderHelper.kt:22` |
| Year in Review hide-donate country | Donate hidden in that recap | Config `hideDonateCountryCodes` | `wikipedia-ios/WMFData/Sources/WMFData/Models/Developer Settings/WMFFeatureConfigResponse.swift:42` |

## Events and notifications

- Donation reminder wrap-up can show a monthly-giving prompt on iOS `wikipedia-ios/Wikipedia/Code/DonateCoordinator.swift:238`.
- Android remote config refresh also reads fundraising opt-in for logged-in users `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/RemoteConfigRefreshTask.kt:26`.

## Open questions

- Which countries see the iOS donation reminder experiment by default?
- What exact confirmation copy does each app show after a successful donation?
