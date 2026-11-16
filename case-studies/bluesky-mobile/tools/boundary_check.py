#!/usr/bin/env python3
"""Check that an agent only changed the files it was allowed to change.

Usage:
  python3 boundary_check.py snapshot --root DIR --out before.json [--exclude PREFIX ...]
  python3 boundary_check.py compare  --root DIR --before before.json [--allow PREFIX ...]
                                     [--exclude PREFIX ...] [--json]

`snapshot` records a sha256 for every file under DIR (skipping .git and node_modules).
`compare` takes a fresh snapshot and lists files added, removed, or modified since the
snapshot. Changes under an --allow prefix (relative to DIR) are reported as allowed;
anything else is a violation and the exit code is 1.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from pathlib import Path

SKIP_DIRS = {".git", "node_modules"}


def snapshot(root: Path, exclude: list[str] | None = None) -> dict[str, str]:
    excluded = {(root / e.rstrip("/")).resolve() for e in (exclude or [])}
    hashes: dict[str, str] = {}
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames
                       if d not in SKIP_DIRS and (Path(dirpath) / d).resolve() not in excluded]
        for name in filenames:
            path = Path(dirpath) / name
            if path.is_symlink():
                continue
            digest = hashlib.sha256()
            with open(path, "rb") as fh:
                for chunk in iter(lambda: fh.read(1 << 20), b""):
                    digest.update(chunk)
            hashes[path.relative_to(root).as_posix()] = digest.hexdigest()
    return hashes


def compare(before: dict[str, str], after: dict[str, str], allow: list[str]) -> dict:
    allow = [a.rstrip("/") for a in allow]

    def allowed(rel: str) -> bool:
        return any(rel == a or rel.startswith(a + "/") for a in allow)

    changes = (
        [("added", p) for p in sorted(after.keys() - before.keys())]
        + [("removed", p) for p in sorted(before.keys() - after.keys())]
        + [("modified", p) for p in sorted(before.keys() & after.keys()) if before[p] != after[p]]
    )
    return {
        "allowed": [{"change": c, "path": p} for c, p in changes if allowed(p)],
        "violations": [{"change": c, "path": p} for c, p in changes if not allowed(p)],
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("snapshot")
    s.add_argument("--root", type=Path, required=True)
    s.add_argument("--out", type=Path, required=True)
    s.add_argument("--exclude", action="append", default=[])
    c = sub.add_parser("compare")
    c.add_argument("--root", type=Path, required=True)
    c.add_argument("--before", type=Path, required=True)
    c.add_argument("--allow", action="append", default=[])
    c.add_argument("--exclude", action="append", default=[])
    c.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)

    if args.cmd == "snapshot":
        hashes = snapshot(args.root, args.exclude)
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(hashes, indent=0, sort_keys=True))
        print(f"Snapshot of {len(hashes)} files written to {args.out}")
        return 0

    result = compare(json.loads(args.before.read_text()), snapshot(args.root, args.exclude), args.allow)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"Allowed changes: {len(result['allowed'])}")
        for item in result["allowed"][:50]:
            print(f"  {item['change']:8} {item['path']}")
        print(f"Violations: {len(result['violations'])}")
        for item in result["violations"]:
            print(f"  {item['change']:8} {item['path']}")
    return 1 if result["violations"] else 0


if __name__ == "__main__":
    sys.exit(main())
