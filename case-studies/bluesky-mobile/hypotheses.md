# Hypotheses: what pm-harness v0.1.0 will miss on a mobile app

Written 2026-11-16, before the baseline run, from reading the harness only (not its output
on Bluesky). Each hypothesis is confirmed, partly confirmed, or refuted after run 1.

Basis: `product-map` mentions mobile in one place, `references/platform-signals.md`, which
lists "app-store release process, offline behavior, push notifications, deep links, platform
differences (iOS vs Android), minimum OS versions" as things to capture. No template, writing
rule, check, or golden question asks for any of them.

| # | Hypothesis | Why we expect it | How we will judge it |
|---|------------|------------------|----------------------|
| H1 | Platform differences (iOS vs Android vs web) are missing or scattered. | The capabilities template has no per-platform field; 145 platform-split files exist. | Any capability notes where behavior differs by platform, with citations to split files. |
| H2 | The release model is missing: app-store builds vs over-the-air updates, channels, and which version users run. | Nothing asks about release; the release-notes skill assumes git tags. | The KB says how a change reaches users and whether a fix can skip store review. |
| H3 | OS permission prompts (notifications, camera, photos, etc.) are not captured. | No template section; permissions live in `app.config.js` and plugins. | A list of permissions, when they are asked, and what happens on deny. |
| H4 | Push notifications are thin: registration, tap handling (cold vs warm start), the iOS notification service extension. | Journeys template is request/response shaped. | Notification flow described end to end with citations. |
| H5 | Deep links, universal links, and Android intents are missing. | Survey does not read app config; no template slot. | Link types, domains, and which screens they open. |
| H6 | Surfaces outside the main app (App Clip, widget, share extension, notification extension) are missed. | They live in `modules/` and `plugins/`, which the survey does not treat as features. | Each extra surface named with what it does. |
| H7 | Offline behavior and app lifecycle (background, foreground, relaunch, interrupted flows) are missing. | Journeys template has no lifecycle steps. | KB says what happens on poor network and when the app is backgrounded mid-flow. |
| H8 | On-device storage (what is persisted, what survives logout) is missing or mixed into the data model. | Data-model template assumes a server database. | Device storage described separately from server data. |
| H9 | Native modules (Swift/Kotlin) are invisible. | Survey counts JS/TS feature folders. | Native modules listed with their product purpose. |
| H10 | The client-only shape confuses the map: server behavior is guessed, or the data model is empty because there are no DB models. | Skill assumes the backend is in the repo; data lives in `lexicons/`. | Data model built from lexicons; server-side rules go to open questions, not guesses. |
| H11 | Regional and age compliance (age assurance, geolocation rules) is under-explained. | Would appear only if the agent finds `src/ageAssurance` and `src/geolocation` on its own. | Compliance rules described with where they apply. |
| H12 | Accessibility and localization are missing. | Not asked for anywhere. | Locale count and accessibility handling noted. |
| H13 | Feature flags, experiments, and analytics are partial. | "Switches" exist in the template but are framed as server feature flags. | Gates and experiments listed, with who controls them (client vs remote). |
| H14 | Minimum OS versions and device support are missing. | Only mentioned in the reference file. | Minimum iOS/Android versions and form factors (tablet, etc.) noted. |
| H15 | The survey script reports the platform but nothing mobile-specific, so the agent has no prompt to dig. | `survey.py` only flags `mobile` as a platform guess. | Survey output reviewed directly. |
| H16 | Downstream skills inherit the gaps: test-plan has no device matrix, release-notes has no store or OTA path, acceptance-check cannot classify native files. | Read of the skills. | Paper review of each skill in Phase 3. |
