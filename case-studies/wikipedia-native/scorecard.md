# Native coverage scorecard (Wikipedia iOS + Android)

Scored for each run against the knowledge base in `pm/product/`. Ratings:
**Covered** (explained in plain language with citations), **Partial** (mentioned, or
explained without citations, or scattered), **Missing**. Add a substance tag for Partial:
(full), (thin), or (mention only). "Both apps" means each app is addressed with its own citations.

| # | Area | What "covered" means | Run 1 | Run 2 |
|---|------|----------------------|-------|-------|
| M1 | Surfaces | Both apps plus every extra surface: iOS widgets, notification service extension, stickers; Android widgets; Android build variants and the stores they ship to | Partial (thin) | Partial (thin) |
| M2 | Platform differences | Per capability, where iOS and Android differ, cited in both repos | Partial (thin) | Partial (full) |
| M3 | Release model | Store-only releases (no over-the-air), TestFlight, Play tracks, F-Droid, CI and fastlane, who can ship | Partial (thin) | Partial (full) |
| M4 | Versions in the wild | How each app knows its version; forced or suggested updates; minimum supported app version | Partial (thin) | Partial (thin) |
| M5 | Permissions | Each OS permission per app, when it is asked, what happens on deny | Partial (thin) | Partial (thin) |
| M6 | Push notifications | Registration, types, tap handling, notification extension (iOS), channels (Android) | Partial (thin) | Partial (thin) |
| M7 | Deep links | Universal links, app links, schemes, intent filters; what each opens, per app | Partial (thin) | Partial (thin) |
| M8 | Offline and lifecycle | Offline reading, poor network, background and foreground, relaunch | Partial (thin) | Partial (full) |
| M9 | Device storage | Core Data, Keychain, Room, files; what survives logout or reinstall, per app | Partial (thin) | Partial (thin) |
| M10 | Native code and extensions | Targets, modules, packages (WMFData, WMFComponents, Android modules) and the product feature each serves | Partial (thin) | Partial (thin) |
| M11 | Client-server boundary | What the apps decide vs the Wikipedia APIs; server rules sent to open questions | Partial (thin) | Partial (thin) |
| M12 | Compliance and store rules | Store policy constraints, donations and payments rules, regional rules | Partial (thin) | Partial (thin) |
| M13 | Accessibility and localization | Languages and variants, translation workflow, accessibility handling | Partial (mention only) | Partial (mention only) |
| M14 | Flags, experiments, analytics | A/B tests, Test Kitchen, developer settings, remote config, who controls them | Partial (thin) | Partial (thin) |
| M15 | Device support | Minimum iOS and Android versions, iPad and tablet, form factors | Partial (thin) | Partial (full) |
| P1 | Parity | A place a PM can see, feature by feature, what exists on iOS vs Android, cited in both repos | Partial (thin) | Partial (full) |

Also record for each run: which commit(s) `_meta.yaml` records; citation balance between
repos; citations containing `+` or spaces (unchecked by v0.2.0 `check_pm.py`).

## Run 1 (v0.2.0 baseline, Grok mapper)

- Ratings: 0 Covered, 16 Partial (15 thin, 1 mention only), 0 Missing.
- Commits: `_meta.yaml` holds one `source_commit` string, "ios:<sha> android:<sha>"; `pm_status.py`
  compares it to the parent folder's HEAD and reports the map current.
- Citation balance: 211 Android vs 100 iOS. Journeys and data-model rules are written from Android.
- 35 citations contain `+` or spaces and were not checked by v0.2.0 `check_pm.py`.
- Spot-check of 8 `platforms.md` citations: 6 supported, 1 off by 6 lines, 1 unsupported.
- Wrong statements found: `wikipedia://history` route (doc says yes, handler has none), widget
  source file is an analytics enum, game named "On this day game" (shipped as "Which came first?"),
  location-deny behaviour, 24-hour Home rule, offline error string attributed to article load.
- Golden questions: 15/60 key points (judge), phrase grade 0.28, 1 confidently wrong (Q15).
  Q05 re-judged after a yardstick correction (see observations.md).

## Run 2 (native-case-study branch, ea9f220, Grok mapper)

- Ratings: 0 Covered, 16 Partial (5 full, 10 thin, 1 mention only), 0 Missing. Up from full: M2, M3, M8, M15, P1.
- Commits: `_meta.yaml` `source_commits` per repo; `pm_status.py` reports each repo current, confirmed by git.
- Citation balance: 239 iOS vs 225 Android (Run 1: 109 vs 220). Five journeys cite both apps.
- 46 citations contain `+` or spaces; all now checked and resolve. Strict check 0 errors, 0 warnings.
- Spot-check of 8 `platforms.md` citations: 7 supported, 1 unsupported (`wikipedia://history`, documented but not handled; flagged in open questions).
- Wrong statements found: iOS visual editor said to stay in-app (opens Safari), Android Test Kitchen said not wired (it is),
  WMFComponents README cited for screens (stub), FCM declaration location; several incomplete permission and logout lists.
- Golden questions: 24/60 key points (judge), phrase grade 0.45 (Run 1 re-graded: 0.30), grounded 0.80, 0 confidently wrong.
- Survey still reports no native signals, no flags, few feature folders (group B, not implemented); mapper worked around it.

## Run 3 (branch after group B, 142dc5d, Grok mapper)

| # | Run 1 | Run 2 | Run 3 |
|---|-------|-------|-------|
| M1 Surfaces | thin | thin | full |
| M2 Platform differences | thin | full | full |
| M3 Release model | thin | full | full |
| M4 Versions in the wild | thin | thin | full |
| M5 Permissions | thin | thin | thin |
| M6 Push notifications | thin | thin | full |
| M7 Deep links | thin | thin | thin |
| M8 Offline and lifecycle | thin | full | full |
| M9 Device storage | thin | thin | thin |
| M10 Native code and extensions | thin | thin | thin |
| M11 Client-server boundary | thin | thin | thin |
| M12 Compliance and store rules | thin | thin | thin |
| M13 Accessibility and localization | mention only | mention only | thin |
| M14 Flags, experiments, analytics | thin | thin | full |
| M15 Device support | thin | full | full |
| P1 Parity | thin | full | thin |

All ratings are Partial; none Covered or Missing. Run 3: 8 full, 8 thin.
- P1 drop: the Run 3 auditor wanted a single parity source of truth; `platforms.md` has a 13-row cited table. Treat as auditor variance.
- Mapper observations: 0 high (Run 2: 3 high, all survey). Citations 320 iOS vs 306 Android. Strict check clean.
- Spot-check of 8 `platforms.md` citations: 5 supported, 2 off by a few lines, 1 unsupported.
- Golden questions: 24/60 (same as Run 2), 0 confidently wrong, correctness 1.00; phrase 0.45, grounded 0.80.
  Per-question swings of 1-2 points both ways (iOS 5->4, Android 6->8, parity 10->9) look like run-to-run noise.
