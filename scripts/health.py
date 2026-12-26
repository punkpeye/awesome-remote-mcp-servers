"""Probe every endpoint with at most three requests and write data/health.json.

Usage: python scripts/health.py [--no-write] [--report PATH] [--now YYYY-MM-DD]
       python scripts/health.py entries/a.toml     (only these files, never writes)
Exit codes: 0 nothing to report, 1 something to report.
No credentials are sent, and no tool is called.
"""

from __future__ import annotations

import http.client
import json
import re
import sys
import time
import urllib.error
import urllib.request
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, date, datetime
from pathlib import Path
from typing import NamedTuple
from urllib.parse import urlsplit

from common import ROOT, Json, load_entries, load_health

MODERN = "2026-07-28"
LEGACY = "2025-11-25"
MODERN_ERRORS = (-32020, -32021, -32022)
MAX_REQUESTS = 3
WORKERS = 24
TIMEOUT_SECONDS = 15
MAX_BYTES = 400_000
NO_ANSWER = 0
NO_HOST = -1
REMOVE_AFTER = 2
CLEAR_ANSWERS = (200, 400, 401, 404, 405, 410)
CLIENT = {"name": "awesome-list-endpoint-check", "version": "0.1.0"}
RESOURCE_METADATA = re.compile(r"resource_metadata\s*=", re.IGNORECASE)


class Reply(NamedTuple):
    status: int
    headers: dict[str, str] = {}
    body: str = ""


Send = Callable[[str, str, dict[str, str], str], Reply]


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args: object, **kwargs: object) -> None:
        return None


def _read(response: http.client.HTTPResponse, streaming: bool) -> str:
    """The body; for an event stream, only up to the first complete event with data."""
    if not streaming:
        return response.read(MAX_BYTES).decode("utf-8", errors="replace")
    lines: list[str] = []
    deadline = time.monotonic() + TIMEOUT_SECONDS
    while time.monotonic() < deadline and sum(map(len, lines)) < MAX_BYTES:
        line = response.readline(MAX_BYTES).decode("utf-8", errors="replace")
        if not line:
            break
        lines.append(line)
        done = "".join(lines)
        if not line.strip() and ("event: endpoint" in done or rpc_message(done) is not None):
            break
    return "".join(lines)


def http_send(method: str, url: str, headers: dict[str, str], body: str) -> Reply:
    """One request without redirects. NO_HOST or NO_ANSWER instead of raising."""
    request = urllib.request.Request(
        url,
        data=body.encode() if body else None,
        headers={"User-Agent": "awesome-list-endpoint-check/0.1", **headers},
        method=method,
    )
    opener = urllib.request.build_opener(_NoRedirect)
    try:
        with opener.open(request, timeout=TIMEOUT_SECONDS) as response:
            names = {key.lower(): value for key, value in response.headers.items()}
            streaming = names.get("content-type", "").startswith("text/event-stream")
            return Reply(response.status, names, _read(response, streaming))
    except urllib.error.HTTPError as exc:
        names = {key.lower(): value for key, value in exc.headers.items()}
        try:
            text = exc.read(MAX_BYTES).decode("utf-8", errors="replace")
        except OSError:
            text = ""
        return Reply(exc.code, names, text)
    except urllib.error.URLError as exc:
        return Reply(NO_HOST if "not known" in str(exc.reason) else NO_ANSWER)
    except (OSError, http.client.HTTPException, ValueError):
        return Reply(NO_ANSWER)


def rpc_message(body: str) -> Json | None:
    """The JSON-RPC answer in a JSON body or an event stream; None when there is none."""
    texts = [body]
    if re.search(r"^data:", body, re.MULTILINE):
        events = re.split(r"\r?\n\r?\n", body)
        texts = [
            "\n".join(re.findall(r"^data: ?(.*?)\r?$", event, re.MULTILINE)) for event in events
        ]
    for text in texts:
        try:
            data = json.loads(text)
        except json.JSONDecodeError:
            continue
        if isinstance(data, dict) and ("result" in data or "error" in data):
            return data
    return None


