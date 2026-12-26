from __future__ import annotations

from pathlib import Path

import pytest
from conftest import ROOT, SERVER, server, write_entry
from validate import main, validate

E = "entries/example.toml"


def test_seed_entries_are_valid() -> None:
    assert validate(ROOT) == []


@pytest.mark.parametrize("key", list(SERVER))
def test_missing_required_field_fails(repo: Path, key: str) -> None:
    write_entry(repo, "example", {k: v for k, v in SERVER.items() if k != key})
    assert validate(repo) == [f"{E}: missing required field '{key}'"]


def test_unknown_field_and_types(repo: Path) -> None:
    write_entry(repo, "example", server(tools=5))
    assert validate(repo) == [f"{E}: unknown field(s) tools"]
    write_entry(repo, "example", server(official="yes", vendor=""))
    assert validate(repo) == [
        f"{E}: 'vendor' must be a non-empty string",
        f"{E}: 'official' must be true or false",
    ]


def test_slug_must_equal_file_name(repo: Path) -> None:
    (repo / E).unlink()
    write_entry(repo, "example-server", SERVER)
    assert validate(repo) == [
        f"entries/example-server.toml: file name must match the name; rename it to {E}"
    ]


def test_transport_and_auth_enums(repo: Path) -> None:
    write_entry(repo, "example", server(transport="websocket", auth="basic", category="misc"))
    problems = " | ".join(validate(repo))
    assert "transport must be one of streamable-http, sse" in problems
    assert "auth must be one of oauth, api-key, none" in problems
    assert "category must be one of analytics, business, cloud" in problems
    write_entry(repo, "example", server(transport="stdio"))
    assert "local stdio servers belong in awesome-mcp-servers" in validate(repo)[0]
    write_entry(repo, "example", server(transport="sse", auth="api-key"))
    assert validate(repo) == []


@pytest.mark.parametrize(
    ("endpoint", "message"),
    [
        ("http://mcp.example.com/mcp", "must start with https://"),
        ("https://localhost/mcp", "public host name"),
        ("https://localhost:8080/mcp", "public host name"),
        ("https://127.0.0.1/mcp", "public host name"),
        ("https://[::1]/mcp", "public host name"),
        ("https://203.0.113.7/mcp", "public host name"),
        ("https://box.local/mcp", "public host name"),
        ("https://abc.ngrok-free.app/mcp", "is a tunnel, preview host or directory"),
        ("https://my-server.vercel.app/mcp", "is a tunnel, preview host or directory"),
        ("https://user:secret@mcp.example.com/mcp", "must not contain a user name or password"),
        ("https://mcp.example.com/mcp?key=1", "must have no query string"),
    ],
)
def test_endpoint_must_be_https_and_not_localhost(repo: Path, endpoint: str, message: str) -> None:
    write_entry(repo, "example", server(endpoint=endpoint))
    problems = validate(repo)
    assert len(problems) == 1 and message in problems[0]


@pytest.mark.parametrize(
    "endpoint",
    ["https://MCP.Example.com/mcp", "https://mcp.example.com/mcp/", "HTTPS://mcp.example.com/mcp"],
)
def test_duplicate_endpoint_after_normalization_fails(repo: Path, endpoint: str) -> None:
    write_entry(repo, "copy", server(name="Copy", endpoint=endpoint))
    problems = validate(repo, {"copy"})
    assert problems[-1] == (
        f"entries/copy.toml: https://mcp.example.com/mcp is already in {E}; edit that file instead"
    )
    write_entry(repo, "copy", server(name="Copy", endpoint="https://mcp.example.com/MCP"))
    assert validate(repo) == [], "paths are case-sensitive"


@pytest.mark.parametrize(
    ("blurb", "message"),
    [
        ("finds tasks.", "capital letter"),
        ("F" * 140 + ".", "141 characters; the limit is 140"),
        ("The leading task server.", "remove 'leading'"),
        ("Example: finds tasks.", "must not start with the name"),
    ],
)
def test_blurb_rules(repo: Path, blurb: str, message: str) -> None:
    write_entry(repo, "example", server(blurb=blurb))
    problems = validate(repo)
    assert len(problems) == 1 and message in problems[0]


def test_main(repo: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert main([E], repo) == 0 and main(["entries/nope.toml"], repo) == 1
    (repo / "entries" / "bad.toml").write_text("name = \n", encoding="utf-8")
    assert main(["entries/bad.toml"], repo) == 1
    assert "entries/bad.toml: not valid TOML" in capsys.readouterr().out
