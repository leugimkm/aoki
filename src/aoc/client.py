import os
import time
import urllib.error
import urllib.request
from collections import deque
from dataclasses import dataclass, field

from dotenv import find_dotenv, load_dotenv

from .config import (
    BACKOFF_FACTOR,
    MAX_RETRIES,
    RATE_LIMIT,
    REQUEST_TIMEOUT,
    USER_AGENT,
    puzzle_url,
)


@dataclass
class AocClient:
    limit: int = RATE_LIMIT
    retries: int = MAX_RETRIES
    backoff: float = BACKOFF_FACTOR
    timeout: float = REQUEST_TIMEOUT
    req_t: deque[float] = field(default_factory=deque, init=False)
    session_cookie: str = field(init=False)

    def __post_init__(self) -> None:
        load_dotenv(find_dotenv())
        self.session_cookie = os.getenv("AOC_COOKIE", "")
        if not self.session_cookie:
            print("Warning: AOC_COOKIE is not set.")

    def _limiter(self) -> None:
        now = time.monotonic()
        self.req_t.append(now)
        while len(self.req_t) > self.limit:
            self.req_t.popleft()
        if len(self.req_t) == self.limit and now - self.req_t[0] < self.limit:
            time.sleep(self.limit - (now - self.req_t[0]))

    def _build_request(self, endpoint: str) -> urllib.request.Request:
        req = urllib.request.Request(endpoint)
        if self.session_cookie:
            req.add_header("Cookie", f"session={self.session_cookie}")
        req.add_header("User-Agent", USER_AGENT)
        return req

    def _fetch(self, endpoint: str) -> str | None:
        attempts = max(1, self.retries)
        req = self._build_request(endpoint)
        for attempt in range(1, attempts + 1):
            self._limiter()
            try:
                with urllib.request.urlopen(req, timeout=self.timeout) as res:
                    return res.read().decode("utf-8")
            except urllib.error.HTTPError as e:
                print(f"HTTP error {e.code}: {e.reason}")
            except urllib.error.URLError as e:
                print(f"Network error: {e.reason}")
            except UnicodeDecodeError as e:
                print(f"Decode error: {e}")
            time.sleep(self.backoff * attempt)

    def get_input(self, year: int, day: int) -> str | None:
        return self._fetch(f"{puzzle_url(year, day)}/input")

    def get_html(self, year: int, day: int) -> str | None:
        return self._fetch(puzzle_url(year, day))
