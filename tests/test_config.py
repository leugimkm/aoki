import tomllib
from pathlib import Path

import pytest

from aoki import config as config_mod
from aoki.config import AocConfig, load_config


def test_aoc_config_paths_and_helpers(aoc_config: AocConfig) -> None:
    ws = aoc_config.workspace
    assert aoc_config.get_url(2025, 3) == "https://adventofcode.com/2025/day/3"
    assert aoc_config.input_file(2025, 3) == ws / "data" / "2025" / "inputs" / "03.in"
    assert (
        aoc_config.puzzle_readme(2025, 3) == ws / "data" / "2025" / "readmes" / "03.md"
    )
    assert aoc_config.sample_file(2025, 3) == ws / "data" / "2025" / "samples" / "03.in"
    assert aoc_config.solution_file(2025, 3) == ws / "solutions" / "2025" / "day_03.py"
    assert aoc_config.solution_readme(2025) == ws / "solutions" / "2025" / "README.md"
    assert aoc_config.expected_answers(2025) == ws / "data" / "tests" / "2025.in"


def test_aoc_config_max_day_for_year(aoc_config: AocConfig) -> None:
    assert aoc_config.max_day_for(2015) == 25
    assert aoc_config.max_day_for(2024) == 25
    assert aoc_config.max_day_for(2025) == 12
    assert aoc_config.max_day_for(2026) == 12


def test_load_config_errors_when_missing_workspace_and_uses_defaults(
    tmp_path: Path,
) -> None:
    with pytest.raises(NotADirectoryError):
        load_config(tmp_path / "missing_ws")
    ws = tmp_path / "ws"
    ws.mkdir()
    cfg = load_config(ws)
    assert cfg.workspace == ws.resolve()
    assert cfg.solutions_dir == (ws / "solutions").resolve()
    assert cfg.data_dir == (ws / "data").resolve()


def test_load_config_merges_defaults_and_custom_toml(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    defaults_toml = """
[defaults]
solutions= "solutions"
data = "data"
inputs = "inputs"
readmes = "readmes"
samples = "samples"
tests = "tests"

[files]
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
        config_mod, "_load_defaults", lambda: tomllib.loads(defaults_toml)
    )
    ws = tmp_path / "workspace"
    (ws / ".aoki").mkdir(parents=True)
    (ws / ".aoki" / "settings.toml").write_text(
        """
[defaults]
solutions = "custom_solutions"
data = "custom_data"
samples = "custom_samples"

[client]
user_agent = "custom-agent/2.0"
retries = 5
""".strip()
        + "\n",
        encoding="utf-8",
    )
    cfg = load_config(ws)
    assert cfg.workspace == ws.resolve()
    assert cfg.solutions_dir == (ws / "custom_solutions").resolve()
    assert cfg.data_dir == (ws / "custom_data").resolve()
    assert cfg.inputs_dir == Path("inputs")
    assert cfg.samples_dir == Path("custom_samples")
    assert cfg.data_dir / cfg.samples_dir in cfg.data_subdirs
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
                "solutions": "solutions",
                "data": "data",
                "inputs": "inputs",
                "readmes": "readmes",
                "samples": "samples",
                "tests": "tests",
            },
            "files": {"readme": "README.md"},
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
    (ws / ".aoki").mkdir(parents=True)
    (ws / ".aoki" / "settings.toml").write_text(
        '[defaults]\nsolutions = "../outside"\n', encoding="utf-8"
    )
    with pytest.raises(ValueError, match="outside the workspace"):
        load_config(ws)
