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
| 1 | Is there a force-update or minimum app version check in production? | Support and sunset policy | iOS Info.plist, Android `build.gradle`, remote config check | iOS and Android engineering |
| 2 | What are the live min and max in-app donation amounts by currency? | Donate UX and major-gift handoff | Android strings use `%s`; amounts come from remote config | Fundraising / apps |
| 3 | Can F-Droid users still donate, and how? | Store-flavor product differences | `src/extra` Google Pay; F-Droid stubs | Android engineering |
| 4 | Why does the Android Search tab open History first? | Search journey and IA | `NavTab.kt` | Android product / engineering |
| 5 | What are the iOS reading-list size limits and sync rules? | Parity with Android 100 lists / 5000 articles | iOS saved-article controllers | iOS engineering |
| 6 | Which wikis currently enable temporary accounts? | Logged-out editing and privacy | iOS temp-account controller reads remote availability | iOS engineering |
| 7 | What iOS marketing version ships today? | Release notes and support | Checked-in plist shows `0.0.0` | iOS release |
| 8 | Are semantic search and Discover fully launched or still experiments? | Roadmap vs current default | Experiment enums | Apps product |
