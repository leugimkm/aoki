import os
import time
import urllib.request
from collections import deque
from dataclasses import dataclass, field

from dotenv import load_dotenv, find_dotenv


@dataclass
class AocClient:
    url: str = "https://adventofcode.com/{}/day/{}/input"
    _limit: int = 3
    req_t: float = field(default_factory=deque, init=False)
    session_cookie: str = field(init=False)

    def __post_init__(self):
        _ = load_dotenv(find_dotenv())
        self.session_cookie = os.getenv("AOC_COOKIE")

    def _limiter(self) -> None:
        self.req_t.append(time.time())
        while len(self.req_t) > self._limit:
            self.req_t.popleft()
        if (
            len(self.req_t) == self._limit and
            self.req_t[-1] - self.req_t[0] < self._limit
        ):
            time.sleep(self._limit - (self.req_t[-1] - self.req_t[0]))

    def get(self, year: int, day: int) -> str:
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
