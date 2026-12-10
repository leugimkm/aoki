import io
import sys
import unittest

import pytest

from aoki import test as test_mod
from aoki.config import AocConfig


def _setup_year_fixture(
    cfg: AocConfig, year: int, *, day1_code: str, day1_input: str, answers_text: str
) -> None:
    year_pkg_dir = cfg.solutions_dir / str(year)
    year_pkg_dir.mkdir(parents=True, exist_ok=True)
    (year_pkg_dir / "__init__.py").touch(exist_ok=True)
    (year_pkg_dir / "day_01.py").write_text(day1_code, encoding="utf-8")
    input_path = cfg.input_file(year, 1)
    input_path.parent.mkdir(parents=True, exist_ok=True)
    input_path.write_text(day1_input, encoding="utf-8")
    answers_path = cfg.expected_answers(year)
    answers_path.parent.mkdir(parents=True, exist_ok=True)
    answers_path.write_text(answers_text, encoding="utf-8")


def _clear_year_modules(year: int, max_day: int) -> None:
    sys.modules.pop(str(year), None)
    for day in range(1, max_day + 1):
        sys.modules.pop(f"{year}.day_{day:02}", None)


class _QuietRunner:
    def __init__(self, result: unittest.TestResult) -> None:
        self._result = result

    def run(self, suite: unittest.TestSuite) -> unittest.TestResult:
        suite.run(self._result)
        return self._result


def test_run_suite_succeeds_when_solutions_match_expected(
    aoc_config: AocConfig, monkeypatch: pytest.MonkeyPatch
) -> None:
    _setup_year_fixture(
        aoc_config,
        2026,
        day1_code=(
            "def part_one(data):\n    return sum(int(x) for x in data)\n\n"
            "def part_two(data):\n    return len(data) * 10\n"
        ),
        day1_input="3\n7\n",
        answers_text="10 | 20\n",
    )
    monkeypatch.setattr(sys, "path", list(sys.path))
    _clear_year_modules(2026, aoc_config.max_day_for(2026))
    monkeypatch.setattr(test_mod, "get_year", lambda: 2026)
    result = unittest.TestResult()
    monkeypatch.setattr(
        test_mod.unittest,
        "TextTestRunner",
        lambda verbosity=2, stream=None: _QuietRunner(result),
    )
    test_mod.run_suite(aoc_config)
    assert result.wasSuccessful()
    assert not result.failures
    assert not result.errors


def test_run_suite_exits_one_on_mismatch(
    aoc_config: AocConfig, monkeypatch: pytest.MonkeyPatch
) -> None:
    _setup_year_fixture(
        aoc_config,
        2026,
        day1_code=(
            "def part_one(data):\n    return 999\n\n"
            "def part_two(data):\n    return 20\n"
        ),
        day1_input="1\n",
        answers_text="10 | 20\n",
    )
    monkeypatch.setattr(sys, "path", list(sys.path))
    _clear_year_modules(2026, aoc_config.max_day_for(2026))
    monkeypatch.setattr(test_mod, "get_year", lambda: 2026)
    result = unittest.TestResult()
    monkeypatch.setattr(
        test_mod.unittest,
        "TextTestRunner",
        lambda verbosity=2, stream=None: _QuietRunner(result),
    )
    monkeypatch.setattr(sys, "stderr", io.StringIO())
    with pytest.raises(SystemExit) as exc_info:
        test_mod.run_suite(aoc_config)
    assert exc_info.value.code == 1
    assert len(result.failures) == 1


def test_solution_test_fails_when_part_function_is_missing(
    aoc_config: AocConfig, monkeypatch: pytest.MonkeyPatch
) -> None:
    _setup_year_fixture(
        aoc_config,
        2026,
        day1_code="def part_one(data):\n    return 5\n",
        day1_input="5\n",
        answers_text="5 | 10\n",
    )
    monkeypatch.setattr(sys, "path", list(sys.path))
    _clear_year_modules(2026, aoc_config.max_day_for(2026))
    monkeypatch.setattr(test_mod, "get_year", lambda: 2026)
    result = unittest.TestResult()
    monkeypatch.setattr(
        test_mod.unittest,
        "TextTestRunner",
        lambda verbosity=2, stream=None: _QuietRunner(result),
    )
    monkeypatch.setattr(sys, "stderr", io.StringIO())
    with pytest.raises(SystemExit) as exc_info:
        test_mod.run_suite(aoc_config)
    assert exc_info.value.code == 1
    assert any("Missing part_two" in msg for _, msg in result.failures)
