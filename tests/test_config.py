import importlib
from pathlib import Path

import pytest

from aoc import config as config_mod


def test_max_days_for_year_classic_and_modern(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(config_mod, "CLASSIC_MAX_DAY", 25)
    monkeypatch.setattr(config_mod, "MODERN_START_YEAR", 2025)
    monkeypatch.setattr(config_mod, "MODERN_MAX_DAY", 12)
    assert config_mod.max_days_for_year(2015) == 25
    assert config_mod.max_days_for_year(2024) == 25
    assert config_mod.max_days_for_year(2025) == 12
    assert config_mod.max_days_for_year(2026) == 12


def test_puzzle_url_and_puzzle_input_formatting(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(config_mod, "DATA_DIR", Path("data"))
    monkeypatch.setattr(config_mod, "INPUTS_DIR", Path("inputs"))
    assert config_mod.puzzle_url(2025, 3) == "https://adventofcode.com/2025/day/3"
    assert config_mod.puzzle_input(2025, 3) == Path("data/2025/inputs/03.in")
    assert config_mod.puzzle_input("2024", 12) == Path("data/2024/inputs/12.in")


def test_get_puzzle_config_builds_expected_paths_and_entry(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(config_mod, "PUZZLES_DIR", Path("puzzles"))
    monkeypatch.setattr(config_mod, "DATA_DIR", Path("data"))
    monkeypatch.setattr(config_mod, "INPUTS_DIR", Path("inputs"))
    monkeypatch.setattr(config_mod, "READMES_DIR", Path("readmes"))
    monkeypatch.setattr(config_mod, "README_FILE", "README.md")
    cfg = config_mod.get_puzzle_config(2025, 7, title="Bridge Repair")
    assert cfg.solution_file == Path("puzzles/2025/day_07.py")
    assert cfg.solution_readme == Path("puzzles/2025/README.md")
    assert cfg.puzzle_input == Path("data/2025/inputs/07.in")
    assert cfg.puzzle_readme == Path("data/2025/readmes/07.md")
    assert cfg.readme_entry == (
        "- [Day 07: Bridge Repair](https://adventofcode.com/2025/day/7) "
        "([view solution](day_07.py))\n"
    )


def test_config_reads_custom_settings_ini_on_reload(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    custom_ini = tmp_path / "settings.ini"
    custom_ini.write_text(
        """
[cli]
classic_start_year = 2016
classic_max_day = 25
modern_start_year = 2025
modern_max_day = 12

[defaults]
root = custom_puzzles
data = custom_data
inputs = custom_inputs
readmes = custom_readmes
tests = custom_tests
user_agent = custom-agent/1.0

[client]
rate_limit = 5
retries = 4
timeout = 20.5
backoff = 2.0

[files]
test_file = custom.cover
readme = custom_readme.md
""".strip()
        + "\n",
        encoding="utf-8",
    )
    orig_read = config_mod.ConfigParser.read

    def fake_read(self, filenames, encoding="utf-8"):
        return orig_read(self, [str(custom_ini)], encoding=encoding)

    monkeypatch.setattr(config_mod.ConfigParser, "read", fake_read)
    try:
        reloaded = importlib.reload(config_mod)
        assert reloaded.CLASSIC_START_YEAR == 2016
        assert reloaded.PUZZLES_DIR == Path("custom_puzzles")
        assert reloaded.DATA_DIR == Path("custom_data")
        assert reloaded.TESTS_DIR == Path("custom_data/custom_tests")
        assert reloaded.USER_AGENT == "custom-agent/1.0"
        assert reloaded.RATE_LIMIT == 5
        assert reloaded.MAX_RETRIES == 4
        assert reloaded.REQUEST_TIMEOUT == pytest.approx(20.5)
        assert reloaded.BACKOFF_FACTOR == pytest.approx(2.0)
        assert reloaded.TEST_FILE == "custom.cover"
        assert reloaded.README_FILE == "custom_readme.md"
    finally:
        monkeypatch.undo()
        importlib.reload(config_mod)
