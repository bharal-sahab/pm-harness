# Shared contract for the Phase 4 agents

All three agents build against this. Do not change it.

## New product page: `pm/product/platforms.md`

- Written by `product-map` only when `pm/config.yaml` `platforms` includes `mobile`.
- It is a normal product page (`type: product-page`, ID prefix `PROD`, like `how-it-is-built.md`), so the
  existing frontmatter rules and citation rules apply.
- It has exactly these twelve H2 sections, in this order, with these exact titles:

1. `## Surfaces`
2. `## Platform differences`
3. `## Releases and updates`
4. `## Versions in the wild`
5. `## Permissions`
6. `## Push notifications`
7. `## Links into the app`
8. `## App lifecycle and offline`
9. `## Data on the device`
10. `## Native code and extensions`
11. `## Device and OS support`
12. `## Store and regional rules`

- A section may not be empty. If the code does not answer it, the section body says
  `Not found in code.` and the same gap is added to `open-questions.md`.

## Checker rule (`check_pm.py`)

Only when `pm/config.yaml` `platforms` includes `mobile` AND `pm/product/OVERVIEW.md` exists
(the map has been written):

- `pm/product/platforms.md` missing -> error with `--strict`, warning without.
- Any of the twelve H2 titles missing, or a section with no text before the next H2 -> error
  with `--strict`, warning without.
- Nothing changes for products whose `platforms` does not include `mobile`.

## Capability template additions

Each capability in `pm/product/capabilities.md` gains two labeled lines:

- `**Rules and limits:**` defaults, limits, who can do what, and what cannot be undone, cited.
- `**Platform differences:**` only when `platforms` has more than one entry; `None found.` is allowed.
