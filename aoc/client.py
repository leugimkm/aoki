import os
import time
import urllib.error
import urllib.request
from collections import deque
from dataclasses import dataclass, field

from dotenv import find_dotenv, load_dotenv


@dataclass
class AocClient:
    url: str = "https://adventofcode.com/{}/day/{}"
    _limit: int = 3
    req_t: deque[float] = field(default_factory=deque, init=False)
    session_cookie: str = field(init=False)

    def __post_init__(self) -> None:
        load_dotenv(find_dotenv())
        self.session_cookie = os.getenv("AOC_COOKIE", "")

    def _limiter(self) -> None:
        self.req_t.append(time.time())
        while len(self.req_t) > self._limit:
            self.req_t.popleft()
        if (
            len(self.req_t) == self._limit
            and self.req_t[-1] - self.req_t[0] < self._limit
        ):
            time.sleep(self._limit - (self.req_t[-1] - self.req_t[0]))

    def _fetch(self, endpoint: str) -> str | None:
        self._limiter()
        req = urllib.request.Request(endpoint)
        req.add_header("Cookie", f"session={self.session_cookie}")
        req.add_header("User-Agent", "://github.com")
        try:
            with urllib.request.urlopen(req) as response:
                return response.read().decode()
        except urllib.error.HTTPError as e:
            print(f"HTTP error {e.code}: {e.reason}")
        except urllib.error.URLError as e:
            print(f"Network error: {e.reason}")
        except UnicodeDecodeError as e:
            print(f"Decode error: {e}")

    def get_input(self, year: int, day: int) -> str | None:
        return self._fetch(f"{self.url.format(year, day)}/input")

    def get_html(self, year: int, day: int) -> str | None:
        return self._fetch(self.url.format(year, day))
