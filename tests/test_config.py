import importlib
from pathlib import Path

import pytest

from aoc import config as config_mod


def test_puzzle_url_and_puzzle_input_formatting(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(config_mod, "DATA_DIR", Path("data"))
    monkeypatch.setattr(config_mod, "INPUTS_DIR", Path("inputs"))
    assert config_mod.get_url(2025, 3) == "https://adventofcode.com/2025/day/3"
    assert config_mod.input_file(2025, 3) == Path("data/2025/inputs/03.in")
    assert config_mod.input_file("2024", 12) == Path("data/2024/inputs/12.in")


def test_config_reads_custom_settings_ini_on_reload(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    custom_ini = tmp_path / "settings.ini"
    custom_ini.write_text(
        """
[defaults]
root = custom_puzzles
data = custom_data
inputs = custom_inputs
readmes = custom_readmes
tests = custom_tests

[client]
user_agent = custom-agent/1.0
rate_limit = 5
retries = 4
timeout = 20.5
backoff = 2.0

[files]
test_file = custom.cover
readme = custom_readme.md

[cli]
old_start_year = 2016
old_max_day = 25
start_year = 2025
max_day = 12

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
        assert reloaded.OLD_START_YEAR == 2016
        assert reloaded.PUZZLES_DIR == Path("custom_puzzles")
        assert reloaded.DATA_DIR == Path("custom_data")
        assert reloaded.TESTS_DIR == Path("custom_tests")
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
