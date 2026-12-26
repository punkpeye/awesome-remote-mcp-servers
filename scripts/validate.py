"""Validate entries/*.toml without network access. Exit 1 and print each problem if any fail.

Usage: python scripts/validate.py                    (every entry)
       python scripts/validate.py entries/a.toml     (only these files, duplicates against all)
"""

from __future__ import annotations

import ipaddress
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

from common import (
    AUTH,
    OPTIONAL,
    REQUIRED,
    ROOT,
    SLUG,
    TRANSPORTS,
    Json,
    host_of,
    is_blocked,
    load_blocked,
    load_categories,
    normalize_endpoint,
    read_entry,
    slugify,
)

MAX_BLURB = 140
BOOLEANS = ("official", "maintainer")
SALES_WORDS = re.compile(
    r"#\s?1\b|\b(best|ultimate|leading|world[- ]class|revolutionary|game[- ]chang\w+|"
    r"cutting[- ]edge|blazing\w*|must[- ]have|unrivall?ed)\b",
    re.IGNORECASE,
)


def _check_types(label: str, fields: Json) -> list[str]:
    problems = []
    for key, value in fields.items():
        if key in BOOLEANS and not isinstance(value, bool):
            problems.append(f"{label}: '{key}' must be true or false")
        elif key not in BOOLEANS and (not isinstance(value, str) or not value.strip()):
            problems.append(f"{label}: '{key}' must be a non-empty string")
    return problems


def _is_public_name(host: str) -> bool:
    """A real host name: not an IP address, localhost or a local suffix."""
    try:
        ipaddress.ip_address(host)
    except ValueError:
        return "." in host and not host.endswith((".local", ".localhost", ".internal", ".test"))
    return False


def _check_url(label: str, key: str, url: str, blocked: set[str]) -> list[str]:
    host = host_of(url)
    if not url.startswith("https://") or " " in url:
        return [f"{label}: '{key}' must start with https://"]
    if not _is_public_name(host):
        return [f"{label}: '{key}' must be a public host name, not localhost or an IP address"]
    if urlsplit(url).username is not None:
        return [f"{label}: '{key}' must not contain a user name or password"]
    if is_blocked(host, blocked):
        return [f"{label}: '{host}' is a tunnel, preview host or directory; use your own domain"]
    if key == "endpoint" and ("?" in url or "#" in url):
        return [f"{label}: 'endpoint' must have no query string or fragment"]
    return []


def _check_blurb(label: str, blurb: str, name: str) -> list[str]:
    problems = []
    if re.match(rf"{re.escape(name)}(?=[\s.,!?:-])", blurb, re.IGNORECASE):
        problems.append(f"{label}: blurb must not start with the name '{name}'")
    if not re.match(r"^[A-Z0-9]", blurb) or not blurb.endswith("."):
        problems.append(f"{label}: blurb must start with a capital letter and end with a period")
    if len(blurb) > MAX_BLURB:
        problems.append(f"{label}: blurb is {len(blurb)} characters; the limit is {MAX_BLURB}")
    if "://" in blurb or "](" in blurb or "`" in blurb:
        problems.append(f"{label}: blurb must be plain text without links or code")
    sales = SALES_WORDS.search(blurb)
    if sales:
        problems.append(f"{label}: blurb must say what it does; remove '{sales.group(0)}'")
    return problems


def check_entry(entry: Json, categories: set[str], blocked: set[str]) -> list[str]:
    label = f"entries/{entry['slug']}.toml"
    fields = {k: v for k, v in entry.items() if k != "slug"}
    problems = [f"{label}: missing required field '{key}'" for key in REQUIRED if key not in fields]
    unknown = set(fields) - set(REQUIRED) - set(OPTIONAL)
    if unknown:
        problems.append(f"{label}: unknown field(s) {', '.join(sorted(unknown))}")
    problems = problems or _check_types(label, fields)
    if problems:
        return problems
    if not SLUG.fullmatch(entry["slug"]) or entry["slug"] != slugify(fields["name"]):
        problems.append(
            f"{label}: file name must match the name; rename it to "
            f"entries/{slugify(fields['name'])}.toml"
        )
    if fields["transport"] == "stdio":
        problems.append(f"{label}: local stdio servers belong in awesome-mcp-servers")
    elif fields["transport"] not in TRANSPORTS:
        problems.append(f"{label}: transport must be one of {', '.join(TRANSPORTS)}")
    if fields["auth"] not in AUTH:
        problems.append(f"{label}: auth must be one of {', '.join(AUTH)}")
    if fields["category"] not in categories:
        problems.append(f"{label}: category must be one of {', '.join(sorted(categories))}")
    problems += _check_url(label, "endpoint", fields["endpoint"], blocked)
    problems += _check_url(label, "docs_url", fields["docs_url"], blocked)
    return problems + _check_blurb(label, fields["blurb"], fields["name"])


def validate(root: Path = ROOT, only: set[str] | None = None) -> list[str]:
    """Check every entry, or only the slugs in `only` (duplicates are checked against all)."""
    categories = {str(c["id"]) for c in load_categories(root)}
    blocked = load_blocked(root)
    problems: list[str] = []
    seen: dict[str, str] = {}
    for path in sorted((root / "entries").glob("*.toml")):
        selected = only is None or path.stem in only
        entry, error = read_entry(path)
        if entry is None:
            problems += [str(error)] if selected else []
            continue
        if selected:
            problems += check_entry(entry, categories, blocked)
        key = normalize_endpoint(str(entry.get("endpoint", "")))
        other = seen.setdefault(key, path.stem)
        if other != path.stem and (selected or other in (only or ())):
            new, old = (path.stem, other) if selected else (other, path.stem)
            problems.append(
                f"entries/{new}.toml: {key} is already in entries/{old}.toml; edit that file "
                "instead"
            )
    return problems


def main(argv: list[str], root: Path = ROOT) -> int:
    missing = [arg for arg in argv if not (root / "entries" / f"{Path(arg).stem}.toml").exists()]
    if missing:
        print("\n".join(f"{arg}: file not found" for arg in missing))
        return 1
    only = {Path(arg).stem for arg in argv} if argv else None
    problems = validate(root, only)
    for problem in problems:
        print(problem)
    checked = len(only) if only is not None else len(list((root / "entries").glob("*.toml")))
    print(f"{checked} entries checked, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
