---
id: TP-<slug>
type: test-plan
title: <Initiative title> - Test plan
status: draft
updated: <YYYY-MM-DD>
initiative: <slug>
derived_from: [PRD-<slug>, TI-<slug>, EPIC-<slug>-01]
capabilities: [CAP-<slug>]
---

# <Initiative title>: test plan

**Scope:** <stories covered>. **Out of scope:** <PRD non-goals>.
**Environments and flags:** <where to test; feature flag states to test>

<!-- Include the block below only when pm/config.yaml platforms includes mobile. -->

## Platform matrix (mobile)

| Surface | Min OS / browser | Latest tested | Form factor | Notes from platforms.md |
|---------|------------------|---------------|-------------|-------------------------|
| iOS | | | Phone / tablet | |
| Android | | | Phone / tablet | |
| Web | | | Desktop / mobile web | |

<!-- Two-app product (repos lists both platform: ios and platform: android): omit the Web row unless platforms includes web. Add matrix rows per Android flavor or store named in platforms.md. -->

## Platform matrix (two native apps)

<!-- Include only when pm/config.yaml repos lists both platform: ios and platform: android. -->

| App / variant | Store or track | Min OS | Latest tested | Form factor | Notes from platforms.md |
|---------------|----------------|--------|---------------|-------------|-------------------------|
| iOS | App Store / TestFlight (or equivalent) | | | Phone / tablet | |
| Android | Play / testing track / other store | | | Phone / tablet | |

## Test cases

<!-- Two-app product: add a Platform column (iOS / Android / n/a) when both native apps ship the feature. -->

| ID | Covers | Level | Source | Preconditions and data | Steps | Expected |
|----|--------|-------|--------|------------------------|-------|----------|
| TC-01 | STORY-<slug>-001/AC1 | API | story | <state with concrete values> | <steps> | <observable result> |
| TC-02 | - | API | derived: `<path:line>` | <state> | <steps> | <result> |

## Regression

| Area | Why | How |
|------|-----|-----|
| <journey or consumer> | <shares the touched code> `<path>` | <existing test file, or manual check> |

## Non-functional checks

- <Only those that matter, with the threshold from the PRD guardrails>

## Exploratory charters

1. <Explore X, using Y, looking for Z> (time box: 30 minutes)

## Test data

- <Records to create first: products, promotions, users, with their settings>

## Exit criteria

- Every test case passes, or has a ticket and an accepted risk.
- <Guardrail metrics within threshold>
