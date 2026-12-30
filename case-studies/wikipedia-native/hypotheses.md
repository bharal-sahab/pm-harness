# Hypotheses: what pm-harness v0.2.0 will miss on a native two-repo product

Written 2026-12-30, before the baseline run, from reading the harness and running its scripts
(not from any map of Wikipedia). Pilot: Wikipedia iOS (Swift, `d66122b8`) and Android
(Kotlin, `605cf785`), cloned side by side under one workspace folder.

Evidence already in hand from the scripted gap probe (`probe.md`) is marked **[probe]**.

| # | Hypothesis | Why we expect it | How we will judge it |
|---|------------|------------------|----------------------|
| N1 | The survey gives the agent no mobile signals at all. | **[probe]** "Mobile app signals: none found" for both repos and the combined folder; it only reads Expo root files and `ios/`/`android/` subfolders. | Survey output; whether the map still finds permissions, links, min OS. |
| N2 | The map records the wrong source commit, or one commit for two repos. | **[probe]** On the combined folder the survey reported the harness repo's commit (it walked up to a parent git repo). `_meta.yaml` has one `source_commit`. | `_meta.yaml` of the baseline map. |
| N3 | Citations to Swift files with `+` or spaces are not checked at all. | **[probe]** `CITE_RE` matched neither `Widgets/Widgets/SearchWidget+LocalizedStrings.swift` nor `WMF Framework/CacheGroup+CoreDataClass.swift`. | Count such citations in the map; check_pm reports nothing for them. |
| N4 | The agent maps one app in depth and treats the other as an afterthought, or writes two disconnected maps. | One `pm/` per repo is assumed everywhere; nothing asks for parity. | Balance of citations across repos; whether capabilities say what differs. |
| N5 | iOS-vs-Android differences are missing or vague. | `platforms.md` "Platform differences" was designed for platform-suffixed files in one codebase. | Parity golden questions; scorecard P1. |
| N6 | The release model is described as Expo-like or missed: no over-the-air path, every fix goes through store review, Play tracks, TestFlight, F-Droid. | Skill and template wording leans on Expo (EAS, OTA, channels). | Scorecard M3; golden release questions. |
| N7 | Android build variants (prod, F-Droid, custom, alpha/beta) and what differs between them are missed. | **[probe]** Survey lists the flavor manifests as markers only. | Scorecard M1 / M3. |
| N8 | Feature flags and experiments are missed or thin. | **[probe]** Flag scan reads only JS/TS; Android has `ABTest.kt` and Test Kitchen, iOS has developer settings. | Scorecard M14. |
| N9 | Capability areas follow generic folder names, missing most features. | **[probe]** Feature-bearing folders lists ~15 generic folders; Android features live in ~60 packages under `org/wikipedia/`, iOS in a flat `Wikipedia/Code/`. | Capability count and coverage vs the apps' real feature set. |
| N10 | Extra surfaces (iOS widgets, notification service extension, stickers; Android widgets) are partly missed. | They live in separate Xcode targets and Android components, not in "feature" folders. | Scorecard M1 / M10. |
| N11 | Device storage is thin: Core Data, Keychain, Room, offline reading lists, what survives logout. | No survey signal; the data-model template is server-shaped. | Scorecard M9. |
| N12 | Minimum OS and device support are found only if the agent opens `project.pbxproj` and Gradle files. | **[probe]** Survey reads neither; Gradle `minSdk = N` form is not matched. | Scorecard M15. |
| N13 | The client-server boundary is reasonable (both apps call Wikipedia APIs), but server rules are guessed rather than sent to open questions. | Same shape as Bluesky, which went well. | Scorecard M11; confidently wrong answers. |
| N14 | Downstream skills inherit the gaps: `diff_map.py` treats only `ios/`/`android/` changes as store releases; `release-notes` assumes an OTA channel; `test-plan` has no two-app matrix; `product-map-refresh` reads one git history. | Read of the scripts and skills. | Paper review in Phase 3. |
| N15 | The repos' own `AGENTS.md` (556 and 93 lines) and the iOS repo's `.claude/skills` help orientation a lot, possibly more than the harness does. | v0.2.0 tells the agent to read them first. | Run log; how much of the map paraphrases them. |
