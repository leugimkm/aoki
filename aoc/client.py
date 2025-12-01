import os
import time
import urllib.request
from collections import deque
from dataclasses import dataclass, field
from typing import Deque, Optional

from dotenv import find_dotenv, load_dotenv


@dataclass
class AocClient:
    url: str = "https://adventofcode.com/{}/day/{}/input"
    _limit: int = 3
    req_t: Deque[float] = field(default_factory=lambda: deque(), init=False)
    session_cookie: str = field(init=False)

    def __post_init__(self):
        _ = load_dotenv(find_dotenv())
        cookie = os.getenv("AOC_COOKIE")
        self.session_cookie = cookie if cookie is not None else ""

    def _limiter(self) -> None:
        self.req_t.append(time.time())
        while len(self.req_t) > self._limit:
            self.req_t.popleft()
        if (
            len(self.req_t) == self._limit
            and self.req_t[-1] - self.req_t[0] < self._limit
        ):
            time.sleep(self._limit - (self.req_t[-1] - self.req_t[0]))

    def get(self, year: int, day: int) -> Optional[str]:
        self._limiter()
        req = urllib.request.Request(self.url.format(year, day))
        req.add_header("Cookie", f"session={self.session_cookie}")
        try:
            with urllib.request.urlopen(req) as response:
                data = response.read().decode()
            return data
        except Exception as e:
            print(f"An error occurred: {e}")
            return None
