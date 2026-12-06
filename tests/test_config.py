from pathlib import Path

import pytest

from aoc import config as config_mod
from aoc.config import AocConfig, load_config


def _make_config(workspace: Path) -> AocConfig:
    return AocConfig(
        workspace=workspace,
        puzzles_dir=workspace / "puzzles",
        data_dir=workspace / "data",
        inputs_dir=Path("inputs"),
        readmes_dir=Path("readmes"),
        tests_dir=Path("tests"),
        test_file=Path("test.cover"),
        readme_file=Path("README.md"),
        old_start_year=2015,
        old_max_day=25,
        start_year=2025,
        max_day=12,
        user_agent="test-agent/1.0",
        rate_limit=1.0,
        retries=3,
        timeout=15.0,
        backoff=1.0,
    )


def test_aoc_config_paths_and_helpers(tmp_path: Path) -> None:
    cfg = _make_config(tmp_path)
    assert cfg.sample_file == tmp_path / "test.cover"
    assert cfg.get_url(2025, 3) == "https://adventofcode.com/2025/day/3"
    assert cfg.input_file(2025, 3) == tmp_path / "data" / "2025" / "inputs" / "03.in"
    assert (
        cfg.puzzle_readme(2025, 3) == tmp_path / "data" / "2025" / "readmes" / "03.md"
    )
    assert cfg.solution_file(2025, 3) == tmp_path / "puzzles" / "2025" / "day_03.py"
    assert cfg.solution_readme(2025) == tmp_path / "puzzles" / "2025" / "README.md"
    assert cfg.expected_answers(2025) == tmp_path / "data" / "tests" / "2025.in"


def test_aoc_config_max_day_for_year(tmp_path: Path) -> None:
    cfg = _make_config(tmp_path)
    assert cfg.max_day_for(2015) == 25
    assert cfg.max_day_for(2024) == 25
    assert cfg.max_day_for(2025) == 12
    assert cfg.max_day_for(2026) == 12


def test_load_config_errors_when_missing_workspace_or_settings(
    tmp_path: Path,
) -> None:
    with pytest.raises(NotADirectoryError):
        load_config(tmp_path / "missing_ws")
    ws = tmp_path / "ws"
    ws.mkdir()
    with pytest.raises(FileNotFoundError, match="aoc init"):
        load_config(ws)


def test_load_config_merges_defaults_and_custom_toml(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    defaults_toml = """
[defaults]
root = "puzzles"
data = "data"
inputs = "inputs"
readmes = "readmes"
tests = "tests"

[files]
test_file = "test.cover"
readme = "README.md"

[cli]
old_start_year = 2015
old_max_day = 25
start_year = 2025
max_day = 12

[client]
user_agent = "default-agent"
rate_limit = 3.0
retries = 3
timeout = 15.0
backoff = 1.0
""".strip()
    monkeypatch.setattr(
        config_mod, "_load_defaults", lambda: __import__("tomllib").loads(defaults_toml)
    )
    ws = tmp_path / "workspace"
    (ws / ".aoc").mkdir(parents=True)
    (ws / ".aoc" / "settings.toml").write_text(
        """
[defaults]
root = "custom_puzzles"
data = "custom_data"

[client]
user_agent = "custom-agent/2.0"
retries = 5
""".strip()
        + "\n",
        encoding="utf-8",
    )
    cfg = load_config(ws)
    assert cfg.workspace == ws.resolve()
    assert cfg.puzzles_dir == (ws / "custom_puzzles").resolve()
    assert cfg.data_dir == (ws / "custom_data").resolve()
    assert cfg.inputs_dir == Path("inputs")
    assert cfg.user_agent == "custom-agent/2.0"
    assert cfg.retries == 5
    assert cfg.timeout == 15.0


def test_load_config_rejects_path_outside_workspace(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(
        config_mod,
        "_load_defaults",
        lambda: {
            "defaults": {
                "root": "puzzles",
                "data": "data",
                "inputs": "inputs",
                "readmes": "readmes",
                "tests": "tests",
            },
            "files": {"test_file": "test.cover", "readme": "README.md"},
            "cli": {
                "old_start_year": 2015,
                "old_max_day": 25,
                "start_year": 2025,
                "max_day": 12,
            },
            "client": {
                "user_agent": "agent",
                "rate_limit": 3.0,
                "retries": 3,
                "timeout": 15.0,
                "backoff": 1.0,
            },
        },
    )
    ws = tmp_path / "workspace"
    (ws / ".aoc").mkdir(parents=True)
    (ws / ".aoc" / "settings.toml").write_text(
        '[defaults]\nroot = "../outside"\n',
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="outside the workspace"):
        load_config(ws)
