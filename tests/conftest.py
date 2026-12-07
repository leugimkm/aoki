# tests/conftest.py
from collections.abc import Callable
from pathlib import Path

import pytest

from aoc.config import AocConfig


@pytest.fixture
def make_config(tmp_path: Path) -> Callable[..., AocConfig]:
    def _build(
        workspace: Path | None = None,
        *,
        rate_limit: float = 1.0,
        retries: int = 3,
        timeout: float = 15.0,
        backoff: float = 1.0,
        user_agent: str = "test-agent/1.0",
        start_year: int = 2025,
        max_day: int = 12,
    ) -> AocConfig:
        ws = workspace or tmp_path
        return AocConfig(
            workspace=ws,
            puzzles_dir=ws / "puzzles",
            data_dir=ws / "data",
            inputs_dir=Path("inputs"),
            readmes_dir=Path("readmes"),
            tests_dir=Path("tests"),
            test_file=Path("test.cover"),
            readme_file=Path("README.md"),
            old_start_year=2015,
            old_max_day=25,
            start_year=start_year,
            max_day=max_day,
            user_agent=user_agent,
            rate_limit=rate_limit,
            retries=retries,
            timeout=timeout,
            backoff=backoff,
        )

    return _build


@pytest.fixture
def aoc_config(make_config: Callable[..., AocConfig]) -> AocConfig:
    return make_config()
