# Native (Swift + Kotlin, two repos) backlog from Run 1

Sources: `run1/audit/root-causes.md`, `run1/audit/downstream.md`, `run1/audit/scorecard-*.md`,
`run1/verdicts.yaml`. Rule for every item: gated, so single-repo web, API and Expo products
(Medusa, Bluesky) behave exactly as in v0.2.0. No product-specific names in skill text.

## A. Two-repo foundation (High)

1. `config.yaml` gains optional `repos:` (id, path, role). Omitted means one repo, as today.
2. `_meta.yaml` records `source_commits:` per repo; `source_commit` stays for one repo.
3. `check_pm.py`: resolve citations against each listed repo; accept `+` and spaces in paths.
4. `pm_status.py`: freshness per repo; never report "current" when it cannot compare.
5. `pm-start`: offer the workspace layout (`pm/` beside both checkouts); its check does not fail
   before `product-map` has written `_meta.yaml`.

## B. Survey sees native apps (High)

6. `survey.py` reads native config wherever it sits: Info.plist, entitlements, privacy manifest,
   Xcode deployment target, AndroidManifest, Gradle minSdk/targetSdk/flavors/build types,
   Fastfile, xcconfig.
7. Swift and Kotlin feature-flag and experiment patterns.
8. Native feature folders (Xcode targets, Swift packages, Gradle modules, Kotlin packages).
9. Survey each repo with its own commit; skip installed harness skill folders.

## C. Map guidance (High)

10. Platform differences required whenever the product has an iOS app and an Android app,
    not only when `platforms` lists more than one entry.
11. `platforms.md` gets a feature-by-feature parity table cited in both repos; checker enforces it
    for two-app products.
12. Balance rule: journeys and rules cite both apps or say the app lacks the feature.
13. `platform-signals.md`: native release model (store-only, TestFlight internal and external,
    Play tracks, F-Droid, phased rollout), permissions, push, links, device storage.

## D. Skills that run after the map (High and Medium)

14. `product-map-refresh`: per-repo diffs and per-repo commits.
15. `acceptance-check` (`diff_map.py`): Swift/Kotlin changes need a store release; XCTest,
    XCUITest and `androidTest` count as tests.
16. `release-notes`: one range per app; channels TestFlight, Play tracks, F-Droid, phased rollout.
17. `test-plan`: per-app matrix, flavors, native test locations.
18. `tech-impact`: size and sequence per app.
19. `design-brief` (Medium): parity and two-timeline note.
20. `status-update` (Medium): per-app and per-store progress.
21. `ask-the-product` (Medium): answer per app when the apps differ.

## E. Deferred (Low, not native-specific)

22. Integrations found only from `.env` examples.
23. Secrets scan only looks at license text.
24. Docs step assumes a top-level `docs/` folder.
