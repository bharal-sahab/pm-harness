# Bluesky mobile case study: improvement backlog (Phase 3)

Status: **awaiting PM approval**. Nothing in the harness has changed yet.

## Baseline in one paragraph

Harness v0.1.0 ran blind on Bluesky social-app (Expo / React Native, iOS + Android + web) at
`9747031`. The run stayed in bounds and passed `check_pm --strict`, yet the knowledge base
answered 6 of 60 golden key points (judge; phrase grader also 6/60, 83% agreement), with no
confidently wrong answers. Mobile: 4/48 key points, average correctness 0.56 of 2. General
controls: 2/12 key points, correctness 1.00. Scorecard: 1 Covered (client-server boundary),
13 Partial (four of them mention-only), 1 Missing (versions in the wild).

Two distinct problems:

1. **Mobile blind spot.** The harness knew what to look for (`platform-signals.md:26-27`
   lists release process, offline, push, deep links, platform differences, minimum OS) but no
   template section or step requires it, and the survey drops the mobile signals it collects.
2. **Depth gap (not mobile).** Capability pages say what a feature is, not the rules a PM is
   asked about: defaults, limits, who can do what, what cannot be undone. Even mute vs block
   and "who can message me" failed.

## Ranked backlog

| # | Change | Evidence | Expected effect | Owner |
|---|--------|----------|-----------------|-------|
| 1 | New page `pm/product/platforms.md` (template + step), required when `platforms` includes `mobile`: surfaces, per-platform differences, release and update model, versions in the wild, permissions, push, deep links, lifecycle and offline, device storage, native modules/extensions, device support, store and regional rules. Turns the `platform-signals.md` checklist into sections. | root-causes: template + instruction rows; scorecard M1-M10, M12, M15 | Largest: 12 of 15 scorecard areas, Q01-Q12 | A |
| 2 | Capability template: add "Platform differences" and "Rules and limits" lines (defaults, limits, who can, irreversible actions) to each capability. | Judge notes Q17-Q20, Q13, Q16 | General controls and per-capability mobile Qs | A |
| 3 | Investigation step: read the product's own `AGENTS.md`/`CLAUDE.md`/`docs/` first; on mobile also read `app.config.*`/`app.json`, `eas.json`, `Info.plist`, `AndroidManifest.xml`, `modules/`, `plugins/`. Add a claim self-check: verify UI labels and numbers against strings in code. | O-02; observations 5, 8; five non-mobile errors (bookmark "heart", gallery flag, "a few" feeds) | Fewer wrong claims; finds release, permission, link facts | A |
| 4 | `survey.py`: print `mobile_markers` and `env_keys`; parse Expo/native config for permissions, schemes, associated domains, min OS, update channels, extensions; count `.ios/.android/.web/.native` files; detect flag systems by content (GrowthBook, LaunchDarkly, Statsig, Unleash), not file name; treat `*/shell` as a feature folder. | survey.py:145-147, 264-281, 137-138, 142-144; observations 6, 8, 10 | Agent starts with the mobile facts in hand | B |
| 5 | `survey.py` bugs: `exclude_paths: []  # comment` parsed as a path; license scan misses "not covered by the MIT license" notices (`ASSETS.md`); set `sys.dont_write_bytecode`. | observations 4, 7; O-03 | Correct excludes; licensed art not read | B |
| 6 | `check_pm.py`: when `platforms` includes `mobile`, warn if `platforms.md` is missing or a required section is empty; count top-level files (`README.md`, `ASSETS.md`) as citations. | root-causes checker row; observation 12 | Gate catches a mobile-blind map | B |
| 7 | `pm-start`: ask which surfaces the product ships on (prefill from survey); `pm_status` shows platforms. | root-causes pm-start row | Mobile declared up front | C |
| 8 | Downstream skills, smallest fixes: test-plan platform matrix + existing e2e flows (Maestro/Detox) as regression rows; release-notes per channel (store / over-the-air / web) with store-note length; acceptance-check counts `__e2e__` YAML as tests and flags native-only diffs that cannot ship over the air; design-brief surfaces and widths checklist; product-map-refresh maps `app.config.*`/`eas.json`/release docs to `platforms.md` instead of treating them as noise. | downstream-skills.md table | Mobile-aware lifecycle, not just the map | C |
| 9 | Installer: print a short "commit `.agents/` or add it to `.gitignore`" note. | O-01 | Low | C |

## Agent file allowlists (disjoint)

- **A (product-map content):** `skills/product-map/SKILL.md`, `skills/product-map/references/*`,
  `skills/product-map/templates/*` except `CONVENTIONS.md`, new `skills/product-map/templates/platforms.md`,
  `schemas/artifact-frontmatter.md` (canonical; adds `platforms.md` to the page list).
- **B (scripts):** `skills/product-map/scripts/survey.py`, `scripts/check_pm.py` (canonical).
- **C (other skills):** `skills/pm-start/**`, `skills/test-plan/**`, `skills/release-notes/**`,
  `skills/acceptance-check/**`, `skills/design-brief/**`, `skills/product-map-refresh/**`
  except vendored `check_pm.py`, `scripts/install.sh`.
- Shared contract fixed in advance: page path `pm/product/platforms.md`, section names from item 1.
- After agents: I run `validate.py --sync` (copies canonical files), boundary check against the
  allowlists, Medusa golden regression, then the blind Run 2 with the same 20 questions.

## Not doing

- Native-app (Swift/Kotlin-only) generalization check (declined in planning).
- Changing the golden questions after seeing Run 1. They stay fixed for Run 2.
