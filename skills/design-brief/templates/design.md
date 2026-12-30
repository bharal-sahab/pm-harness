---
id: DES-<slug>
type: design
title: <Initiative title> - Design brief
status: draft
updated: <YYYY-MM-DD>
initiative: <slug>
derived_from: [BRIEF-<slug>]
capabilities: [CAP-<slug>]
code_refs: []
owner: <PM name>
---

# <Initiative title>: design brief

## The change

<Who, what they are trying to do, what goes wrong today, what success looks like.>

## Current flow

```mermaid
flowchart LR
  A[Step] --> B[Step]
```

| Step | What the user sees | Where it lives |
|------|--------------------|----------------|
| 1 | <description> | `<path>` |

## Proposed flow

```mermaid
flowchart LR
  A[Step] --> B[Changed step]
```

**What changed:** <list>
**Entry points covered:** <list>

<!-- Include the section below only when pm/config.yaml platforms includes mobile. -->

## Surfaces checklist (mobile)

| Surface | In scope for this change | Layout notes (phone / tablet / web widths) | Store build only? |
|---------|--------------------------|----------------------------------------------|-------------------|
| iOS phone | | | |
| iOS tablet | | | |
| Android phone / tablet | | | |
| Web | | | |
| Widget, App Clip, share extension, notification extension, other | | | |

<!-- Two-app product (repos lists both platform: ios and platform: android): add a Parity column (shared / iOS-only / Android-only). Drop the Web row when platforms has no web. -->

## Parity and sequencing (two native apps)

<!-- Include only when pm/config.yaml repos lists both platform: ios and platform: android. -->

- **Same on both apps:** <behavior and visuals that must match>
- **May differ by platform:** <navigation, sheets, permissions copy, system share, and other conventions>
- **Ship together?** <one release, iOS first, Android first — what users see on the lagging app>

## Screens affected

| Screen or surface | Today | Change | Kind |
|-------------------|-------|--------|------|
| <name> | `<path>` | <what changes> | new / changed / affected |

## States

| State | <Screen 1> | <Screen 2> |
|-------|------------|------------|
| Default | <note> | <note> |
| Empty | | |
| Loading | | |
| Partial data | | |
| Error: <each error from the capability's table> | | |
| Error: network or server failure | | |
| Success and confirmation | | |
| Permission denied | | |
| Feature off (flag) | | |
| Long or unusual content | | |
| Offline or interrupted (mobile) | | |

## Copy needed

| Trigger | Current message (source) | User should then | Notes |
|---------|--------------------------|------------------|-------|
| <when> | "<text>" `<path:line>` or none | <next action> | <tone, length limits> |

## Components to reuse

| Component | Where | Use for |
|-----------|-------|---------|
| <name> | `<path>` | <purpose> |

## Accessibility

- Keyboard: <path through the flow>
- Screen readers: <labels; how errors are announced>
- Focus: <where focus goes after an error or success>
- Contrast and touch targets: <requirements>

## Constraints

- <Technical, platform, brand, legal, or timeline constraints>

## Open design questions

| # | Question | Owner |
|---|----------|-------|
| Q1 | <question> | <owner> |

## Expected back from design

- <Frames, prototypes, copy document>
