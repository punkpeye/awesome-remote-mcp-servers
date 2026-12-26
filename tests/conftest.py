from __future__ import annotations

import json
import shutil
from pathlib import Path

import pytest
from health import Reply

ROOT = Path(__file__).resolve().parent.parent
SERVER: dict[str, object] = {
    "name": "Example",
    "vendor": "Example Inc.",
    "endpoint": "https://mcp.example.com/mcp",
    "transport": "streamable-http",
    "auth": "none",
    "docs_url": "https://example.com/docs/mcp",
    "category": "projects",
    "blurb": "Finds and updates tasks in one place.",
    "official": True,
}
META = "https://mcp.example.com/.well-known/oauth-protected-resource"
JSON = {"content-type": "application/json"}


def server(**overrides: object) -> dict[str, object]:
    return {**SERVER, **overrides}


def write_entry(repo: Path, slug: str, data: dict[str, object]) -> Path:
    path = repo / "entries" / f"{slug}.toml"
    path.write_text("".join(f"{k} = {json.dumps(v)}\n" for k, v in data.items()), encoding="utf-8")
    return path


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    shutil.copytree(ROOT / "data", tmp_path / "data", ignore=shutil.ignore_patterns("health.json"))
    (tmp_path / "entries").mkdir()
    write_entry(tmp_path, "example", SERVER)
    return tmp_path


def rpc(status: int = 200, **message: object) -> Reply:
    return Reply(status, JSON, json.dumps({"jsonrpc": "2.0", "id": 1, **message}))


DISCOVERED = rpc(result={"supportedVersions": ["2026-07-28"], "capabilities": {"tools": {}}})
INITIALIZED = rpc(result={"protocolVersion": "2025-11-25", "capabilities": {}, "serverInfo": {}})
UNKNOWN_METHOD = rpc(400, error={"code": -32601, "message": "Method not found"})
LOGIN = Reply(401, {"www-authenticate": f'Bearer resource_metadata="{META}/mcp"'})
METADATA = Reply(200, JSON, json.dumps({"authorization_servers": ["https://login.example.com"]}))


class FakeServer:
    """Answers by JSON-RPC method, or by URL for GET requests, and records every request."""

    def __init__(self, **replies: Reply) -> None:
        self.replies = replies
        self.pages: dict[str, Reply] = {}
        self.calls: list[tuple[str, str, dict[str, str], dict[str, object]]] = []

    def __call__(self, method: str, url: str, headers: dict[str, str], body: str) -> Reply:
        message = json.loads(body) if body else {}
        self.calls.append((method, url, headers, message))
        if method == "GET":
            return self.pages.get(url, Reply(404))
        name = str(message["method"]).split("/")[-1]
        return self.replies.get(name, Reply(404))
