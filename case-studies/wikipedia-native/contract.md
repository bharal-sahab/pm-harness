# Shared contract for the native two-repo work (v0.3.0)

Every implementer builds against this. Do not change it; if it cannot work, stop and report.

## Layout

A product can be one repo (today's behaviour, unchanged) or several repos checked out side by
side in one workspace folder. In the multi-repo case `pm/` sits in the workspace folder, beside
the checkouts, and every citation is relative to that workspace folder, so it starts with the
checkout folder name, e.g. `ios-app/Sources/Login/LoginView.swift:12-30`. `--repo` for scripts is
the workspace folder.

## `pm/config.yaml` (canonical file: `schemas/config.yaml`)

New optional key. Omitted means one repo, exactly as in v0.2.0.

```yaml
repos:                     # optional; list each checkout when the product spans several repos
  - id: ios                # short name used in _meta.yaml and reports
    path: ios-app          # folder relative to the folder that holds pm/
    platform: ios          # ios | android | web | api | other
  - id: android
    path: android-app
    platform: android
```

`platforms:` keeps its meaning (`mobile` still switches on `platforms.md`).

**Two-app product** = `repos` contains at least one entry with `platform: ios` and at least one
with `platform: android`. This is the only trigger for the new two-app rules. A single-repo
product (Medusa, Bluesky/Expo) is never a two-app product.

## `pm/product/_meta.yaml`

```yaml
source_commit: <sha>       # one repo (unchanged)
source_commits:            # several repos: one entry per repos[].id, instead of source_commit
  ios: <sha>
  android: <sha>
```

When `config.yaml` lists `repos`, `source_commits` must have a non-empty sha for every repo id;
`source_commit` is then not required. Otherwise `source_commit` is required, as today.

## Citations

Backticked paths may contain spaces and `+` inside a path segment (Xcode folders like
`Wikipedia Stickers/Info.plist`, Swift files like `NSURL+Extensions.swift`). A citation still
needs at least one `/` and a file extension. Prose in backticks such as `GET /store/carts` or
`order.placed` must not become a citation.

## Two-app rules (only for a two-app product)

- `platforms.md` `## Platform differences` holds a markdown table, one row per user-facing
  feature, with a column whose header contains `iOS` and one whose header contains `Android`
  (case-insensitive), and at least one citation into each app's repo inside that section.
- Product pages and journeys describe both apps, or say plainly that one app lacks the feature.
- Freshness is reported per repo.

## Regression rule

For Medusa (`examples/medusa/pm`) and Bluesky (`examples/bluesky/pm`) every script output must
be byte-identical to `.pilots/notes/regress-before/` unless the task says otherwise. Re-capture
with `bash .pilots/notes/regress.sh /tmp/regress-<you>` and `diff -r` against that folder.
