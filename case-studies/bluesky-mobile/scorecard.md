# Mobile coverage scorecard

Scored for each run against the knowledge base in `pm/product/`. Ratings:
**Covered** (explained in plain language with citations), **Partial** (mentioned, or
explained without citations, or scattered), **Missing**.

| # | Area | What "covered" means | Run 1 | Run 2 |
|---|------|----------------------|-------|-------|
| M1 | Surfaces | Every surface named: iOS app, Android app, web, App Clip, widget, share extension, notification extension, embeds | Partial (thin) | Partial (full) |
| M2 | Platform differences | Where behavior differs by platform, per capability, cited | Partial | Partial (thin) |
| M3 | Release model | Store builds vs over-the-air updates; channels; can a fix skip review | Partial (thin) | Covered (full) |
| M4 | Versions in the wild | How the app knows its version; forced updates or minimum supported version | Missing | Partial (thin) |
| M5 | Permissions | Each OS permission, when it is asked, what happens on deny | Partial (mention only) | Partial (thin) |
| M6 | Push notifications | Registration, types, tap handling cold and warm, extension | Partial (thin) | Partial (thin) |
| M7 | Deep links | Universal links, custom schemes, Android intents; what they open | Partial (thin) | Partial (thin) |
| M8 | Offline and lifecycle | Poor network, background and foreground, relaunch, interrupted flows | Partial (mention only) | Partial (thin) |
| M9 | Device storage | What is stored on device, what survives logout or reinstall | Partial | Partial (thin) |
| M10 | Native code | Native modules and extensions, and what product feature each serves | Partial (thin) | Partial (thin) |
| M11 | Client-server boundary | What the app decides vs the server; data model from lexicons | Covered | Covered (full) |
| M12 | Compliance | Age assurance, regional rules, store policy constraints | Partial | Partial (thin) |
| M13 | Accessibility and localization | Locales, translation workflow, accessibility handling | Partial (mention only) | Partial (mention only) |
| M14 | Flags, experiments, analytics | Gates, who controls them, analytics events | Partial | Partial (thin) |
| M15 | Device support | Minimum OS versions, tablets, form factors | Partial (mention only) | Covered (full) |

Run 1 notes: rated against the definitions above by the scorecard auditor; the (thin) / (mention only)
qualifiers are the orchestrator's stricter read. Golden questions: 6/60 key points (judge), 6/60 (phrase);
mobile 4/48, general 2/12; avg correctness mobile 0.56, general 1.00; 0 confidently wrong.

Run 2 notes: three split auditors, ratings with substance tags. Golden questions: 11/60 (judge), phrase 0.15;
mobile 7/48 (corr 0.50), general 4/12 (corr 1.00); 0 confidently wrong. platforms.md spot-check 8/10 (2 off-by-N line numbers).
4 errors, 2 of them reading the native file and missing the .web.ts sibling (storage).
