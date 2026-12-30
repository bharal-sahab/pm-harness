---
id: PROD-open-questions
type: product-page
title: Open questions about Wikipedia
status: draft
updated: 2026-12-30
---

# Open questions

Things the code could not answer. Take these to engineering or the product owner, then
record the answer in the relevant page and delete the row.

| # | Question | Why it matters | Where we looked | Ask |
|---|----------|----------------|-----------------|-----|
| 1 | What exact iOS copy appears for an edit conflict? | Editors need to know how to recover | iOS Swift search for `edit conflict` found no match; Android has `edit_conflict_message` `apps-android-wikipedia/app/src/main/res/values/strings.xml:327` | iOS engineering |
| 2 | Does iOS enforce an 8-character password minimum on create account? | Account rules should match across apps | iOS create-account checks empty fields and matching passwords; no 8-character client check found `wikipedia-ios/Wikipedia/Code/WMFAccountCreationViewController.swift:432` | iOS engineering |
| 3 | Does iOS skip reading-list sync for temporary accounts? | Sync behavior after temp-account edits | Android skips sync for temp accounts `apps-android-wikipedia/app/src/main/java/org/wikipedia/readinglist/sync/ReadingListSyncAdapter.kt:46` | iOS engineering |
| 4 | What does Android keep of local reading lists after logout? | Readers may lose offline saves | Logout turns sync off; list deletion was not fully traced `apps-android-wikipedia/app/src/main/java/org/wikipedia/settings/LogoutPreference.kt:63` | Android engineering |
| 5 | Which countries see the iOS donation reminder by default? | Fundraising experiments are geo-gated | Android reminder is `NL` only `apps-android-wikipedia/app/src/main/java/org/wikipedia/donate/donationreminder/DonationReminderHelper.kt:22` | Fundraising / iOS |
| 6 | Is there a general force-update for old app versions? | Support and store policy | Only Year in Review `yirMinAppVersion` gates were found | Both app teams |
| 7 | What exact copy does each app show after a successful donation? | Donor confirmation | Donate coordinators found; success copy not fully traced | Both app teams |
| 8 | When will Comic ship beyond the iOS developer setting? | Profile currently hides Comic unless `enableComic` is on | `wikipedia-ios/WMFData/Sources/WMFData/Data Controllers/Comic/WMFComicDataController.swift:26` | iOS product |
| 9 | Android AGENTS.md says Test Kitchen is not yet integrated, but app code calls `TestKitchenAdapter`. Which statement is current? | Experiment reporting | `apps-android-wikipedia/AGENTS.md:8`, `apps-android-wikipedia/app/src/main/java/org/wikipedia/analytics/eventplatform/EventPlatformClient.kt:17` | Android engineering |
| 10 | What exact Android copy appears when an article fails to load? | Support answers | Article load error path not fully traced on Android | Android engineering |