class Probe:
    """Sends at most MAX_REQUESTS requests for one entry."""

    def __init__(self, entry: Json, send: Send) -> None:
        self.endpoint: str = entry["endpoint"]
        self.auth: str = entry["auth"]
        self.transport: str = entry["transport"]
        self._send = send
        self.left = MAX_REQUESTS

    def _call(self, method: str, url: str, headers: dict[str, str], body: str = "") -> Reply:
        self.left -= 1
        return self._send(method, url, headers, body)

    def _post(self, rpc_method: str, version: str, params: Json) -> Reply:
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "MCP-Protocol-Version": version,
        }
        if version == MODERN:
            headers["Mcp-Method"] = rpc_method
        request = {"jsonrpc": "2.0", "id": 1, "method": rpc_method, "params": params}
        return self._call("POST", self.endpoint, headers, json.dumps(request))

    def _discover(self) -> Reply:
        meta = {
            "io.modelcontextprotocol/protocolVersion": MODERN,
            "io.modelcontextprotocol/clientInfo": CLIENT,
            "io.modelcontextprotocol/clientCapabilities": {},
        }
        return self._post("server/discover", MODERN, {"_meta": meta})

    def _initialize(self) -> Reply:
        params = {"protocolVersion": LEGACY, "capabilities": {}, "clientInfo": CLIENT}
        return self._post("initialize", LEGACY, params)

    def run(self) -> Json:
        if self.transport == "sse":
            return self._sse()
        reply = self._discover()
        era, versions = _modern(reply)
        if not era and not _is_final(reply):
            reply = self._initialize()
            era, versions = _legacy(reply)
        if era:
            facts: Json = {"era": era, "protocol": versions, "state": "ok"}
            return {**facts, **self._metadata_fault()} if self.auth == "oauth" else facts
        return self._without_answer(reply)

    def _sse(self) -> Json:
        reply = self._call("GET", self.endpoint, {"Accept": "text/event-stream"})
        streaming = reply.headers.get("content-type", "").startswith("text/event-stream")
        if reply.status == 200 and streaming and re.search(r"^event: ?endpoint", reply.body, re.M):
            return {"era": "legacy", "protocol": ["2024-11-05"], "state": "ok"}
        return self._without_answer(reply)

    def _metadata_fault(self) -> Json:
        """Empty when RFC 9728 metadata exists at the path-specific address or at the root."""
        parts = urlsplit(self.endpoint)
        base = f"{parts.scheme}://{parts.netloc}/.well-known/oauth-protected-resource"
        clear = True
        for url in dict.fromkeys((base + parts.path.rstrip("/"), base)):
            if self.left <= 0:
                clear = False
                break
            reply = self._call("GET", url, {"Accept": "application/json"})
            try:
                document = json.loads(reply.body) if reply.status == 200 else {}
            except json.JSONDecodeError:
                document = {}
            if isinstance(document, dict) and document.get("authorization_servers"):
                return {}
            clear = clear and reply.status in CLEAR_ANSWERS
        if clear:
            note = "auth is oauth, but there is no protected resource metadata (RFC 9728)"
            return {"state": "broken", "note": note}
        return {"state": "unknown", "note": "protected resource metadata was not fully checked"}

    def _without_answer(self, reply: Reply) -> Json:
        """The verdict for a server that did not answer as an MCP server."""
        challenge = reply.headers.get("www-authenticate", "")
        if reply.status == 401 or (reply.status == 403 and challenge):
            if self.auth == "none":
                return {"state": "broken", "note": "auth is none, but the server asks for a login"}
            found: Json = {"state": "auth-required"}
            if self.auth == "oauth" and not RESOURCE_METADATA.search(challenge):
                found |= self._metadata_fault()
            return found
        if reply.status == NO_HOST:
            return {"state": "broken", "note": "the host name does not resolve"}
        if 300 <= reply.status < 400:
            return {"state": "broken", "note": f"redirects to {reply.headers.get('location')}"}
        if reply.status in (NO_ANSWER, 403, 429) or reply.status >= 500:
            return {"state": "unknown", "note": f"no verdict (HTTP {reply.status or 'timeout'})"}
        return {"state": "broken", "note": f"not a valid MCP answer (HTTP {reply.status})"}


