import io
import urllib.error
from collections import deque
from email.message import Message
from typing import Self

import pytest

from aoc import client as client_mod
from aoc.client import AocClient


class DummyResponse:
    def __init__(self, payload: bytes) -> None:
        self._payload = payload

    def read(self) -> bytes:
        return self._payload

    def __enter__(self) -> Self:
        return self

    def __exit__(self, exc_type, exc, tb) -> None:
        return None


def test_post_init_loads_cookie_and_warns_when_missing(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    monkeypatch.setattr(client_mod, "find_dotenv", lambda: "/tmp/.env")
    monkeypatch.setattr(client_mod, "load_dotenv", lambda path: None)
    monkeypatch.delenv("AOC_COOKIE", raising=False)
    c = AocClient()
    captured = capsys.readouterr()
    assert c.session_cookie == ""
    assert "Warning: AOC_COOKIE is not set." in captured.out


def test_build_request_includes_cookie_and_user_agent(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(client_mod, "load_dotenv", lambda path=None: None)
    monkeypatch.setenv("AOC_COOKIE", "secret_token")
    c = AocClient()
    req = c._build_request("https://adventofcode.com/2025/day/1/input")
    assert req.full_url == "https://adventofcode.com/2025/day/1/input"
    assert req.get_header("Cookie") == "session=secret_token"
    assert req.get_header("User-agent") == client_mod.USER_AGENT


def test_build_request_without_cookie(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(client_mod, "load_dotenv", lambda path=None: None)
    monkeypatch.delenv("AOC_COOKIE", raising=False)
    c = AocClient()
    req = c._build_request("https://adventofcode.com/2025/day/1")
    assert req.get_header("Cookie") is None
    assert req.get_header("User-agent") == client_mod.USER_AGENT


def test_limiter_sleeps_when_window_is_full(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(client_mod, "load_dotenv", lambda path=None: None)
    monkeypatch.delenv("AOC_COOKIE", raising=False)
    times = iter([101.0, 102.0])
    slept: list[float] = []
    monkeypatch.setattr(client_mod.time, "monotonic", lambda: next(times))
    monkeypatch.setattr(client_mod.time, "sleep", lambda s: slept.append(s))
    c = AocClient(limit=3)
    c.req_t = deque([99.5, 100.5])
    c._limiter()
    assert list(c.req_t) == [99.5, 100.5, 101.0]
    assert slept == pytest.approx([1.5])


def test_get_input_and_get_html_success(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(client_mod, "load_dotenv", lambda path=None: None)
    monkeypatch.setenv("AOC_COOKIE", "token")
    monkeypatch.setattr(client_mod.time, "sleep", lambda s: None)
    urls_called: list[str] = []

    def fake_urlopen(req, timeout=None):
        urls_called.append(req.full_url)
        return DummyResponse(b"puzzle data\n")

    monkeypatch.setattr(client_mod.urllib.request, "urlopen", fake_urlopen)
    c = AocClient(limit=10, retries=2, backoff=0.5, timeout=5.0)
    assert c.get_input(2025, 3) == "puzzle data\n"
    assert c.get_html(2025, 3) == "puzzle data\n"
    assert urls_called == [
        "https://adventofcode.com/2025/day/3/input",
        "https://adventofcode.com/2025/day/3",
    ]


def test_fetch_retries_on_http_and_network_errors_then_succeeds(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    monkeypatch.setattr(client_mod, "load_dotenv", lambda path=None: None)
    monkeypatch.delenv("AOC_COOKIE", raising=False)
    sleeps: list[float] = []
    monkeypatch.setattr(client_mod.time, "sleep", lambda s: sleeps.append(s))
    calls = 0

    def fake_urlopen(req, timeout=None):
        nonlocal calls
        calls += 1
        if calls == 1:
            raise urllib.error.HTTPError(
                req.full_url,
                503,
                "Service Unavailable",
                hdrs=Message(),
                fp=io.BytesIO(b""),
            )
        if calls == 2:
            raise urllib.error.URLError("temporary dns failure")
        return DummyResponse(b"ok")

    monkeypatch.setattr(client_mod.urllib.request, "urlopen", fake_urlopen)
    c = AocClient(limit=100, retries=3, backoff=1.5)
    result = c._fetch("https://adventofcode.com/2025/day/1/input")
    out = capsys.readouterr().out
    assert result == "ok"
    assert calls == 3
    assert sleeps == pytest.approx([1.5, 3.0])
    assert "HTTP error 503: Service Unavailable" in out
    assert "Network error: temporary dns failure" in out


def test_fetch_returns_none_after_exhausting_retries(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(client_mod, "load_dotenv", lambda path=None: None)
    monkeypatch.delenv("AOC_COOKIE", raising=False)
    monkeypatch.setattr(client_mod.time, "sleep", lambda s: None)

    def failing_urlopen(req, timeout=None):
        raise urllib.error.URLError("connection refused")

    monkeypatch.setattr(client_mod.urllib.request, "urlopen", failing_urlopen)
    c = AocClient(limit=100, retries=2, backoff=0.1)
    assert c._fetch("https://adventofcode.com/2025/day/1/input") is None


def test_fetch_handles_unicode_decode_error(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    monkeypatch.setattr(client_mod, "load_dotenv", lambda path=None: None)
    monkeypatch.delenv("AOC_COOKIE", raising=False)
    monkeypatch.setattr(client_mod.time, "sleep", lambda s: None)
    monkeypatch.setattr(
        client_mod.urllib.request,
        "urlopen",
        lambda req, timeout=None: DummyResponse(b"\xff\xfe"),
    )
    c = AocClient(limit=100, retries=1, backoff=0.1)
    result = c._fetch("https://adventofcode.com/2025/day/1/input")
    assert result is None
    assert "Decode error:" in capsys.readouterr().out
