import sys

import pytest

from aoc import base as base_mod
from aoc.base import parse_args


def _patch_date_and_constants(
    monkeypatch: pytest.MonkeyPatch,
    today: tuple[int, int] = (2025, 4),
    old_start: int = 2015,
    old_max: int = 25,
    start: int = 2025,
    max: int = 12,
) -> None:
    monkeypatch.setattr(base_mod, "get_date", lambda: today)
    monkeypatch.setattr(base_mod, "OLD_START_YEAR", old_start)
    monkeypatch.setattr(base_mod, "OLD_MAX_DAY", old_max)
    monkeypatch.setattr(base_mod, "START_YEAR", start)
    monkeypatch.setattr(base_mod, "MAX_DAY", max)


def test_parse_args_defaults_from_date(monkeypatch: pytest.MonkeyPatch) -> None:
    _patch_date_and_constants(monkeypatch, today=(2025, 4))
    monkeypatch.setattr(sys, "argv", ["aoc"])
    args = parse_args()
    assert args.year == 2025
    assert args.day == 4
    assert args.new is False
    assert args.run is False
    assert args.all is False
    assert args.test is False
    assert args.download is False
    assert args.update is False
    assert args.suite is False


def test_parse_args_clamps_default_day_to_modern_year_limit(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _patch_date_and_constants(
        monkeypatch, today=(2025, 20), start=2025, max=12
    )
    monkeypatch.setattr(sys, "argv", ["aoc"])
    args = parse_args()
    assert args.year == 2025
    assert args.day == 12


def test_parse_args_allows_day_25_for_classic_year(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _patch_date_and_constants(
        monkeypatch, today=(2025, 1), old_max=25, start=2025
    )
    monkeypatch.setattr(sys, "argv", ["aoc", "2024", "25", "--run"])
    args = parse_args()
    assert args.year == 2024
    assert args.day == 25
    assert args.run is True


def test_parse_args_rejects_day_above_modern_year_limit(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _patch_date_and_constants(
        monkeypatch, today=(2025, 1), start=2025, max=12
    )
    monkeypatch.setattr(sys, "argv", ["aoc", "2025", "13"])
    with pytest.raises(SystemExit) as exc_info:
        parse_args()
    assert exc_info.value.code == 2


@pytest.mark.parametrize(
    ("flag", "attr"),
    [
        ("-n", "new"),
        ("--new", "new"),
        ("-r", "run"),
        ("--run", "run"),
        ("-a", "all"),
        ("--all", "all"),
        ("-t", "test"),
        ("--test", "test"),
        ("-d", "download"),
        ("--download", "download"),
        ("-u", "update"),
        ("--update", "update"),
        ("-s", "suite"),
        ("--suite", "suite"),
    ],
)
def test_parse_args_action_flags(
    monkeypatch: pytest.MonkeyPatch, flag: str, attr: str
) -> None:
    _patch_date_and_constants(monkeypatch, today=(2025, 2))
    monkeypatch.setattr(sys, "argv", ["aoc", "2025", "2", flag])
    args = parse_args()
    assert getattr(args, attr) is True


def test_parse_args_mutually_exclusive_flags_fail(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _patch_date_and_constants(monkeypatch, today=(2025, 2))
    monkeypatch.setattr(sys, "argv", ["aoc", "--run", "--test"])
    with pytest.raises(SystemExit) as exc_info:
        parse_args()
    assert exc_info.value.code == 2
