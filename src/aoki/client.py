import os
import time
import urllib.error
import urllib.request
from dataclasses import dataclass, field

from dotenv import load_dotenv

from .config import AocConfig


@dataclass
class AocClient:
    """HTTP client for interacting with the Advent of Code website.

    Handles HTTP requests to Advent of Code, including session
    authentication, request rate limiting, and retries for network
    and server errors.

    Attributes:
        config (AocConfig): Client configuration containing URLs,
            timeouts, retry settings, and request rate limits.
        req_t (float): Timestamp of the last request, used to enforce
            the minimum interval between requests.
        session_cookie (str): Session cookie used to authenticate
            requests to Advent of Code.
    """

    config: AocConfig
    req_t: float = field(default=0.0, init=False, repr=False)
    session_cookie: str = field(default="", init=False, repr=False)

    def __post_init__(self) -> None:
        """Initialize the client session.

        Loads environment variables from the ``.env`` file located
        in the configured workspace directory and retrieves the
        ``AOC_COOKIE`` environment variable.

        Displays a warning if the session cookie is not configured.
        """
        load_dotenv(self.config.workspace / ".env", override=False)
        self.session_cookie = os.getenv("AOC_COOKIE", "")
        if not self.session_cookie:
            print("Warning: AOC_COOKIE is not set.")

    def _limiter(self) -> None:
        """Enforce the configured request rate limit.

        Calculates the elapsed time since the previous request and
        waits if necessary to respect the minimum interval specified
        in the client configuration.

        Uses ``time.monotonic()`` to avoid issues caused by system
        clock adjustments.
        """
        now = time.monotonic()
        if self.req_t > 0.0:
            remaining = self.config.rate_limit - (now - self.req_t)
            if remaining > 0:
                time.sleep(remaining)
                now = time.monotonic()
        self.req_t = now

    def _build_request(self, endpoint: str) -> urllib.request.Request:
        """Build an HTTP request for the specified endpoint.

        Configures the ``User-Agent`` header and, if a session cookie
        is available, adds the ``Cookie`` header for authentication.

        Args:
            endpoint (str): URL of the endpoint to request.

        Returns:
            urllib.request.Request: Configured HTTP request containing
            the appropriate headers.
        """
        headers = {"User-Agent": self.config.user_agent}
        if self.session_cookie:
            headers["Cookie"] = f"session={self.session_cookie}"
        return urllib.request.Request(endpoint, headers=headers)

    @staticmethod
    def _should_retry_http(code: int) -> bool:
        """Determine whether an HTTP status code warrants a retry.

        HTTP 429 (Too Many Requests) and server errors (5xx) are
        considered recoverable and therefore eligible for retries.

        Args:
            code (int): HTTP status code returned by the server.

        Returns:
            bool: ``True`` if the request should be retried,
            ``False`` otherwise.
        """
        return code == 429 or code >= 500

    def _fetch(self, endpoint: str) -> str | None:
        """Fetch a resource from the specified endpoint.

        Performs an HTTP GET request while respecting the configured
        rate limit. If a recoverable error occurs, retries the request
        using an incremental backoff strategy.

        HTTP errors, network errors, and UTF-8 decoding errors are
        reported through standard output.

        Args:
            endpoint (str): URL of the resource to retrieve.

        Returns:
            str | None: UTF-8 decoded response content if the request
            succeeds, or ``None`` if all attempts fail or a
            non-recoverable HTTP error occurs.
        """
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
        """Retrieve the puzzle input for a specific Advent of Code day.

        Constructs the input URL for the specified year and day,
        appending the ``/input`` suffix, and sends an HTTP request
        to retrieve the puzzle input.

        Args:
            year (int): Advent of Code event year.
            day (int): Puzzle day, ranging from 1 to 25.

        Returns:
            str | None: Puzzle input as a UTF-8 decoded string,
            or ``None`` if the resource could not be retrieved.
        """
        return self._fetch(f"{self.config.get_url(year, day)}/input")

    def get_html(self, year: int, day: int) -> str | None:
        """Retrieve the HTML document for a specific Advent of Code day.

        Constructs the puzzle URL for the specified year and day
        and sends an HTTP request to retrieve its HTML content.

        Args:
            year (int): Advent of Code event year.
            day (int): Puzzle day, ranging from 1 to 25.

        Returns:
            str | None: HTML document content if the request succeeds,
            or ``None`` if the resource could not be retrieved.
        """
        return self._fetch(self.config.get_url(year, day))
