# Eval run log

## Medusa

Pilot: [medusajs/medusa](https://github.com/medusajs/medusa) at commit
`2cfefbd370fd133e629b8d545a28460af5ffd01b`. Enterprise-licensed paths are excluded from the
map and may not be cited.

| Run | Agent | Knowledge base | Result | Coverage (avg / lowest) | Grounded | Invalid citations |
|-----|-------|----------------|--------|-------------------------|----------|-------------------|
| [run1](medusa-run1/report.md) | Cursor agent (Claude) | First product-map output | FAIL | 0.95 / 0.00 | 1.00 | 0 |
| [run2](medusa-run2/report.md) | Cursor agent (Claude) | After the skill fix below | PASS | 1.00 / 1.00 | 1.00 | 0 |
| [grok-v010](medusa-grok-v010/report.md) | Grok maps, Composer answers | v0.1.0, mapped fresh | FAIL | 0.51 / 0.00 | 0.60 | 0 |
| [grok-new](medusa-grok-new/report.md) | Grok maps, Composer answers | After the mobile changes, mapped fresh | FAIL | 0.62 / 0.00 | 0.60 | 0 |

The two Grok rows are a paired regression check for the
[Bluesky case study](../../case-studies/bluesky-mobile/): same model, same day, only the
harness differs. The judge gave 26 and 27 of 43 key points, so the mobile changes did not
hurt a non-mobile product. Both fall well short of the Claude runs, which shows the bar
measures the mapping model as well as the skill. Record the model with every run.

### What run 1 taught us

- **Q18 (a variant with no price) was a real gap.** The map recorded "only published
  products can be added" but not the "no price" error thrown next to it in the same function.
  The agent answered honestly with `unknown`. The root cause was in the skill, not the
  product: nothing in `product-map` asked for errors. The fix added an **Errors** step to
  the investigation and an "Errors users can hit" table to every capability. Regenerating
  the capabilities page with the new step closed the gap.
- **Q01 lost a point to wording.** The answer said "the order that was just created is
  deleted", but the phrase list only matched "order is deleted". The phrase list was widened,
  and so was Q18's ("do not have a price"). The key points themselves did not change.
- **Grader fix.** At first, `unknown` answers could get partial credit from a stray keyword
  match. They now score zero, which matches the rubric.

## Bluesky

Pilot: [bluesky-social/social-app](https://github.com/bluesky-social/social-app) at commit
`9747031e9b73e33d671f3db94dfc0e917bd7864c`. Questions:
[evals/bluesky](../bluesky/golden-questions.yaml), 16 mobile-specific and 4 general, written
before any map existed. Both maps were made blind by Grok; Composer answered and judged.

| Run | Knowledge base | Result | Coverage (avg / lowest) | Judge key points | Grounded | Invalid citations |
|-----|----------------|--------|-------------------------|------------------|----------|-------------------|
| [run1](bluesky-run1/report.md) | v0.1.0 | FAIL | 0.08 / 0.00 | 6 / 60 | 0.35 | 0 |
| [run2](bluesky-run2/report.md) | This branch ([examples/bluesky](../../examples/bluesky/pm/)) | FAIL | 0.15 / 0.00 | 11 / 60 | 0.65 | 19 |

### What the Bluesky runs taught us

- **Coverage is fixed, depth is not.** Run 2 gives every mobile topic a home with citations
  (permissions went from 0 to 2 of 3 key points), but most answers still lack the specific
  rule a PM is asked about. See the [case study](../../case-studies/bluesky-mobile/) for the
  next steps.
- **No confidently wrong answers in either run.** The map says "unknown" rather than guess.
- **Run 2's 19 invalid citations are page names** (`platforms.md`) that the answering agent
  put in the code-citation field. Tell answering agents to cite code paths only.
- The `verdicts.yaml` file in each run holds the judge's call per key point.

## Wikipedia (native iOS + Android, two repos)

Pilot: [wikimedia/wikipedia-ios](https://github.com/wikimedia/wikipedia-ios) at
`d66122b86613ad694b1f0677ce4885c323b5efef` and
[wikimedia/apps-android-wikipedia](https://github.com/wikimedia/apps-android-wikipedia) at
`605cf785dcf36a1f429582e40fc72d99e2f35376`. Questions:
[evals/wikipedia](../wikipedia/golden-questions.yaml), 20 questions (60 key points: 6 iOS, 6
Android, 5 parity, 3 general). All three maps were built blind by Grok; Composer answered and
judged. See the [case study](../../case-studies/wikipedia-native/).

| Run | Agent | Knowledge base | Result | Coverage (avg / lowest) | Grounded | Invalid citations |
|-----|-------|----------------|--------|-------------------------|----------|-------------------|
| [run1](wikipedia-run1/report.md) | Grok maps, Composer answers | v0.2.0 | FAIL | 0.30 / 0.00 | 0.65 | 0 |
| [run2](wikipedia-run2/report.md) | Grok maps, Composer answers | v0.3.0, groups A+C+D | FAIL | 0.45 / 0.00 | 0.80 | 0 |
| [run3](wikipedia-run3/report.md) | Grok maps, Composer answers | v0.3.0, groups A+C+D+B | FAIL | 0.45 / 0.00 | 0.80 | 0 |

The judge covered 15, 24, and 24 of 60 key points across the three runs. Run 1 had one
confidently wrong answer; runs 2 and 3 had none. None of the runs met the pass bar (coverage
>= 0.85, grounded >= 0.9). After run 1, golden Q05 wrongly required internal-only TestFlight;
the key point was fixed and Q05 re-judged
([Q05-rejudge.yaml](wikipedia-run1/Q05-rejudge.yaml)) before runs 2 and 3. All three reports are graded
against the corrected question file (run 1 scored 0.28 before the correction).

## Cross-agent runs

Not run yet. The Claude Code, Codex, and Cursor CLIs were not installed on the machine
that produced run1 and run2. To fill in this table, run:

```bash
for a in claude codex cursor; do evals/run-cross-agent.sh --agent $a --repo path/to/medusa; done
```

Add a row for each run above. Use `--mode map` to test the skill itself on each agent.
