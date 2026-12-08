import os
import time
import urllib.error
import urllib.request
from dataclasses import dataclass, field

from dotenv import load_dotenv

from .config import AocConfig


@dataclass
class AocClient:
    config: AocConfig
    req_t: float = field(default=0.0, init=False, repr=False)
    session_cookie: str = field(default="", init=False, repr=False)

    def __post_init__(self) -> None:
        load_dotenv(self.config.workspace / ".env", override=False)
        self.session_cookie = os.getenv("AOC_COOKIE", "")
        if not self.session_cookie:
            print("Warning: AOC_COOKIE is not set.")

    def _limiter(self) -> None:
        now = time.monotonic()
        if self.req_t > 0.0:
            remaining = self.config.rate_limit - (now - self.req_t)
            if remaining > 0:
                time.sleep(remaining)
                now = time.monotonic()
        self.req_t = now

    def _build_request(self, endpoint: str) -> urllib.request.Request:
        headers = {"User-Agent": self.config.user_agent}
        if self.session_cookie:
            headers["Cookie"] = f"session={self.session_cookie}"
        return urllib.request.Request(endpoint, headers=headers)

    @staticmethod
    def _should_retry_http(code: int) -> bool:
        return code == 429 or code >= 500

    def _fetch(self, endpoint: str) -> str | None:
        req = self._build_request(endpoint)
        max_attempts = max(1, self.config.retries)
        for attempt in range(1, max_attempts + 1):
            self._limiter()
            try:
                with urllib.request.urlopen(req, timeout=self.config.timeout) as res:
                    return res.read().decode("utf-8")
            except urllib.error.HTTPError as e:
                print(f"HTTP error {e.code}: {e.reason}")
                if not self._should_retry_http(e.code):
                    return None
            except urllib.error.URLError as e:
                print(f"Network error: {e.reason}")
            except UnicodeDecodeError as e:
                print(f"Decode error: {e}")
            if attempt < max_attempts:
                time.sleep(self.config.backoff * (attempt + 1))
        return None

    def get_input(self, year: int, day: int) -> str | None:
        return self._fetch(f"{self.config.get_url(year, day)}/input")

    def get_html(self, year: int, day: int) -> str | None:
        return self._fetch(self.config.get_url(year, day))
