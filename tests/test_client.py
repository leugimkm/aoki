import io
import urllib.error
import urllib.request
from collections.abc import Callable
from email.message import Message
from typing import Self, cast

import pytest

from aoki import client as client_mod
from aoki.client import AocClient
from aoki.config import AocConfig


class DummyResponse:
    def __init__(self, payload: bytes) -> None:
        self._payload = payload

    def read(self) -> bytes:
        return self._payload

    def __enter__(self) -> Self:
        return self

    def __exit__(self, exc_type: object, exc: object, tb: object) -> None:
        return None


def test_post_init_loads_cookie_from_dotenv_and_warns_when_missing(
    aoc_config: AocConfig,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    monkeypatch.delenv("AOC_COOKIE", raising=False)
    client_without_cookie = AocClient(aoc_config)
    assert client_without_cookie.session_cookie == ""
    assert "Warning: AOC_COOKIE is not set." in capsys.readouterr().out
    (aoc_config.workspace / ".env").write_text(
        "AOC_COOKIE=dotenv_token\n", encoding="utf-8"
    )
    client_with_cookie = AocClient(aoc_config)
    assert client_with_cookie.session_cookie == "dotenv_token"


def test_build_request_includes_cookie_and_user_agent(
    make_config: Callable[..., AocConfig], monkeypatch: pytest.MonkeyPatch
) -> None:
    cfg = make_config(user_agent="custom-agent/2.0")
    monkeypatch.setenv("AOC_COOKIE", "secret_token")
    client = AocClient(cfg)
    req = client._build_request("https://adventofcode.com/2025/day/1/input")
    assert req.full_url == "https://adventofcode.com/2025/day/1/input"
    assert req.get_header("Cookie") == "session=secret_token"
    assert req.get_header("User-agent") == "custom-agent/2.0"


def test_build_request_without_cookie(
    make_config: Callable[..., AocConfig], monkeypatch: pytest.MonkeyPatch
) -> None:
    cfg = make_config(user_agent="aoc-cli/1.0")
    monkeypatch.delenv("AOC_COOKIE", raising=False)
    client = AocClient(cfg)
    req = client._build_request("https://adventofcode.com/2025/day/1")
    assert req.get_header("Cookie") is None
    assert req.get_header("User-agent") == "aoc-cli/1.0"


def test_limiter_sleeps_when_interval_not_elapsed(
    make_config: Callable[..., AocConfig], monkeypatch: pytest.MonkeyPatch
) -> None:
    cfg = make_config(rate_limit=2.0)
    monkeypatch.setenv("AOC_COOKIE", "token")
    times = iter([100.0, 101.25, 102.0])
    slept: list[float] = []
    monkeypatch.setattr(client_mod.time, "monotonic", lambda: next(times))
    monkeypatch.setattr(client_mod.time, "sleep", slept.append)
    client = AocClient(cfg)
    client._limiter()
    client._limiter()
    assert slept == pytest.approx([0.75])
    assert client.req_t == pytest.approx(102.0)


def test_get_input_and_get_html_success(
    make_config: Callable[..., AocConfig], monkeypatch: pytest.MonkeyPatch
) -> None:
    cfg = make_config(retries=2, backoff=0.5, timeout=5.0)
    monkeypatch.setenv("AOC_COOKIE", "token")
    monkeypatch.setattr(client_mod.time, "sleep", lambda _: None)
    urls_called: list[str] = []

    def fake_urlopen(
        req: urllib.request.Request | str, timeout: float = 0.0
    ) -> DummyResponse:
        request = cast(urllib.request.Request, req)
        urls_called.append(request.full_url)
        assert timeout == 5.0
        return DummyResponse(b"puzzle data\n")

    monkeypatch.setattr(client_mod.urllib.request, "urlopen", fake_urlopen)
    client = AocClient(cfg)
    assert client.get_input(2025, 3) == "puzzle data\n"
    assert client.get_html(2025, 3) == "puzzle data\n"
    assert urls_called == [
        "https://adventofcode.com/2025/day/3/input",
        "https://adventofcode.com/2025/day/3",
    ]


def test_fetch_retries_on_http_and_network_errors_then_succeeds(
    make_config: Callable[..., AocConfig],
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    cfg = make_config(rate_limit=0.0, retries=3, backoff=1.5)
    monkeypatch.delenv("AOC_COOKIE", raising=False)
    sleeps: list[float] = []
    monkeypatch.setattr(client_mod.time, "sleep", sleeps.append)
    calls = 0

    def fake_urlopen(
        req: urllib.request.Request | str, timeout: float = 0.0
    ) -> DummyResponse:
        nonlocal calls
        calls += 1
        request = cast(urllib.request.Request, req)
        if calls == 1:
            raise urllib.error.HTTPError(
                url=request.full_url,
                code=503,
                msg="Service Unavailable",
                hdrs=Message(),
                fp=io.BytesIO(b""),
            )
        if calls == 2:
            raise urllib.error.URLError("temporary dns failure")
        return DummyResponse(b"ok")

    monkeypatch.setattr(client_mod.urllib.request, "urlopen", fake_urlopen)
    client = AocClient(cfg)
    result = client._fetch("https://adventofcode.com/2025/day/1/input")
    out = capsys.readouterr().out
    assert result == "ok"
    assert calls == 3
    assert sleeps == pytest.approx([3.0, 4.5])
    assert "HTTP error 503: Service Unavailable" in out
    assert "Network error: temporary dns failure" in out


def test_fetch_does_not_retry_non_retryable_http_error(
    make_config: Callable[..., AocConfig],
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    cfg = make_config(retries=3, backoff=1.0)
    monkeypatch.setenv("AOC_COOKIE", "token")
    sleeps: list[float] = []
    monkeypatch.setattr(client_mod.time, "sleep", sleeps.append)
    calls = 0

    def failing_urlopen(
        req: urllib.request.Request | str, timeout: float = 0.0
    ) -> DummyResponse:
        nonlocal calls
        calls += 1
        request = cast(urllib.request.Request, req)
        raise urllib.error.HTTPError(
            url=request.full_url,
            code=404,
            msg="Not Found",
            hdrs=Message(),
            fp=io.BytesIO(b""),
        )

    monkeypatch.setattr(client_mod.urllib.request, "urlopen", failing_urlopen)
    client = AocClient(cfg)
    assert client._fetch("https://adventofcode.com/2025/day/1/input") is None
    assert calls == 1
    assert sleeps == []
    assert "HTTP error 404: Not Found" in capsys.readouterr().out


def test_fetch_returns_none_after_exhausting_retries(
    make_config: Callable[..., AocConfig], monkeypatch: pytest.MonkeyPatch
) -> None:
    cfg = make_config(retries=2, backoff=0.1)
    monkeypatch.delenv("AOC_COOKIE", raising=False)
    monkeypatch.setattr(client_mod.time, "sleep", lambda _: None)

    def failing_urlopen(req: object, timeout: float = 0.0) -> DummyResponse:
        raise urllib.error.URLError("connection refused")

    monkeypatch.setattr(client_mod.urllib.request, "urlopen", failing_urlopen)
    client = AocClient(cfg)
    assert client._fetch("https://adventofcode.com/2025/day/1/input") is None


def test_fetch_handles_unicode_decode_error(
    make_config: Callable[..., AocConfig],
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    cfg = make_config(retries=1, backoff=0.1)
    monkeypatch.delenv("AOC_COOKIE", raising=False)
    monkeypatch.setattr(client_mod.time, "sleep", lambda _: None)
    monkeypatch.setattr(
        client_mod.urllib.request,
        "urlopen",
        lambda req, timeout=0.0: DummyResponse(b"\xff\xfe"),
    )
    client = AocClient(cfg)
    result = client._fetch("https://adventofcode.com/2025/day/1/input")
    assert result is None
    assert "Decode error:" in capsys.readouterr().out
