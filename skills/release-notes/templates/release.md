---
id: REL-<slug>
type: release
title: <Initiative title> - Release notes
status: draft
updated: <YYYY-MM-DD>
initiative: <slug>
derived_from: [PRD-<slug>, AC-<slug>-<label>]
capabilities: [CAP-<slug>]
code_refs: []
---

# <Initiative title>: release notes

## <Release name or version> (<YYYY-MM-DD>)

**Shipped:** <STORY IDs> (requirements <R1, R2>)
**Not in this release:** <STORY IDs and why>
**Range:** `<previous-tag>`..`<this-tag>`
<!-- Two-app product: one range per app, e.g. ios `<previous-tag>`..`<this-tag>`; android `<previous-tag>`..`<this-tag>`. -->

<!-- Include the section below only when pm/config.yaml platforms includes mobile. Omit rows the product does not use. -->

## How it reaches users (mobile)

| Channel | What ships here | User-facing notes | Needs store release? |
|---------|-----------------|-------------------|----------------------|
| iOS App Store (including phased release) | | | |
| TestFlight internal | | | |
| TestFlight external | | | |
| Google Play production (including staged rollout) | | | |
| Play testing tracks (internal, closed, open) | | | |
| Other Android stores (for example F-Droid) | | | |
| Over-the-air (JS) | | | |
| Web deploy | | | |

<!-- Two-app product: say which app each row is for, or add an App column. "Released" is per app per store. -->

**Store listing limits:** App Store What's New: 4,000 characters; Google Play: 500 characters
per language. <trim or split copy as needed>

### For users

**<Benefit-led headline>**

<Two or three sentences: what people can now do, or what got better, and where they see it.>

### For support, sales, and success

- **What changed:** <plain description, citing behavior where it matters> `<path:line>`
- **Who sees it, and when:** <all users | flag `<name>` at <n>% | platforms>
- **How to explain it:** <one or two sentences a support agent can say>
- **Known limits:** <edge cases, what it does not do yet>
- **If a customer reports a problem:** <what to check, where to escalate>
- **What we are watching:** <metric and target>

### For developers (if the API or SDK changed)

- <New or changed field, endpoint, or type; whether anything breaks>

### Changelog

- Added: <one line>
- Changed: <one line>
- Fixed: <one line>
