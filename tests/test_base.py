import sys
from collections.abc import Callable

import pytest

from aoki import base as base_mod
from aoki.base import build_help, parse_args, parse_init
from aoki.config import AocConfig


def _set_argv(monkeypatch: pytest.MonkeyPatch, *args: str) -> None:
    monkeypatch.setattr(sys, "argv", ["aoc", *args])


def _set_today(monkeypatch: pytest.MonkeyPatch, year: int = 2026, day: int = 6) -> None:
    monkeypatch.setattr(base_mod, "get_date", lambda: (year, day))


@pytest.mark.parametrize("help_flag", ["-h", "--help"])
def test_build_help_displays_usage_and_exits_zero(
    capsys: pytest.CaptureFixture[str], help_flag: str
) -> None:
    parser = build_help()
    with pytest.raises(SystemExit) as exc_info:
        parser.parse_args([help_flag])
    assert exc_info.value.code == 0
    captured = capsys.readouterr()
    assert "[A]dvent [o]f [K]ode [I]nterface" in captured.out
    assert "--new" in captured.out
    assert "--suite" in captured.out


def test_build_help_parses_year_day_and_action_without_config() -> None:
    args = build_help().parse_args(["2025", "4", "--test"])
    assert args.year == 2025
    assert args.day == 4
    assert args.test is True


def test_build_help_rejects_mutually_exclusive_flags() -> None:
    with pytest.raises(SystemExit):
        build_help().parse_args(["--run", "--test"])


def test_parse_init_accepts_init_command(monkeypatch: pytest.MonkeyPatch) -> None:
    _set_argv(monkeypatch, "init")
    args = parse_init()
    assert args.command == "init"


@pytest.mark.parametrize("bad_args", [(), ("other",), ("init", "extra")])
def test_parse_init_rejects_invalid_args(
    monkeypatch: pytest.MonkeyPatch, bad_args: tuple[str, ...]
) -> None:
    _set_argv(monkeypatch, *bad_args)
    with pytest.raises(SystemExit):
        parse_init()


def test_parse_args_uses_defaults_from_today(
    aoc_config: AocConfig, monkeypatch: pytest.MonkeyPatch
) -> None:
    _set_today(monkeypatch, year=2026, day=6)
    _set_argv(monkeypatch)
    args = parse_args(aoc_config)
    assert args.year == 2026
    assert args.day == 6
    assert not any(
        getattr(args, flag)
        for flag in ("new", "run", "all", "test", "download", "update", "suite")
    )


def test_parse_args_clamps_default_day_to_year_max_day(
    aoc_config: AocConfig, monkeypatch: pytest.MonkeyPatch
) -> None:
    _set_today(monkeypatch, year=2026, day=20)
    _set_argv(monkeypatch)
    args = parse_args(aoc_config)
    assert args.year == 2026
    assert args.day == 12


def test_parse_args_respects_older_year_max_day_of_25(
    aoc_config: AocConfig, monkeypatch: pytest.MonkeyPatch
) -> None:
    _set_today(monkeypatch, year=2026, day=1)
    _set_argv(monkeypatch, "2020", "25")
    args = parse_args(aoc_config)
    assert args.year == 2020
    assert args.day == 25


def test_parse_args_rejects_day_above_max_for_selected_year(
    aoc_config: AocConfig, monkeypatch: pytest.MonkeyPatch
) -> None:
    _set_today(monkeypatch, year=2026, day=1)
    _set_argv(monkeypatch, "2026", "13")
    with pytest.raises(SystemExit):
        parse_args(aoc_config)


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
def test_parse_args_sets_action_flags(
    make_config: Callable[..., AocConfig],
    monkeypatch: pytest.MonkeyPatch,
    flag: str,
    attr: str,
) -> None:
    cfg = make_config()
    _set_today(monkeypatch, year=2026, day=6)
    _set_argv(monkeypatch, "2025", "4", flag)
    args = parse_args(cfg)
    assert args.year == 2025
    assert args.day == 4
    assert getattr(args, attr) is True


def test_parse_args_rejects_mutually_exclusive_flags(
    aoc_config: AocConfig, monkeypatch: pytest.MonkeyPatch
) -> None:
    _set_today(monkeypatch, year=2026, day=6)
    _set_argv(monkeypatch, "--run", "--test")
    with pytest.raises(SystemExit):
        parse_args(aoc_config)


def test_parse_args_rejects_invalid_year(
    aoc_config: AocConfig, monkeypatch: pytest.MonkeyPatch
) -> None:
    _set_today(monkeypatch, year=2026, day=6)
    _set_argv(monkeypatch, "2010")
    with pytest.raises(SystemExit):
        parse_args(aoc_config)
