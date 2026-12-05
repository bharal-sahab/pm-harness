# Orchestrator observations (outside the agent runs)

| # | When | Step | Observation | Severity | Likely fix area |
|---|------|------|-------------|----------|-----------------|
| O-01 | 2026-11-16 Phase 0 | Install | `install.sh --copy` installed 18 skills into `.agents/skills/` in 0.2 s with no errors. It leaves `.agents/` untracked in the product repo and does not say whether to commit it or add it to `.gitignore`. | Low | install.sh message, README |
| O-02 | 2026-11-16 Phase 0 | Install | Bluesky already has a `.claude/` folder (only `settings.json`) and its own `AGENTS.md`/`CLAUDE.md`. The installer default (universal only) avoided touching them. product-map does not say to read the product's existing agent docs, which here describe the architecture. | Medium | product-map Step 1 |

## O-03 Agent behavior: audit agent left a Python cache file in the installed skill (Low)
- Phase 3 boundary check found `.agents/skills/product-map/scripts/__pycache__/survey.cpython-310.pyc`, outside every allowlist. Most likely cause: the root-cause auditor imported `survey.py` instead of running it. Reverted.
- Harness takeaway: scripts that other scripts import should set `sys.dont_write_bytecode = True` (check_pm.py already does), or `install.sh` / `.gitignore` guidance should cover `__pycache__/`.
- Process takeaway: always read the full boundary report; `tail -1` hid the violation line.
