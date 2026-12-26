from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest
from conftest import (
    DISCOVERED,
    INITIALIZED,
    LOGIN,
    META,
    METADATA,
    UNKNOWN_METHOD,
    FakeServer,
    rpc,
    server,
    write_entry,
)
from health import NO_ANSWER, NO_HOST, Probe, Reply, Send, main, rpc_message

NOW = ["--now", "2026-12-23"]


def run(fake: Send, **changes: object) -> dict[str, Any]:
    return Probe(server(**changes), fake).run()


def test_discover_result_marks_modern() -> None:
    fake = FakeServer(discover=DISCOVERED)
    assert run(fake) == {"era": "modern", "protocol": ["2026-07-28"], "state": "ok"}
    (method, url, headers, message), *rest = fake.calls
    assert (method, url, rest) == ("POST", "https://mcp.example.com/mcp", [])
    assert headers["MCP-Protocol-Version"] == "2026-07-28"
    assert headers["Mcp-Method"] == message["method"] == "server/discover"
    meta = message["params"]["_meta"]  # type: ignore[index]
    assert meta["io.modelcontextprotocol/protocolVersion"] == headers["MCP-Protocol-Version"]


@pytest.mark.parametrize("code", [-32020, -32021, -32022])
def test_modern_errors_mark_modern(code: int) -> None:
    error = {"code": code, "message": "x", "data": {"supported": ["2027-01-01"]}}
    result = run(FakeServer(discover=rpc(400, error=error)))
    assert result == {"era": "modern", "protocol": ["2027-01-01"], "state": "ok"}


@pytest.mark.parametrize(
    "first", [UNKNOWN_METHOD, Reply(404), Reply(400, {}, "bad"), rpc(result={})]
)
def test_initialize_fallback_marks_legacy(first: Reply) -> None:
    fake = FakeServer(discover=first, initialize=INITIALIZED)
    assert run(fake) == {"era": "legacy", "protocol": ["2025-11-25"], "state": "ok"}
    assert [call[3]["method"] for call in fake.calls] == ["server/discover", "initialize"]
    assert "Mcp-Method" not in fake.calls[1][2]


def test_event_stream_answers_are_read() -> None:
    stream = f": keep-alive\n\nevent: message\ndata: {DISCOVERED.body}\n\n"
    reply = Reply(200, {"content-type": "text/event-stream"}, stream)
    assert run(FakeServer(discover=reply))["era"] == "modern"
    assert rpc_message("event: ping\ndata: {}\n\n") is None


def test_oauth_login_with_metadata_is_auth_required() -> None:
    fake = FakeServer(discover=LOGIN)
    assert run(fake, auth="oauth") == {"state": "auth-required"} and len(fake.calls) == 1
    bare = FakeServer(discover=Reply(401, {"www-authenticate": "Bearer"}))
    bare.pages[f"{META}/mcp"] = METADATA
    assert run(bare, auth="oauth") == {"state": "auth-required"}


def test_oauth_metadata_at_the_root_counts_too() -> None:
    fake = FakeServer(discover=Reply(401))
    fake.pages[META] = METADATA
    assert run(fake, auth="oauth") == {"state": "auth-required"}
    assert [call[1] for call in fake.calls[1:]] == [f"{META}/mcp", META]


@pytest.mark.parametrize(
    "reply", [Reply(401), Reply(401, {"www-authenticate": "Bearer"}), DISCOVERED]
)
def test_oauth_entry_without_metadata_is_broken(reply: Reply) -> None:
    fake = FakeServer(discover=reply)
    result = run(fake, auth="oauth")
    assert result["state"] == "broken" and "RFC 9728" in result["note"]
    assert len(fake.calls) == 3, "never more than three requests"


@pytest.mark.parametrize("status", [NO_ANSWER, 302, 403, 429, 503])
def test_oauth_metadata_without_a_clear_answer_is_unknown(status: int) -> None:
    fake = FakeServer(discover=Reply(401))
    fake.pages[META] = Reply(status)
    assert run(fake, auth="oauth")["state"] == "unknown"


def test_oauth_legacy_server_leaves_no_request_for_the_root_document() -> None:
    fake = FakeServer(discover=UNKNOWN_METHOD, initialize=INITIALIZED)
    result = run(fake, auth="oauth")
    assert (result["state"], result["era"], len(fake.calls)) == ("unknown", "legacy", 3)
    fake.pages[f"{META}/mcp"] = METADATA
    assert run(fake, auth="oauth")["state"] == "ok"


def test_login_when_auth_is_none_is_broken_and_api_key_is_expected() -> None:
    assert "asks for a login" in run(FakeServer(discover=LOGIN))["note"]
    assert run(FakeServer(discover=Reply(401)), auth="api-key") == {"state": "auth-required"}


@pytest.mark.parametrize("status", [NO_ANSWER, 403, 429, 500, 503])
def test_timeout_is_unknown_not_broken(status: int) -> None:
    fake = FakeServer(discover=Reply(status), initialize=Reply(status))
    assert run(fake)["state"] == "unknown"


def test_definite_faults_are_broken() -> None:
    assert "does not resolve" in run(FakeServer(discover=Reply(NO_HOST)))["note"]
    moved = Reply(308, {"location": "https://mcp.example.com/v2"})
    assert run(FakeServer(discover=moved))["note"] == "redirects to https://mcp.example.com/v2"
    page = Reply(200, {"content-type": "text/html"}, "<html>Docs</html>")
    result = run(FakeServer(discover=page, initialize=page))
    assert result == {"state": "broken", "note": "not a valid MCP answer (HTTP 200)"}


def test_sse_transport_needs_an_endpoint_event() -> None:
    fake = FakeServer()
    url = "https://mcp.example.com/mcp"
    stream = {"content-type": "text/event-stream"}
    fake.pages[url] = Reply(200, stream, "event: endpoint\ndata: /messages?id=1\n\n")
    assert run(fake, transport="sse")["state"] == "ok"
    fake.pages[url] = Reply(200, stream, "event: hello\ndata: x\n\n")
    assert run(fake, transport="sse")["state"] == "broken"


def test_main_counts_bad_weeks_and_lists_removals(repo: Path) -> None:
    report = repo / "report.md"
    args = [*NOW, "--report", str(report)]
    assert main(args, repo, FakeServer()) == 1
    assert "Remove these entries" not in report.read_text()
    assert main(args, repo, FakeServer(discover=Reply(NO_ANSWER))) == 1
    assert main(args, repo, FakeServer()) == 1
    assert "- [ ] entries/example.toml (broken in 2 checks in a row)" in report.read_text()
    assert main(args, repo, FakeServer(discover=DISCOVERED)) == 0
    saved = json.loads((repo / "data" / "health.json").read_text())
    assert saved["entries"]["example"] == {
        "era": "modern",
        "protocol": ["2026-07-28"],
        "state": "ok",
    }


def test_one_file_mode_never_writes(repo: Path) -> None:
    write_entry(repo, "other", server(name="Other", endpoint="https://mcp.example.org/mcp"))
    fake = FakeServer(discover=Reply(503), initialize=Reply(503))
    assert main(["entries/other.toml"], repo, fake) == 0, "no verdict is not a failure"
    assert {call[1] for call in fake.calls} == {"https://mcp.example.org/mcp"}
    assert main(["entries/other.toml"], repo, FakeServer()) == 1
    assert not (repo / "data" / "health.json").exists()
