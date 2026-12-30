#!/usr/bin/env python3
"""Inventory a repository so an agent can plan a product map.

Usage:
    python3 survey.py [repo-dir] [--exclude PATH ...] [--commit SHA] [--json]

Reads only file names, manifests, license files, and env examples. Never reads
files under excluded paths (from --exclude and pm/config.yaml `exclude_paths`).
Prints a markdown report (or JSON with --json) covering: size and languages,
frameworks, likely platforms, monorepo packages, feature-bearing folders, API
specs, docs, feature flags, integration hints, and license-restricted paths.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys

sys.dont_write_bytecode = True
from collections import Counter
from pathlib import Path

IGNORE_DIRS = {
    ".git", "node_modules", "dist", "build", ".next", ".nuxt", "vendor", "Pods", "__pycache__",
    ".venv", "venv", "target", "coverage", ".turbo", ".cache", ".yarn", ".gradle", "DerivedData",
    ".idea", ".vscode", "out", ".expo", ".svelte-kit", "tmp", ".pilots",
}
SKILL_INSTALL_PARENTS = {".agents", ".claude", ".cursor"}
LANG_BY_EXT = {
    ".ts": "TypeScript", ".tsx": "TypeScript (React)", ".js": "JavaScript", ".jsx": "JavaScript (React)",
    ".mjs": "JavaScript", ".cjs": "JavaScript", ".py": "Python", ".rb": "Ruby", ".go": "Go",
    ".java": "Java", ".kt": "Kotlin", ".swift": "Swift", ".m": "Objective-C", ".dart": "Dart",
    ".cs": "C#", ".php": "PHP", ".rs": "Rust", ".scala": "Scala", ".ex": "Elixir", ".exs": "Elixir",
    ".vue": "Vue", ".svelte": "Svelte", ".sql": "SQL", ".graphql": "GraphQL", ".proto": "Protobuf",
    ".html": "HTML", ".erb": "Ruby templates", ".css": "CSS", ".scss": "SCSS",
}
JS_FRAMEWORKS = {
    "next": ("Next.js", "web"), "react": ("React", "web"), "vue": ("Vue", "web"), "nuxt": ("Nuxt", "web"),
    "@angular/core": ("Angular", "web"), "svelte": ("Svelte", "web"), "@remix-run/react": ("Remix", "web"),
    "vite": ("Vite", "web"), "react-native": ("React Native", "mobile"), "expo": ("Expo", "mobile"),
    "@capacitor/core": ("Capacitor", "mobile"), "electron": ("Electron", "desktop"), "@tauri-apps/api": ("Tauri", "desktop"),
    "express": ("Express", "api"), "@nestjs/core": ("NestJS", "api"), "fastify": ("Fastify", "api"), "koa": ("Koa", "api"),
    "hono": ("Hono", "api"), "graphql": ("GraphQL", "api"), "@apollo/server": ("Apollo Server", "api"),
    "@trpc/server": ("tRPC", "api"), "@mikro-orm/core": ("MikroORM", None), "typeorm": ("TypeORM", None),
    "prisma": ("Prisma", None), "@prisma/client": ("Prisma", None), "drizzle-orm": ("Drizzle", None),
    "sequelize": ("Sequelize", None), "mongoose": ("Mongoose (MongoDB)", None), "redis": ("Redis client", None),
    "ioredis": ("Redis client", None), "bullmq": ("BullMQ queues", None), "stripe": ("Stripe SDK", None),
    "commander": ("CLI (commander)", "cli"), "yargs": ("CLI (yargs)", "cli"),
}
PY_FRAMEWORKS = {
    "django": ("Django", "web"), "flask": ("Flask", "api"), "fastapi": ("FastAPI", "api"),
    "sqlalchemy": ("SQLAlchemy", None), "celery": ("Celery queues", None), "pydantic": ("Pydantic", None),
}
SIGNAL_DIRS = {
    "routes", "pages", "app", "screens", "views", "view", "shell", "controllers", "api", "models",
    "entities", "migrations", "schemas", "workflows", "jobs", "subscribers", "handlers", "services",
    "features", "modules", "resolvers", "components", "domain", "usecases", "use-cases", "commands",
    "events", "webhooks",
}
INTEGRATION_HINTS = {
    "STRIPE": "Stripe (payments)", "PAYPAL": "PayPal (payments)", "ADYEN": "Adyen (payments)",
    "SENDGRID": "SendGrid (email)", "MAILGUN": "Mailgun (email)", "RESEND": "Resend (email)", "SES": "AWS SES (email)",
    "TWILIO": "Twilio (SMS)", "S3": "AWS S3 (files)", "AWS": "AWS", "GCS": "Google Cloud Storage",
    "REDIS": "Redis", "DATABASE_URL": "SQL database", "POSTGRES": "Postgres", "MONGO": "MongoDB",
    "ALGOLIA": "Algolia (search)", "MEILI": "Meilisearch (search)", "ELASTIC": "Elasticsearch",
    "SENTRY": "Sentry (errors)", "SEGMENT": "Segment (analytics)", "POSTHOG": "PostHog (analytics)",
    "AMPLITUDE": "Amplitude (analytics)", "GOOGLE": "Google", "GITHUB": "GitHub", "AUTH0": "Auth0",
    "CLERK": "Clerk (auth)", "OPENAI": "OpenAI", "ANTHROPIC": "Anthropic", "SLACK": "Slack",
}
RESTRICTIVE = re.compile(r"enterprise|commercial|proprietary|business source|BUSL|elastic license|SSPL", re.I)
LICENSE_NOTICE = re.compile(
    r"not covered by|does not cover(?:\s+every|\s+the)?|excluded from(?:\s+the)?\s+.*\blicen[cs]e\b|"
    r"cannot pass those rights|all rights reserved",
    re.I,
)
CODE_FILE = re.compile(r"\.(?:[cm]?[jt]sx?|py|go|rb|java|kt|swift|dart|rs|m|mm|h|c|cpp)$", re.I)
LICENSE_NOTICE_NAMES = re.compile(
    r"^(?!.*\.(?:[cm]?[jt]sx?|py|go|rb|java|kt|swift|dart|rs|json|ya?ml)$)"
    r"(ASSETS|README|LICEN[CS]E|NOTICE)([.-][A-Za-z0-9-]+)?(\.(md|txt|rst))?$",
    re.I,
)
FLAG_CONTENT_SCAN = re.compile(
    r"growthbook|@growthbook|launchdarkly|statsig|unleash|optimizely|configcat|posthog",
    re.I,
)
FLAG_SCAN_EXTS = {".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".vue", ".svelte"}
NATIVE_FLAG_EXTS = {".swift", ".kt", ".kts", ".java", ".m", ".mm"}
NATIVE_FLAG_NAME = re.compile(
    r"(?:Experiment(?!al)|ABTest|A_BTest|FeatureFlags?|RemoteConfig)",
    re.I,
)
NATIVE_FLAG_CONTENT = re.compile(
    r"\b(?:class|struct|enum|object|protocol|interface|actor|typealias)\s+\w*"
    r"(?:Experiment(?!al)|ABTest|FeatureFlags?|RemoteConfig)\w*"
    r"|\b\w*(?:Experiment(?!al)|ABTest)\w*"
    r"|\bFeatureFlags?\b"
    r"|RemoteConfig|remoteConfig|FirebaseRemoteConfig",
)
NATIVE_LAYER_DIRS = {"ui", "util", "utils", "di", "base", "extensions"}
NATIVE_SOURCE_EXTS = {".kt", ".java", ".swift", ".m", ".mm"}
PLATFORM_SUFFIXES = (".ios.", ".android.", ".native.", ".web.")
MOBILE_CONFIG_NAMES = (
    "app.config.js", "app.config.ts", "app.config.mjs", "app.config.cjs", "app.json", "app.config.json",
)
MAX_LIST = 40


def _ref(rel: str, line: int) -> str:
    return f"`{rel}:{line}`"


def _append_capped(rows: list[str], item: str, limit: int = MAX_LIST) -> None:
    if len(rows) < limit:
        rows.append(item)


def parse_inline_exclude_list(rest: str) -> list[str] | None:
    rest = rest.strip()
    if not rest.startswith("["):
        return None
    close = rest.find("]")
    if close == -1:
        return None
    inner = rest[1:close].strip()
    if not inner:
        return []
    return [p.strip().strip("'\"") for p in inner.split(",") if p.strip()]


def load_config_excludes(repo: Path) -> list[str]:
    cfg = repo / "pm" / "config.yaml"
    if not cfg.exists():
        return []
    excludes, in_block = [], False
    for line in cfg.read_text().splitlines():
        if line.startswith("exclude_paths:"):
            rest = line.split(":", 1)[1].strip()
            inline = parse_inline_exclude_list(rest)
            if inline is not None:
                return inline
            if rest.startswith("["):
                in_block = True
                continue
            in_block = True
            continue
        if in_block:
            if line.strip().startswith("- "):
                excludes.append(line.strip()[2:].split("#")[0].strip().strip("'\""))
            elif line.strip() and not line.startswith(" "):
                break
    return excludes


def walk(repo: Path, excludes: list[str]):
    ex = [e.rstrip("/") for e in excludes]
    stack = [repo]
    while stack:
        d = stack.pop()
        try:
            entries = sorted(d.iterdir())
        except (PermissionError, FileNotFoundError):
            continue
        for p in entries:
            rel = p.relative_to(repo).as_posix()
            if any(rel == e or rel.startswith(e + "/") for e in ex):
                continue
            if p.is_dir():
                if p.name in IGNORE_DIRS or p.is_symlink():
                    continue
                if p.name == "skills" and p.parent.name in SKILL_INSTALL_PARENTS:
                    continue
                stack.append(p)
                yield p, rel, True
            else:
                yield p, rel, False


def _native_skip(rel: str) -> bool:
    parts = Path(rel).parts
    if any(part in IGNORE_DIRS or part == "Pods" for part in parts):
        return True
    if any(part == "skills" and i and parts[i - 1] in SKILL_INSTALL_PARENTS for i, part in enumerate(parts)):
        return True
    for part in parts:
        low = part.lower()
        if low in {"test", "tests", "androidtest", "unittest", "unittests"}:
            return True
        if low.endswith("tests") or low.endswith("uitests"):
            return True
    return False


def _iter_native(repo: Path, pattern: str):
    for path in sorted(repo.glob(pattern)):
        rel = path.relative_to(repo).as_posix()
        if _native_skip(rel):
            continue
        yield path, rel


def _read_text(path: Path) -> str:
    try:
        return path.read_text(errors="ignore")
    except OSError:
        return ""


def _gradle_block_names(text: str, header: str) -> list[tuple[str, int]]:
    lines = text.splitlines()
    found: list[tuple[str, int]] = []
    i = 0
    while i < len(lines):
        if re.search(rf"\b{re.escape(header)}\b", lines[i]):
            depth = lines[i].count("{") - lines[i].count("}")
            i += 1
            while i < len(lines) and depth <= 0:
                depth += lines[i].count("{") - lines[i].count("}")
                i += 1
            while i < len(lines) and depth > 0:
                line = lines[i]
                if depth == 1:
                    m = re.search(r"""(?:create|maybeCreate|register)\s*\(\s*['"]([^'"]+)['"]""", line)
                    if m:
                        found.append((m.group(1), i + 1))
                    else:
                        m = re.match(r"\s*([A-Za-z_][\w]*)\s*\{", line)
                        if m:
                            found.append((m.group(1), i + 1))
                depth += line.count("{") - line.count("}")
                i += 1
            continue
        i += 1
    return found


def _append_plist_signals(rows: list[str], rel: str, text: str, plist_name: str) -> None:
    in_schemes = False
    for i, line in enumerate(text.splitlines(), 1):
        if re.search(r"NS\w+UsageDescription", line):
            m = re.search(r"(NS\w+UsageDescription)", line)
            if m:
                _append_capped(rows, f"- iOS permission {m.group(1)} {_ref(rel, i)}")
        if "CFBundleURLSchemes" in line:
            in_schemes = True
            continue
        if in_schemes:
            if "</array>" in line:
                in_schemes = False
                continue
            m = re.search(r"<string>([^<]+)</string>", line)
            if m:
                _append_capped(rows, f"- URL scheme (plist) {m.group(1)} {_ref(rel, i)}")


def _append_manifest_signals(rows: list[str], rel: str, text: str) -> None:
    for i, line in enumerate(text.splitlines(), 1):
        if "android.permission." in line:
            _append_capped(rows, f"- Android permission {_ref(rel, i)}: {line.strip()[:100]}")
        if "android.intent.action.VIEW" in line or "<data " in line and "scheme" in line.lower():
            _append_capped(rows, f"- deep link / intent filter {_ref(rel, i)}: {line.strip()[:100]}")


def _append_native_mobile_signals(repo: Path, rows: list[str]) -> None:
    seen_deploy: dict[str, tuple[str, int]] = {}
    for path, rel in _iter_native(repo, "**/project.pbxproj"):
        text = _read_text(path)
        for i, line in enumerate(text.splitlines(), 1):
            m = re.search(r"IPHONEOS_DEPLOYMENT_TARGET\s*=\s*([0-9.]+)", line)
            if m and m.group(1) not in seen_deploy:
                seen_deploy[m.group(1)] = (rel, i)
    for value, (rel, line) in sorted(seen_deploy.items()):
        _append_capped(rows, f"- iOS deployment target {value} {_ref(rel, line)}")

    for path, rel in list(_iter_native(repo, "**/build.gradle")) + list(_iter_native(repo, "**/build.gradle.kts")):
        text = _read_text(path)
        for i, line in enumerate(text.splitlines(), 1):
            if re.search(r"\bminSdk(?:Version)?\b", line):
                _append_capped(rows, f"- Android minSdk {_ref(rel, i)}: {line.strip()[:100]}")
            if re.search(r"\btargetSdk(?:Version)?\b", line):
                _append_capped(rows, f"- Android targetSdk {_ref(rel, i)}: {line.strip()[:100]}")
        for name, line in _gradle_block_names(text, "productFlavors"):
            _append_capped(rows, f"- Android product flavor {name} {_ref(rel, line)}")
        for name, line in _gradle_block_names(text, "buildTypes"):
            _append_capped(rows, f"- Android build type {name} {_ref(rel, line)}")

    for path, rel in _iter_native(repo, "**/*.entitlements"):
        text = _read_text(path)
        for i, line in enumerate(text.splitlines(), 1):
            low = line.lower()
            if "aps-environment" in low:
                _append_capped(rows, f"- push entitlement {_ref(rel, i)}")
            if "associated-domains" in low:
                _append_capped(rows, f"- associated domains {_ref(rel, i)}")
            if "application-groups" in low:
                _append_capped(rows, f"- app groups {_ref(rel, i)}")
            if "in-app-payments" in low or "merchant." in low:
                _append_capped(rows, f"- payments entitlement {_ref(rel, i)}")

    for path, rel in _iter_native(repo, "**/fastlane/Fastfile"):
        text = _read_text(path)
        for i, line in enumerate(text.splitlines(), 1):
            m = re.search(r"\blane\s+:([A-Za-z0-9_]+)", line)
            if m:
                _append_capped(rows, f"- Fastlane lane {m.group(1)} {_ref(rel, i)}")

    for path, rel in _iter_native(repo, "**/ci_scripts"):
        if path.is_dir():
            _append_capped(rows, f"- Xcode Cloud scripts `{rel}/`")

    for path, rel in _iter_native(repo, "**/PrivacyInfo.xcprivacy"):
        _append_capped(rows, f"- privacy manifest {_ref(rel, 1)}")

    for path, rel in _iter_native(repo, "**/*Info.plist"):
        if path.name == "Info.plist" and rel.startswith("ios/"):
            continue
        _append_plist_signals(rows, rel, _read_text(path), path.name)

    for path, rel in _iter_native(repo, "**/AndroidManifest.xml"):
        if rel.startswith("android/"):
            continue
        _append_manifest_signals(rows, rel, _read_text(path))


def extract_mobile_app_signals(repo: Path) -> list[str]:
    rows: list[str] = []

    for name in MOBILE_CONFIG_NAMES:
        path = repo / name
        if not path.is_file():
            continue
        try:
            text = path.read_text(errors="ignore")
        except OSError:
            continue
        rel = path.relative_to(repo).as_posix()
        for i, line in enumerate(text.splitlines(), 1):
            low = line.lower()
            if re.search(r"\bscheme\s*:\s*['\"]", line):
                m = re.search(r"scheme\s*:\s*['\"]([^'\"]+)", line)
                if m:
                    _append_capped(rows, f"- URL scheme {m.group(1)} {_ref(rel, i)}")
            if re.search(r"NS\w+UsageDescription", line):
                m = re.search(r"(NS\w+UsageDescription)", line)
                if m:
                    _append_capped(rows, f"- iOS permission key {m.group(1)} {_ref(rel, i)}")
            if "blockedpermissions" in low or "permissions" in low:
                if re.search(r"android\.permission\.|ACCESS_", line, re.I):
                    _append_capped(rows, f"- Android permission (config) {_ref(rel, i)}: {line.strip()[:100]}")
            if "applinks:" in low or "webcredentials:" in low or "appclips:" in low:
                _append_capped(rows, f"- associated domain / link {_ref(rel, i)}: {line.strip()[:120]}")
            if "associateddomains" in low.replace(" ", ""):
                _append_capped(rows, f"- associated domains {_ref(rel, i)}")
            if "deploymenttarget" in low.replace("_", "").replace(" ", ""):
                _append_capped(rows, f"- iOS deployment target {_ref(rel, i)}: {line.strip()[:100]}")
            if "minsdkversion" in low.replace(" ", ""):
                _append_capped(rows, f"- Android minSdkVersion {_ref(rel, i)}: {line.strip()[:100]}")
            if "targetsdkversion" in low.replace(" ", ""):
                _append_capped(rows, f"- Android targetSdkVersion {_ref(rel, i)}: {line.strip()[:100]}")
            if "supportstablet" in low.replace(" ", ""):
                _append_capped(rows, f"- supportsTablet {_ref(rel, i)}: {line.strip()[:80]}")
            if "uisupportedinterfaceorientations" in low.replace(" ", ""):
                _append_capped(rows, f"- orientation {_ref(rel, i)}: {line.strip()[:100]}")
            if "runtimeversion" in low.replace(" ", ""):
                _append_capped(rows, f"- runtimeVersion {_ref(rel, i)}: {line.strip()[:100]}")
            if re.search(r"updates\s*:\s*\{|url\s*:\s*['\"]https?://", line) and "update" in low:
                if "url" in low:
                    _append_capped(rows, f"- updates URL {_ref(rel, i)}: {line.strip()[:120]}")
            if "intentfilters" in low.replace(" ", ""):
                _append_capped(rows, f"- Android intent filters {_ref(rel, i)}")
        if name == "app.json":
            try:
                data = json.loads(text)
            except json.JSONDecodeError:
                data = {}
            expo = data.get("expo", data)
            scheme = expo.get("scheme")
            if scheme:
                _append_capped(rows, f"- URL scheme {scheme} `{rel}`")

    eas = repo / "eas.json"
    if eas.is_file():
        try:
            eas_data = json.loads(eas.read_text(errors="ignore"))
        except (OSError, json.JSONDecodeError):
            eas_data = {}
        for prof, cfg in sorted((eas_data.get("build") or {}).items()):
            if prof == "base" or not isinstance(cfg, dict):
                continue
            ch = cfg.get("channel", "")
            label = f"channel `{ch}`" if ch else "no channel"
            _append_capped(rows, f"- EAS build profile `{prof}` ({label}) `eas.json`")

    for pattern in ("ios/**/Info.plist", "android/**/AndroidManifest.xml"):
        for path in sorted(repo.glob(pattern))[:30]:
            if any(part in IGNORE_DIRS for part in path.parts):
                continue
            try:
                text = path.read_text(errors="ignore")
            except OSError:
                continue
            rel = path.relative_to(repo).as_posix()
            for i, line in enumerate(text.splitlines(), 1):
                if re.search(r"NS\w+UsageDescription", line):
                    m = re.search(r"(NS\w+UsageDescription)", line)
                    if m:
                        _append_capped(rows, f"- iOS permission {m.group(1)} {_ref(rel, i)}")
                if "android.permission." in line:
                    _append_capped(rows, f"- Android permission {_ref(rel, i)}: {line.strip()[:100]}")
                if "android.intent.action.VIEW" in line or "<data " in line and "scheme" in line.lower():
                    _append_capped(rows, f"- deep link / intent filter {_ref(rel, i)}: {line.strip()[:100]}")
                if "CFBundleURLSchemes" in line or "<string>" in line and path.name == "Info.plist":
                    if "://" in line or re.search(r"<string>[a-z]", line, re.I):
                        if "UsageDescription" not in line:
                            _append_capped(rows, f"- URL scheme (plist) {_ref(rel, i)}: {line.strip()[:80]}")

    for label, glob_pat in (
        ("native module folder", "modules/*"),
        ("Expo plugin folder", "plugins/*"),
        ("targets folder", "targets/*"),
    ):
        for path in sorted(repo.glob(glob_pat))[:20]:
            if path.is_dir():
                _append_capped(rows, f"- {label} `{path.relative_to(repo).as_posix()}/`")

    for path in sorted(repo.glob("ios/**/*"))[:200]:
        if path.is_dir() and "extension" in path.name.lower():
            _append_capped(rows, f"- iOS extension `{path.relative_to(repo).as_posix()}/`")

    _append_native_mobile_signals(repo, rows)
    return rows


def git_commit(repo: Path) -> str | None:
    try:
        out = subprocess.run(["git", "-C", str(repo), "rev-parse", "HEAD"], capture_output=True, text=True, timeout=10)
        return out.stdout.strip() or None if out.returncode == 0 else None
    except Exception:  # noqa: BLE001
        return None


def _is_excluded(rel: str, excludes: list[str]) -> bool:
    return any(rel == e or rel.startswith(e + "/") for e in excludes)


def _android_package_roots(src: Path) -> list[Path]:
    roots: list[Path] = []

    def visit(d: Path) -> None:
        try:
            kids = sorted(p for p in d.iterdir() if p.is_dir() and p.name not in IGNORE_DIRS)
            files = [p for p in d.iterdir() if p.is_file() and p.suffix.lower() in {".kt", ".java"}]
        except OSError:
            return
        if len(kids) == 1 and not files:
            visit(kids[0])
            return
        if len(kids) > 1 and not files:
            for kid in kids:
                visit(kid)
            return
        roots.append(d)

    if src.is_dir():
        visit(src)
    return roots


def native_feature_dirs(repo: Path, excludes: list[str]) -> list[str]:
    found: list[str] = []

    def add_children(folder: Path) -> None:
        try:
            children = sorted(p for p in folder.iterdir() if p.is_dir())
        except OSError:
            return
        for child in children:
            if child.name.lower() in NATIVE_LAYER_DIRS or child.name in IGNORE_DIRS:
                continue
            rel = child.relative_to(repo).as_posix()
            if _native_skip(rel) or _is_excluded(rel, excludes):
                continue
            found.append(rel)

    for gradle_name in ("build.gradle", "build.gradle.kts"):
        for path, rel in _iter_native(repo, f"**/{gradle_name}"):
            if _is_excluded(rel, excludes):
                continue
            text = _read_text(path)
            if "com.android.application" not in text:
                continue
            module = path.parent
            for src_name in ("java", "kotlin"):
                src = module / "src" / "main" / src_name
                for root in _android_package_roots(src):
                    add_children(root)

    for path, rel in _iter_native(repo, "**/Package.swift"):
        if _is_excluded(rel, excludes):
            continue
        sources = path.parent / "Sources"
        if not sources.is_dir():
            continue
        try:
            packages = sorted(p for p in sources.iterdir() if p.is_dir())
        except OSError:
            continue
        for pkg in packages:
            add_children(pkg)

    for path, rel in _iter_native(repo, "**/*.xcodeproj"):
        if _is_excluded(rel, excludes):
            continue
        app_dir = path.parent / path.stem
        if not app_dir.is_dir():
            continue
        code_dirs = [app_dir]
        code = app_dir / "Code"
        if code.is_dir():
            code_dirs.append(code)
        flat = False
        for folder in code_dirs:
            try:
                files = [p for p in folder.iterdir() if p.is_file() and p.suffix.lower() in NATIVE_SOURCE_EXTS]
                dirs = [p for p in folder.iterdir() if p.is_dir()]
            except OSError:
                continue
            if len(files) >= 8 and len(files) > len(dirs):
                flat = True
                break
        if flat:
            add_children(app_dir)
    return found


def native_workspace_packages(repo: Path, excludes: list[str]) -> list[dict]:
    packages: list[dict] = []
    for path, rel in _iter_native(repo, "**/Package.swift"):
        if _is_excluded(rel, excludes):
            continue
        text = _read_text(path)
        m = re.search(r'name:\s*"([^"]+)"', text)
        packages.append({
            "path": str(Path(rel).parent) if Path(rel).parent.as_posix() != "." else ".",
            "name": m.group(1) if m else path.parent.name,
            "description": "",
        })
    for settings_name in ("settings.gradle", "settings.gradle.kts"):
        for path, rel in _iter_native(repo, f"**/{settings_name}"):
            if _is_excluded(rel, excludes):
                continue
            text = _read_text(path)
            base = path.parent
            for m in re.finditer(r"""include\s*\(?\s*((?:['"][^'"]+['"]\s*,?\s*)+)\)?""", text):
                for raw in re.findall(r"""['"]([^'"]+)['"]""", m.group(1)):
                    mod = raw.lstrip(":").replace(":", "/")
                    mod_path = (base / mod).relative_to(repo).as_posix() if (base / mod).exists() else mod
                    packages.append({
                        "path": mod_path,
                        "name": raw.lstrip(":"),
                        "description": "",
                    })
    return packages


def survey(repo: Path, excludes: list[str], commit: str | None) -> dict:
    langs, files, dirs = Counter(), 0, 0
    manifests, signal_dirs, api_specs, docs, flags, env_examples, licenses = [], Counter(), [], [], [], [], []
    frameworks, platforms = {}, set()
    packages = []
    mobile_markers = []
    platform_suffix_counts = Counter()

    for path, rel, is_dir in walk(repo, excludes):
        if is_dir:
            dirs += 1
            if path.name.lower() in SIGNAL_DIRS and not rel.startswith(".github/"):
                signal_dirs[rel] += 1
            if path.name.endswith(".xcodeproj"):
                mobile_markers.append(rel)
                platforms.add("mobile")
            if "feature-flag" in path.name.lower() or "featureflag" in path.name.lower():
                flags.append(rel)
            continue
        files += 1
        name, low = path.name, path.name.lower()
        lang = LANG_BY_EXT.get(path.suffix.lower())
        if lang:
            langs[lang] += 1
        for suffix in PLATFORM_SUFFIXES:
            if suffix in rel:
                platform_suffix_counts[suffix] += 1
        suffix = path.suffix.lower()
        if (suffix in FLAG_SCAN_EXTS or suffix in NATIVE_FLAG_EXTS) and len(flags) < 200:
            try:
                snippet = path.read_text(errors="ignore")[:12000]
            except OSError:
                snippet = ""
            if suffix in FLAG_SCAN_EXTS and FLAG_CONTENT_SCAN.search(snippet):
                flags.append(rel)
            elif suffix in NATIVE_FLAG_EXTS and (
                FLAG_CONTENT_SCAN.search(snippet) or NATIVE_FLAG_CONTENT.search(snippet)
            ):
                flags.append(rel)
        if LICENSE_NOTICE_NAMES.match(name) and path not in licenses:
            licenses.append(path)
        if name in ("package.json", "pyproject.toml", "requirements.txt", "Gemfile", "go.mod", "pom.xml",
                    "build.gradle", "build.gradle.kts", "pubspec.yaml", "Podfile", "Package.swift", "Cargo.toml",
                    "composer.json", "mix.exs", "pnpm-workspace.yaml", "turbo.json", "nx.json", "lerna.json"):
            manifests.append(rel)
        if re.search(r"(openapi|swagger).*\.(ya?ml|json)$", low) or low.endswith((".graphql", ".gql", ".proto")):
            api_specs.append(rel)
        if low in ("readme.md", "agents.md", "claude.md", "contributing.md", "architecture.md") or "/adr/" in rel.lower():
            docs.append(rel)
        if ("feature-flag" in low or "featureflag" in low or "feature_flag" in low) and len(flags) < 200:
            flags.append(rel)
        if path.suffix.lower() in NATIVE_FLAG_EXTS and NATIVE_FLAG_NAME.search(path.stem) and len(flags) < 200:
            flags.append(rel)
        if low.startswith(".env") and ("example" in low or "template" in low or "sample" in low):
            env_examples.append(path)
        if "license" in low and path.suffix.lower() in ("", ".md", ".txt") and path not in licenses:
            licenses.append(path)
        if name == "AndroidManifest.xml":
            mobile_markers.append(rel)
            platforms.add("mobile")

    for rel in manifests:
        path = repo / rel
        try:
            text = path.read_text(errors="ignore")
        except OSError:
            continue
        if path.name == "package.json":
            try:
                pkg = json.loads(text)
            except json.JSONDecodeError:
                continue
            deps = {**pkg.get("dependencies", {}), **pkg.get("devDependencies", {}), **pkg.get("peerDependencies", {})}
            for dep, (label, plat) in JS_FRAMEWORKS.items():
                if dep in deps:
                    frameworks.setdefault(label, []).append(rel)
                    if plat:
                        platforms.add(plat)
            if pkg.get("bin"):
                platforms.add("cli")
            if rel != "package.json" and pkg.get("name"):
                packages.append({"path": str(Path(rel).parent), "name": pkg.get("name"),
                                 "description": (pkg.get("description") or "")[:140]})
        elif path.name in ("pyproject.toml", "requirements.txt"):
            for dep, (label, plat) in PY_FRAMEWORKS.items():
                if re.search(rf"(?im)^\s*[\"']?{dep}\b", text):
                    frameworks.setdefault(label, []).append(rel)
                    if plat:
                        platforms.add(plat)
        elif path.name == "Gemfile" and re.search(r"gem ['\"]rails['\"]", text):
            frameworks.setdefault("Ruby on Rails", []).append(rel)
            platforms.add("web")
        elif path.name == "go.mod":
            frameworks.setdefault("Go module", []).append(rel)
            platforms.add("api")
        elif path.name in ("pom.xml", "build.gradle", "build.gradle.kts"):
            if "spring-boot" in text:
                frameworks.setdefault("Spring Boot", []).append(rel)
                platforms.add("api")
            if "com.android.application" in text:
                frameworks.setdefault("Android app", []).append(rel)
                platforms.add("mobile")
        elif path.name == "pubspec.yaml" and "flutter" in text:
            frameworks.setdefault("Flutter", []).append(rel)
            platforms.add("mobile")
        elif path.name in ("Podfile", "Package.swift"):
            frameworks.setdefault("iOS / Swift", []).append(rel)
            platforms.add("mobile")

    if mobile_markers:
        packages.extend(native_workspace_packages(repo, excludes))
        for rel in native_feature_dirs(repo, excludes):
            signal_dirs[rel] += 1

    if len(packages) >= 8:
        platforms.add("platform")

    integrations = Counter()
    env_keys = []
    for env in env_examples[:20]:
        for line in env.read_text(errors="ignore").splitlines():
            key = line.split("=", 1)[0].strip()
            if re.fullmatch(r"[A-Z][A-Z0-9_]+", key):
                env_keys.append(key)
                for hint, label in INTEGRATION_HINTS.items():
                    if hint in key:
                        integrations[label] += 1

    restricted = []
    for lic in licenses:
        try:
            text = lic.read_text(errors="ignore")
        except OSError:
            continue
        if RESTRICTIVE.search(text[:5000]) or LICENSE_NOTICE.search(text[:8000]):
            paths = sorted(set(re.findall(r"`([\w@.\-\[\]/]+/?)`", text)))
            paths = [p for p in paths if "/" in p and not p.startswith("@")]
            if not re.search(r"licen[cs]e", lic.name, re.I):
                # Notices like ASSETS.md cite source files only to say where an asset is used.
                paths = [p for p in paths if not CODE_FILE.search(p)]
            if lic.name.lower().startswith("readme"):
                # READMEs mention folders for navigation, not to restrict them.
                paths = [p for p in paths if not p.endswith("/")]
            restricted.append({"file": lic.relative_to(repo).as_posix(), "listed_paths": paths[:200]})

    mobile_signals = extract_mobile_app_signals(repo) if mobile_markers else []
    for suffix, count in sorted(platform_suffix_counts.items()):
        if count and len(mobile_signals) < MAX_LIST + 10:
            mobile_signals.append(f"- platform-suffixed files `{suffix}`*: {count}")

    return {
        "repo": str(repo),
        "commit": commit or git_commit(repo) or "none",
        "files": files,
        "dirs": dirs,
        "languages": langs.most_common(12),
        "frameworks": {k: sorted(set(v))[:5] for k, v in sorted(frameworks.items())},
        "platform_guess": sorted(platforms) or ["unknown"],
        "manifests": sorted(manifests)[:60],
        "workspace_packages": sorted(packages, key=lambda p: p["path"])[:150],
        "feature_dirs": sorted(signal_dirs)[:120],
        "api_specs": sorted(api_specs)[:40],
        "docs": sorted(docs)[:60],
        "feature_flags": sorted(set(flags))[:60],
        "mobile_markers": sorted(mobile_markers)[:20],
        "mobile_signals": mobile_signals[:MAX_LIST + 10],
        "env_keys": sorted(set(env_keys))[:80],
        "integration_hints": integrations.most_common(30),
        "restricted_licenses": restricted,
        "excluded": excludes,
    }


def to_markdown(s: dict) -> str:
    out = [f"# Repository survey\n", f"- Repo: `{s['repo']}`", f"- Commit: `{s['commit']}`",
           f"- Size: {s['files']} files in {s['dirs']} folders (dependencies and build output skipped)",
           f"- Platform guess: {', '.join(s['platform_guess'])}",
           f"- Excluded paths: {', '.join(s['excluded']) or 'none'}\n"]

    def section(title, rows):
        out.append(f"## {title}\n")
        out.extend(rows or ["- none found"])
        out.append("")

    section("Languages (file count)", [f"- {l}: {n}" for l, n in s["languages"]])
    section("Frameworks and libraries", [f"- {k} (in {', '.join(v)})" for k, v in s["frameworks"].items()])
    section("Workspace packages", [f"- `{p['path']}` {p['name']}: {p['description']}" for p in s["workspace_packages"]])
    section("Feature-bearing folders", [f"- `{d}`" for d in s["feature_dirs"]])
    section("API specs", [f"- `{p}`" for p in s["api_specs"]])
    section("Existing docs", [f"- `{p}`" for p in s["docs"]])
    section("Feature flags", [f"- `{p}`" for p in s["feature_flags"]])
    section("Mobile markers", [f"- `{p}`" for p in s["mobile_markers"]])
    section("Environment keys (names only)", [f"- `{k}`" for k in s["env_keys"]])
    if s["mobile_markers"]:
        section("Mobile app signals", s["mobile_signals"])
    section("Integration hints (from env examples)", [f"- {l}" for l, _ in s["integration_hints"]])
    rows = []
    for r in s["restricted_licenses"]:
        rows.append(f"- `{r['file']}` uses restrictive wording. Paths it lists (propose as exclude_paths):")
        rows.extend(f"  - `{p}`" for p in r["listed_paths"]) if r["listed_paths"] else rows.append("  - (no paths listed; read the file)")
    section("License-restricted areas", rows)
    return "\n".join(out)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("repo", nargs="?", default=".", type=Path)
    ap.add_argument("--exclude", action="append", default=[], help="repo-relative path to skip (repeatable)")
    ap.add_argument("--commit", default=None, help="commit SHA when the repo has no git metadata")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    repo = args.repo.resolve()
    if not repo.is_dir():
        print(f"Not a directory: {repo}", file=sys.stderr)
        return 2
    excludes = sorted(set(args.exclude + load_config_excludes(repo)))
    result = survey(repo, excludes, args.commit)
    print(json.dumps(result, indent=2) if args.json else to_markdown(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