def _modern(reply: Reply) -> tuple[str, list[str]]:
    """("modern", versions) for a discover result or an error only modern servers send."""
    message = rpc_message(reply.body) or {}
    result, error = message.get("result"), message.get("error")
    if isinstance(result, dict) and isinstance(result.get("supportedVersions"), list):
        return "modern", [str(version) for version in result["supportedVersions"]]
    if isinstance(error, dict) and error.get("code") in MODERN_ERRORS:
        data = error.get("data")
        supported = data.get("supported") if isinstance(data, dict) else None
        return "modern", [str(v) for v in supported] if isinstance(supported, list) else []
    return "", []


def _legacy(reply: Reply) -> tuple[str, list[str]]:
    result = (rpc_message(reply.body) or {}).get("result")
    if isinstance(result, dict) and result.get("protocolVersion"):
        return "legacy", [str(result["protocolVersion"])]
    return "", []


def _is_final(reply: Reply) -> bool:
    """A login wall, a dead host or a timeout: a second method would not change the answer."""
    return reply.status in (401, NO_HOST, NO_ANSWER, 429) or 300 <= reply.status < 400


def with_history(result: Json, previous: Json) -> Json:
    """Count broken weeks in a row; a week without a verdict keeps the count."""
    runs = int(previous.get("bad_runs", 0))
    if result["state"] == "broken":
        return {**result, "bad_runs": runs + 1}
    return {**result, "bad_runs": runs} if result["state"] == "unknown" and runs else result


def check_all(entries: list[Json], send: Send, today: date, old: Json) -> Json:
    with ThreadPoolExecutor(WORKERS) as pool:
        results = list(pool.map(lambda e: Probe(e, send).run(), entries))
    named = {
        entry["slug"]: with_history(result, old["entries"].get(entry["slug"], {}))
        for entry, result in zip(entries, results, strict=True)
    }
    return {"checked": today.isoformat(), "entries": dict(sorted(named.items()))}


def report(health: Json) -> str:
    lines, remove = [], []
    for slug, info in health["entries"].items():
        name = f"entries/{slug}.toml"
        if info["state"] in ("broken", "unknown"):
            lines.append(f"- {info['state']}: {name} ({info['note']})")
        if info.get("bad_runs", 0) >= REMOVE_AFTER:
            remove.append(f"- [ ] {name} (broken in {info['bad_runs']} checks in a row)")
    if not lines:
        return f"All endpoints are healthy (checked {health['checked']}).\n"
    if remove:
        lines += ["", "Remove these entries:", "", *remove]
    return "\n".join([f"Endpoint health, {health['checked']}:", "", *lines]) + "\n"


def main(argv: list[str], root: Path = ROOT, send: Send = http_send) -> int:
    def option(name: str) -> str | None:
        return argv[argv.index(name) + 1] if name in argv else None

    now = option("--now")
    today = date.fromisoformat(now) if now else datetime.now(UTC).date()
    only = {Path(arg).stem for arg in argv if arg.endswith(".toml")}
    entries = [e for e in load_entries(root) if not only or e["slug"] in only]
    health = check_all(entries, send, today, load_health(root))
    if "--no-write" not in argv and not only:
        path = root / "data" / "health.json"
        path.write_text(json.dumps(health, indent=2) + "\n", encoding="utf-8")
    text = report(health)
    print(text, end="")
    target = option("--report")
    if target:
        Path(target).write_text(text, encoding="utf-8")
    states = {info["state"] for info in health["entries"].values()}
    if only:
        return 1 if "broken" in states else 0
    return 0 if states <= {"ok", "auth-required"} else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
