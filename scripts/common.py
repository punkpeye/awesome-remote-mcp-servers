"""Shared loading helpers for validate.py, pr_check.py, render.py and health.py."""

from __future__ import annotations

import json
import re
import tomllib
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
TRANSPORTS = ("streamable-http", "sse")
AUTH = {"oauth": "OAuth", "api-key": "API key", "none": "No login"}
REQUIRED = (
    "name",
    "vendor",
    "endpoint",
    "transport",
    "auth",
    "docs_url",
    "category",
    "blurb",
    "official",
)
OPTIONAL = ("maintainer",)
GENERATED = (
    "README.md",
    "servers.json",
    "data/health.json",
    "docs/servers-without-login.md",
    "docs/servers-with-oauth.md",
)
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
Json = dict[str, Any]


def is_generated(path: str) -> bool:
    return path in GENERATED


def slugify(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def host_of(url: str) -> str:
    return (urlsplit(url).hostname or "").lower().rstrip(".")


def normalize_endpoint(url: str) -> str:
    """Key used to spot duplicates: lowercase scheme and host, no fragment or trailing slash."""
    parts = urlsplit(url.strip())
    return f"{parts.scheme.lower()}://{parts.netloc.lower()}{parts.path.rstrip('/')}"


def is_blocked(host: str, blocked: set[str]) -> bool:
    return any(host == domain or host.endswith(f".{domain}") for domain in blocked)


def read_entry(path: Path) -> tuple[Json | None, str | None]:
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except tomllib.TOMLDecodeError as exc:
        return None, f"entries/{path.name}: not valid TOML ({exc})"
    except UnicodeDecodeError:
        return None, f"entries/{path.name}: not UTF-8 text"
    return {**data, "slug": path.stem}, None


def load_entries(root: Path = ROOT) -> list[Json]:
    entries = []
    for path in sorted((root / "entries").glob("*.toml")):
        entry, error = read_entry(path)
        if entry is None:
            raise ValueError(error)
        entries.append(entry)
    return entries


def load_categories(root: Path = ROOT) -> list[Json]:
    data = tomllib.loads((root / "data" / "categories.toml").read_text(encoding="utf-8"))
    return list(data["category"])


def load_blocked(root: Path = ROOT) -> set[str]:
    lines = (root / "data" / "blocked_domains.txt").read_text(encoding="utf-8").splitlines()
    return {line.strip().lower() for line in lines if line.strip() and not line.startswith("#")}


def load_health(root: Path = ROOT) -> Json:
    path = root / "data" / "health.json"
    if not path.exists():
        return {"checked": None, "entries": {}}
    data: Json = json.loads(path.read_text(encoding="utf-8"))
    return data
