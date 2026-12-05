# Case study: the PM harness on a mobile app (Bluesky)

**Short version.** We ran the harness, unchanged, on Bluesky's mobile app and it produced a
clean, well-cited map that missed most of what makes a mobile product different: releases,
permissions, push, deep links, device storage, and what differs between iOS, Android, and web.
The harness already *knew* these topics mattered (a checklist in `platform-signals.md`), but no
step or template made the agent write them down, and the survey script hid the mobile signals
it collected. We fixed that with a required `platforms.md` page, a smarter survey, a checker
rule, and mobile additions to five downstream skills. A second blind run covered every mobile
topic and nearly doubled the golden-question score (6 to 11 of 60 key points), with no
confidently wrong answers. Most mobile areas are still thin on specifics, which is the next
round of work. A paired test on Medusa showed the changes did not hurt a non-mobile product.

## Setup

| | |
|---|---|
| Product | [bluesky-social/social-app](https://github.com/bluesky-social/social-app) at `9747031e9b73e33d671f3db94dfc0e917bd7864c` (MIT) |
| What it is | One Expo / React Native codebase for iOS, Android, and web, with an App Clip, a widget, share and notification extensions, over-the-air updates, and no backend in the repo |
| Harness | v0.1.0 for run 1; this branch for run 2 |
| Mapping agent | Grok (`grok-4.7-high`), blind: it saw only the repo and the installed skills |
| Answering and grading | Composer agents; a script grader plus an LLM judge applying `evals/rubric.md` |
| Orchestration and review | Claude (Cursor agent) |

## Method

1. **Yardstick first, written blind.** Before any run: [hypotheses](hypotheses.md) about what
   the harness would miss, a 15-area [mobile scorecard](scorecard.md), and 20
   [golden questions](../../evals/bluesky/golden-questions.yaml) drafted by three explorer
   agents from the code: 16 mobile-specific and 4 general controls. Every expected answer
   cites code, and every citation was checked by script.
2. **Blind baseline.** A fresh agent ran `pm-start` then `product-map` exactly as written,
   playing a new PM who accepts every default. It logged friction as it went
   ([run 1 log](observations/run1-agent.md)).
3. **Grade.** Another agent answered the golden questions using only `pm/product/`. Answers
   were graded twice: phrase matching (`evals/run_golden.py grade`) and an LLM judge.
4. **Audit.** Three auditors compared the map with the code ([scorecard audit](audits/run1-scorecard.md)),
   traced each gap to its cause in the harness ([root causes](audits/root-causes.md)), and
   reviewed the downstream skills ([downstream](audits/downstream-skills.md)).
5. **Fix, then re-run blind** with the same questions, unchanged.
6. **Regression check** on Medusa, paired: new harness versus v0.1.0, same model, same day.

**Guardrails.** Every agent had a written allowlist of files it could write. A checksum
snapshot ([tools/boundary_check.py](tools/boundary_check.py)) was taken before each agent and
compared after; anything outside the allowlist was reverted and logged.

## Results

### Golden questions (judge)

| | Run 1 (v0.1.0) | Run 2 (this branch) |
|---|---|---|
| Key points covered, all 20 questions | 6 / 60 | **11 / 60** |
| Mobile questions (16) | 4 / 48 | 7 / 48 |
| General controls (4) | 2 / 12 | 4 / 12 |
| Average correctness, mobile (0-2) | 0.56 | 0.50 |
| Confidently wrong answers | 0 | 0 |
| Phrase grader, average coverage | 0.08 | 0.15 |

Reports: [run 1](../../evals/results/bluesky-run1/report.md), [run 2](../../evals/results/bluesky-run2/report.md).
The phrase grader and the judge agreed on 50 of 60 key points in run 1. Run 2's report shows
19 "invalid citations": the answering agent put page names (`platforms.md`) where code paths
belong. That is an answering-format slip, not an error in the map.

### Mobile scorecard

| Area | Run 1 | Run 2 |
|---|---|---|
| M1 Surfaces | Partial (thin) | Partial (full) |
| M2 Platform differences | Partial | Partial (thin) |
| M3 Release model | Partial (thin) | **Covered** |
| M4 Versions in the wild | **Missing** | Partial (thin) |
| M5 Permissions | Partial (mention only) | Partial (thin) |
| M6 Push notifications | Partial (thin) | Partial (thin) |
| M7 Deep links | Partial (thin) | Partial (thin) |
| M8 Offline and lifecycle | Partial (mention only) | Partial (thin) |
| M9 Device storage | Partial | Partial (thin) |
| M10 Native code | Partial (thin) | Partial (thin) |
| M11 Client-server boundary | Covered | Covered |
| M12 Compliance | Partial | Partial (thin) |
| M13 Accessibility and localization | Partial (mention only) | Partial (mention only) |
| M14 Flags, experiments, analytics | Partial | Partial (thin) |
| M15 Device support | Partial (mention only) | **Covered** |

"Thin" means the topic has a home and citations but lacks the specifics a PM gets asked
about: what a notification tap opens when the app was closed, what survives logout, which
screen each link opens. Run 2 audit: [audits/run2-scorecard.md](audits/run2-scorecard.md).

### Medusa regression (paired, same model)

| | v0.1.0 | This branch |
|---|---|---|
| Key points covered (judge) | 26 / 43 | 27 / 43 |
| Phrase grader, average coverage | 0.51 | 0.62 |
| Confidently wrong | 0 | 0 |

No regression; the new branch correctly wrote no `platforms.md` for a non-mobile product. Two
runs of the same harness differed by 0.13 on the phrase grader, so read this as "no worse",
not "better". Neither Grok run reaches the 0.85 bar that the earlier Claude-built Medusa maps
passed, so the bar measures the mapping model as much as the harness.

## Why the harness missed mobile

From the [root-cause audit](audits/root-causes.md), verified against the skill files:

- **The checklist existed but nothing used it.** `platform-signals.md` listed release process,
  offline, push, deep links, platform differences, and minimum OS. No template section or
  step asked for them; the only mobile slot was one line per surface in the overview.
- **The survey collected mobile signals and then hid them.** It gathered mobile markers and
  env keys but never printed them, and never opened `app.config.js` or `eas.json`, where an
  Expo app declares permissions, link domains, minimum OS, and release channels.
- **Flags were found by file name.** The survey found one Sentry file and missed GrowthBook,
  the system that actually gates features.
- **The checker could not tell.** A map with zero mobile content passed `--strict`.
- **Setup never asked about platforms**, and the downstream skills had no mobile branch: one
  release note for store, over-the-air, and web; no device matrix; end-to-end flow files
  under `__e2e__/` not counted as tests.

## What changed in the harness

| Area | Change |
|---|---|
| `product-map` | New [`platforms.md`](../../skills/product-map/templates/platforms.md) page with 12 required sections when `platforms` includes `mobile`; read the repo's own `AGENTS.md` and docs first; investigate native config once for the whole app; each capability gets "Rules and limits" and "Platform differences"; audit five specific claims against code strings |
| `platform-signals.md` | Checklist mapped to the 12 sections, with where to look in Expo, Flutter, and native repos |
| `survey.py` | Prints mobile markers and env key names; new "Mobile app signals" section (link domains, permission keys, minimum OS, update URL, build profiles and channels, native modules, platform-suffix counts); flags found by content; license notices in `ASSETS.md`/`NOTICE`; config comment bug fixed |
| `check_pm.py` | Requires `platforms.md` and its sections for mobile products; a top-level file such as `README.md` counts as a citation when it exists in the repo |
| `pm-start` | Asks which platforms the product ships on; status shows them |
| `test-plan`, `release-notes`, `acceptance-check`, `design-brief`, `product-map-refresh` | Mobile-only additions: device matrix and existing e2e flows; notes per channel with store length limits; e2e YAML counted as tests and native changes flagged as needing a store release; surfaces checklist; native config changes mapped to `platforms.md` |
| `install.sh` | Reminds the PM to commit `.agents/` or ignore it |

Every addition is conditional on `mobile`, which the Medusa run confirmed.

## What the agents did (worth knowing if you run this yourself)

- **Boundary violation, caught and reverted.** An audit agent imported `survey.py` instead of
  running it, leaving a `__pycache__` file inside the installed skill.
- **Overfitting.** One implementation agent hard-coded Bluesky's own doc file names into
  `product-map-refresh`; replaced with a general pattern.
- **Leaking into non-mobile products.** A "needs store release" warning would have fired for
  any repo with a `modules/` folder, including Medusa; it is now gated on `mobile`.
- **False positives in a checker change.** Counting top-level names as citations also matched
  event names like `order.placed`, adding 15 false warnings to the Medusa example; tightened.
- **A regression found by the re-run.** The new license scan proposed product source (for
  example `src/view/shell/Drawer.tsx`) as excluded, because `ASSETS.md` mentions where an icon
  is used. Run 2's agent flagged it and did not apply it; the scan now ignores code files in
  notice files.
- **Wrong platform generalized.** Two of run 2's four errors came from reading the native
  storage file and missing its `index.web.ts` sibling.
- **Line drift.** Two of ten spot-checked citations in `platforms.md` point a few lines away
  from the proof. Neither the checker nor the skill's audit catches this.
- **Long runs stall.** Two agents stopped partway; splitting audits into smaller jobs and
  asking agents to write each page as soon as it is ready fixed it.

All orchestrator notes: [observations/orchestrator.md](observations/orchestrator.md).

## Limits of this study

- One mapping model (Grok) and one run per arm; run-to-run variation is real.
- The golden questions test fine detail. A standard-depth map summarizes, so scores understate
  how much more useful run 2's map is for orientation.
- The four general controls are too few to measure the depth problem well.

## Next steps

1. Sharper prompts inside each `platforms.md` section (cold versus warm notification taps,
   what survives logout or reinstall, what each link opens, the translation workflow).
2. A sibling-file rule: when a cited file has `.web`, `.native`, `.ios`, or `.android`
   versions, check them all before stating anything for every platform.
3. A checker test that a key word from the claim appears near the cited line.
4. A held-out set of golden questions, so the next round is not graded on its own hints.
5. Repeat runs per arm, and the same study with a Claude-built map.

## Files

- [hypotheses.md](hypotheses.md), [scorecard.md](scorecard.md), [backlog.md](backlog.md), [contract.md](contract.md)
- [observations/](observations/): agent logs for both Bluesky runs and both Medusa runs, plus orchestrator notes
- [audits/](audits/): scorecard audits for both runs, root causes, downstream skills
- [run1-pm/](run1-pm/): the baseline map; the run 2 map is [examples/bluesky/pm](../../examples/bluesky/pm)
- Golden questions and graded runs: [evals/bluesky](../../evals/bluesky), [evals/results](../../evals/results)
