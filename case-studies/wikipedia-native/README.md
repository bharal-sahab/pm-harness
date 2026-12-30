# Case study: the PM harness on native iOS and Android (Wikipedia)

**Short version.** We ran the harness on Wikimedia's two native apps, checked out side by side
in one workspace: separate Swift and Kotlin repositories with no shared codebase. After three
blind passes and a PM-approved backlog, judge scores rose from 15 to 24 of 60 key points,
confidently wrong answers dropped to zero, and the mobile scorecard filled in several thin areas.
Phrase coverage and grounded answers still sit well below the pass bar (0.85 coverage, 0.90
grounded). Adding survey changes for native config (group B) improved the map and scorecard but
did not move the 20-question total past run 2. Unlike the Bluesky study, we did not re-run Medusa
golden questions in a paired check.

## Setup

| | |
|---|---|
| Product | [wikimedia/wikipedia-ios](https://github.com/wikimedia/wikipedia-ios) at `d66122b86613ad694b1f0677ce4885c323b5efef` (Swift, MIT) and [wikimedia/apps-android-wikipedia](https://github.com/wikimedia/apps-android-wikipedia) at `605cf785dcf36a1f429582e40fc72d99e2f35376` (Kotlin, Apache-2.0) |
| What it is | One product shipped as two native apps in two repos; `pm/` sits beside both checkouts |
| Harness | v0.2.0 for run 1; v0.3.0 on this branch for runs 2 and 3 |
| Mapping agent | Grok (`grok-4.7-high`), blind: only the repos and installed skills |
| Answering and grading | Composer (`composer-2.5`); phrase grader (`evals/run_golden.py grade`) plus an LLM judge on `evals/rubric.md` |
| Orchestration and review | Claude (Cursor agent); backlog approved by the PM before implementation |

## Method

1. **Yardstick first, written blind.** Before any run: [hypotheses](hypotheses.md), a 16-area
   [native scorecard](scorecard.md), and 20
   [golden questions](../../evals/wikipedia/golden-questions.yaml) (60 key points: 6 iOS, 6
   Android, 5 parity, 3 general), drafted without reading harness changes.
2. **Blind baseline (run 1).** A fresh agent ran `pm-start` then `product-map` as written
   ([run 1 log](observations/run1-agent.md)). Output: [run1-pm/](run1-pm/).
3. **Grade, audit, backlog.** Composer answered from the map only; judge and phrase grader
   scored it. Auditors compared the map to both codebases
   ([run 1 scorecard audit](audits/run1-scorecard.md), [root causes](audits/root-causes.md),
   [downstream](audits/downstream-skills.md)). The PM approved items in
   [backlog.md](backlog.md) (groups A, C, D first; B after run 2; E deferred).
4. **Implement against [contract.md](contract.md), then blind re-run** with the same questions.
5. **Run 3** after the PM added group B (survey sees native apps) and implemented it.

**Guardrails.** Each agent had a written allowlist. File snapshots before and after caught edits
outside allowed paths; violations were reverted.

**Q05 yardstick correction.** After run 1 judging and before any harness change, golden Q05 was
wrong: it claimed TestFlight builds go to internal testers only, while the iOS Fastfile also
defines external lanes. The map had been right. The key point was corrected and Q05 re-judged
([Q05-rejudge.yaml](../../evals/results/wikipedia-run1/Q05-rejudge.yaml)); runs 2 and 3 used the
corrected question file. Run 1 phrase coverage was 0.28 before that fix and 0.30 after re-grading.

## Results

### Golden questions (judge key points out of 60)

| | Run 1 (v0.2.0) | Run 2 (A+C+D) | Run 3 (+B) |
|---|---|---|---|
| Key points covered | 15 | 24 | 24 |
| iOS / Android / parity / general | 2/18, 5/18, 5/15, 3/9 | 5/18, 6/18, 10/15, 3/9 | 4/18, 8/18, 9/15, 3/9 |
| Confidently wrong | 1 | 0 | 0 |
| Average correctness (0-2) | 0.70 | 0.95 | 1.00 |
| Phrase coverage / grounded | 0.30 / 0.65 | 0.45 / 0.80 | 0.45 / 0.80 |
| Citations in map (iOS vs Android) | 109 vs 220 | 239 vs 225 | 320 vs 306 |

Reports:
[run 1](../../evals/results/wikipedia-run1/report.md),
[run 2](../../evals/results/wikipedia-run2/report.md),
[run 3](../../evals/results/wikipedia-run3/report.md).
The pass bar (coverage >= 0.85, grounded >= 0.9, no confidently wrong) was not met in any run.
Run 3 matched run 2 on total key points; per-question swings of one or two points both ways look
like run-to-run noise, not a clear gain from group B on this yardstick.

### Native scorecard (all runs rated Partial; none Covered or Missing)

| Area | Run 1 | Run 2 | Run 3 |
|---|---|---|---|
| M1 Surfaces | thin | thin | full |
| M2 Platform differences | thin | full | full |
| M3 Release model | thin | full | full |
| M4 Versions in the wild | thin | thin | full |
| M5 Permissions | thin | thin | thin |
| M6 Push | thin | thin | full |
| M7 Deep links | thin | thin | thin |
| M8 Offline | thin | full | full |
| M9 Device storage | thin | thin | thin |
| M10 Native code | thin | thin | thin |
| M11 Client-server | thin | thin | thin |
| M12 Compliance | thin | thin | thin |
| M13 Accessibility and localization | mention | mention | thin |
| M14 Flags | thin | thin | full |
| M15 Device support | thin | full | full |
| P1 Parity | thin | full | thin |

Run 1 had 35 unchecked citations whose paths contained spaces or `+`; runs 2 and 3 checked 46
such paths with zero failures. Run 2 mapper observations: 3 high-severity, all survey gaps; run 3:
0 high. Audits: [run 1](audits/run1-scorecard.md), [run 2](audits/run2-scorecard.md),
[run 3](audits/run3-scorecard.md).

## What changed in the harness (v0.3.0)

All changes are gated so single-repo products (Medusa, Bluesky) keep v0.2.0 behaviour; the one
exception is that the survey no longer counts installed agent-skill folders. Details and acceptance rules:
[contract.md](contract.md). Work items: [backlog.md](backlog.md).

- **Layout and config:** optional `repos:` in `config.yaml`; `_meta.yaml` `source_commits` per
  repo; `pm/` beside checkouts; citations start with the checkout folder name.
- **Checker and status:** `check_pm` validates paths with spaces and `+`; two-app products need a
  parity table with iOS and Android columns cited into both repos; `_meta.yaml` required once the
  map exists; `pm_status` reports freshness per repo as "unknown" unless git confirms.
- **product-map:** platform differences required for two-app products; parity table and equal-depth
  rule; native release, permission, push, link, and storage guidance in `platform-signals.md`.
- **survey:** native config (plists, entitlements, privacy manifest, Gradle SDK levels, flavors,
  Fastlane, Xcode Cloud); Swift/Kotlin flags; native modules; skips installed skill folders.
- **Downstream skills:** per-repo diffs and release ranges; Swift/Kotlin and native config treated
  as store releases; XCTest/XCUITest and Android test source sets count as tests; per-app guidance
  in test-plan, tech-impact, design-brief, status-update, ask-the-product.

The run 3 map lives in [examples/wikipedia/pm](../../examples/wikipedia/pm/).

## What group B did and did not change

Group B made the survey read native project files so the mapper could see release lanes, SDK
levels, and feature flags without guessing from folder names. That shows up in the scorecard
(surfaces, versions, push, and flags moved from thin toward full) and in mapper observations (zero
high severity in run 3). It did not raise the 20-question judge total above run 2's 24 key points.
Several wrong or thin claims still appeared in runs 2 and 3, for example: `wikipedia://history`
documented on iOS but not handled (now flagged as an open question); iOS visual editor described as
in-app though it opens Safari; Android Test Kitchen described as not wired up, because the
repo's own `AGENTS.md` is out of date; donation reminders written from the Android code only.

## Regression evidence

Every script output on Medusa and Bluesky was byte-identical to before v0.3.0, except survey file
counts drop because installed skill folders are no longer counted, and one temp-path heading line.
Skill text for non-two-app products changed only inside conditional passages. No paired Medusa
golden re-run was done in this study (the Bluesky study did one).

## What the agents did

- One implementer edited a file outside its allowlist (a one-line comment); reverted.
- One implementer duplicated a YAML parser in three scripts; removed (-191 lines).
- A survey commit-detection change was reverted because surveying a subfolder would hide commits.

Agent logs: [observations/](observations/) (runs 1-3).

## Limits and next steps

- Thin scorecard areas remain: permissions, deep links, device storage, native code,
  client-server, compliance, accessibility.
- Run 3 spot-check: 5 of 8 sampled citations supported the claim; 2 were off by a few lines; 1
  was unsupported. Stale in-repo docs can mislead the mapper.
- Deferred backlog group E; paired Medusa golden re-run; a mapping run with a stronger model to
  separate skill limits from model limits.

## Files

- [hypotheses.md](hypotheses.md), [scorecard.md](scorecard.md), [backlog.md](backlog.md), [contract.md](contract.md)
- [observations/](observations/), [audits/](audits/), [run1-pm/](run1-pm/)
- Example map: [examples/wikipedia/pm](../../examples/wikipedia/pm/)
- Golden questions and graded runs:
  [evals/wikipedia](../../evals/wikipedia/golden-questions.yaml),
  [evals/results/wikipedia-run1](../../evals/results/wikipedia-run1/),
  [evals/results/wikipedia-run2](../../evals/results/wikipedia-run2/),
  [evals/results/wikipedia-run3](../../evals/results/wikipedia-run3/)