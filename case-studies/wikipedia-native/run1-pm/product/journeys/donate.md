---
id: JRN-donate
type: journey
title: Donate
status: draft
updated: 2026-12-30
source_commit: d66122b86613ad694b1f0677ce4885c323b5efef
capabilities: [CAP-donations]
---

# Journey: Donate

**Actor:** donor  **Trigger:** opens Donate or a donation reminder  **Outcome:** payment is submitted, or the donor is told the amount cannot be taken in the app

## The flow

```mermaid
sequenceDiagram
  actor Donor
  participant App as Wikipedia app
  participant Pay as Apple Pay or Google Pay
  participant Fund as Wikimedia fundraising
  Donor->>App: Open donate form
  App->>Fund: Load donate config and payment methods
  Donor->>App: Choose amount
  App->>Pay: Start native payment sheet
  Pay-->>App: Payment authorized
  App->>Fund: Submit payment
  Fund-->>App: Thank-you result
  App-->>Donor: Confirmation
```

## Step by step

| # | What the user does or sees | What the system does | Code |
|---|----------------------------|----------------------|------|
| 1 | Opens donate | iOS loads donate config; Android shows donate dialog | `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Donor Experience/WMFDonateDataController.swift`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/donate/DonateDialog.kt` |
| 2 | Picks an amount | Android currency follows GeoIP country | `apps-android-wikipedia/app/src/main/java/org/wikipedia/donate/DonateUtil.kt` |
| 3 | Pays | iOS Apple Pay; Android Google Pay on builds that include `src/extra` | `wikipedia-ios/WMFComponents/Sources/WMFComponents/Components/Donate Form/WMFDonateView.swift`, `apps-android-wikipedia/app/src/extra/java/org/wikipedia/donate/GooglePayComponent.kt` |
| 4 | Sees reminder later | Donation reminder campaigns / A/B tests | `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Donor Experience/WMFDonationReminderDataController.swift` |

## Business rules

- Android in-app Google Pay has a minimum and maximum amount `apps-android-wikipedia/app/src/main/res/values/strings.xml:1898`
- Amounts above the maximum point donors to `benefactors@wikimedia.org` `apps-android-wikipedia/app/src/main/res/values/strings.xml:1899`
- iOS merchant identifier is `merchant.com.adyen.wikimedia` `wikipedia-ios/Wikipedia/Wikipedia-Info.plist:78`
- F-Droid builds exclude closed-source Google Pay `apps-android-wikipedia/AGENTS.md`

## What can go wrong

| Situation | What the user experiences | What the system does | Code |
|-----------|---------------------------|----------------------|------|
| Amount too small | "Please select an amount (minimum %s)" | Blocks submit | `apps-android-wikipedia/app/src/main/res/values/strings.xml:1898` |
| Amount too large for the app | Message to contact major gifts | Blocks in-app donate | `apps-android-wikipedia/app/src/main/res/values/strings.xml:1899` |
| Google Pay unavailable | Donate path without the Google Pay button (likely) | `checkGooglePayAvailable` | `apps-android-wikipedia/app/src/main/java/org/wikipedia/donate/DonateViewModel.kt` |

## Events and notifications

- iOS donate form logs Apple Pay button tap and authorization `wikipedia-ios/WMFComponents/Sources/WMFComponents/LoggingDelegate/DonateLoggingDelegate.swift`
- Android donor experience analytics `apps-android-wikipedia/app/src/main/java/org/wikipedia/analytics/eventplatform/DonorExperienceEvent.kt`

## Open questions

- Exact numeric min/max amounts come from remote donation config, not from a constant in the strings file.
- Whether F-Droid users can still donate through a web form was not confirmed in this pass.
