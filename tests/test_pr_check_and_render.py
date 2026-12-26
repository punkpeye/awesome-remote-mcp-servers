from __future__ import annotations

import json
import subprocess
from pathlib import Path

import pytest
import render
from common import ROOT, load_entries
from conftest import SERVER, server, write_entry
from pr_check import check_pr, main

NEW = server(name="New", endpoint="https://mcp.new.example/mcp")
EMPTY: dict[str, object] = {"checked": None, "entries": {}}


def test_one_file_pr_passes(repo: Path) -> None:
    write_entry(repo, "new", NEW)
    assert check_pr([("A", "entries/new.toml")], repo) == []


@pytest.mark.parametrize(
    "path", ["README.md", "servers.json", "data/health.json", "docs/servers-with-oauth.md"]
)
def test_pr_touching_generated_file_fails(repo: Path, path: str) -> None:
    write_entry(repo, "new", NEW)
    problems = check_pr([("A", "entries/new.toml"), ("M", path)], repo)
    assert len(problems) == 1 and problems[0].startswith(f"{path} is generated after merge")


def test_one_server_per_pr_and_nothing_else(repo: Path) -> None:
    write_entry(repo, "new", NEW)
    two = [("A", "entries/new.toml"), ("M", "entries/example.toml")]
    assert check_pr(two, repo)[0].startswith("one entry per PR; this PR changes 2")
    mixed = [("A", "entries/new.toml"), ("M", "docs/vs-punkpeye.md")]
    assert "also changed: docs/vs-punkpeye.md" in check_pr(mixed, repo)[0]


def _git(repo: Path, *args: str) -> None:
    identity = ["-c", "user.name=t", "-c", "user.email=t@example.com"]
    subprocess.run(["git", *identity, *args], cwd=repo, check=True, capture_output=True)


def test_main_against_git_base(repo: Path) -> None:
    _git(repo, "init", "-b", "develop")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-m", "base")
    _git(repo, "checkout", "-b", "pr")
    write_entry(repo, "new", NEW)
    write_entry(repo, "$(id)", server(name="Odd", endpoint="https://mcp.odd.example/mcp"))
    _git(repo, "add", "-A")
    _git(repo, "commit", "-m", "add")
    assert main(["--base", "develop"], repo) == 1
    out = repo / "outputs"
    assert main(["--base", "develop", "--outputs", str(out)], repo) == 0
    assert out.read_text() == "code=false\nentries=entries/new.toml\n"


def test_item() -> None:
    health = {"checked": "x", "entries": {"example": {"state": "ok", "era": "modern"}}}
    assert render.item({"slug": "example", **SERVER}, health) == (
        "- [Example](https://example.com/docs/mcp) - Finds and updates tasks in one place. "
        "Endpoint: `https://mcp.example.com/mcp`. No login, official, modern MCP."
    )
    entry = {"slug": "example", **server(auth="oauth", official=False, transport="sse")}
    broken = {"checked": "x", "entries": {"example": {"state": "broken"}}}
    assert render.item(entry, broken).endswith(
        "OAuth, HTTP+SSE (deprecated), run by Example Inc., **broken**."
    )
    unknown = {"checked": "x", "entries": {"example": {"state": "unknown"}}}
    assert "unknown" not in render.item(entry, unknown)


def test_outputs(repo: Path) -> None:
    write_entry(repo, "new", server(**{**NEW, "auth": "oauth", "category": "docs"}))
    files = render.outputs(repo)
    readme = files[repo / "README.md"]
    assert "**2 servers**, 1 of them without a login." in readme
    assert readme.index("## Documentation") < readme.index("## Project Work and Notes")
    assert "[Example]" in files[repo / "docs" / "servers-without-login.md"]
    assert "[New]" in files[repo / "docs" / "servers-with-oauth.md"]
    data = json.loads(files[repo / "servers.json"])
    assert data["count"] == 2 and data["servers"][0]["health"] == "unchecked"
    assert SERVER.items() <= data["servers"][0].items()
    assert render.main([], repo) == 0 and render.main(["--check"], repo) == 0
    write_entry(repo, "new", server(**{**NEW, "blurb": "Finds notes."}))
    assert render.main(["--check"], repo) == 1


def test_every_seed_entry_is_in_the_readme() -> None:
    readme = render.outputs(ROOT)[ROOT / "README.md"]
    assert all(f"`{entry['endpoint']}`" in readme for entry in load_entries(ROOT))
