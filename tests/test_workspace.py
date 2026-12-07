from pathlib import Path

import pytest

from aoc import config as config_mod
from aoc import workspace as workspace_mod
from aoc.config import AocConfig
from aoc.workspace import Workspace

SAMPLE_SETTINGS_TOML = (
    """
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
user_agent = "test-agent/1.0"
rate_limit = 1.0
retries = 3
timeout = 15.0
backoff = 1.0
""".strip()
    + "\n"
)


def _patch_workspace_defaults(
    monkeypatch: pytest.MonkeyPatch, settings_text: str = SAMPLE_SETTINGS_TOML
) -> None:
    monkeypatch.setattr(config_mod, "default_settings_text", lambda: settings_text)
    monkeypatch.setattr(workspace_mod, "default_settings_text", lambda: settings_text)


def test_workspace_init_creates_structure_and_returns_config(
    aoc_config: AocConfig, monkeypatch: pytest.MonkeyPatch
) -> None:
    _patch_workspace_defaults(monkeypatch)
    ws = Workspace(aoc_config.workspace / "aoc_ws")
    assert ws.initialized is False
    cfg = ws.init()
    assert isinstance(cfg, AocConfig)
    assert ws.initialized is True
    assert ws.config_file.is_file()
    assert ws.config_file.read_text(encoding="utf-8") == SAMPLE_SETTINGS_TOML
    assert ws.env_file.is_file()
    assert cfg.sample_file.is_file()
    assert cfg.puzzles_dir.is_dir()
    assert (cfg.data_dir / cfg.inputs_dir).is_dir()
    assert (cfg.data_dir / cfg.readmes_dir).is_dir()
    assert (cfg.data_dir / cfg.tests_dir).is_dir()


def test_workspace_init_raises_if_already_initialized(
    aoc_config: AocConfig, monkeypatch: pytest.MonkeyPatch
) -> None:
    _patch_workspace_defaults(monkeypatch)
    ws = Workspace(aoc_config.workspace / "aoc_ws")
    ws.init()
    with pytest.raises(FileExistsError, match="already initialized"):
        ws.init()


def test_workspace_load_reads_custom_settings(
    aoc_config: AocConfig, monkeypatch: pytest.MonkeyPatch
) -> None:
    _patch_workspace_defaults(monkeypatch)
    ws = Workspace(aoc_config.workspace / "aoc_ws")
    ws.init()
    custom_toml = SAMPLE_SETTINGS_TOML.replace(
        'user_agent = "test-agent/1.0"',
        'user_agent = "custom-client"',
    )
    ws.config_file.write_text(custom_toml, encoding="utf-8")
    cfg = ws.load()
    assert cfg.workspace == ws.root
    assert cfg.user_agent == "custom-client"


def test_workspace_discover_returns_initialized_or_raises(
    aoc_config: AocConfig, monkeypatch: pytest.MonkeyPatch
) -> None:
    _patch_workspace_defaults(monkeypatch)
    target = aoc_config.workspace / "project"
    with pytest.raises(FileNotFoundError, match="aoc init"):
        Workspace.discover(target)
    ws = Workspace(target)
    ws.init()
    discovered = Workspace.discover(target)
    assert isinstance(discovered, Workspace)
    assert discovered.root == target.resolve()


def test_workspace_defaults_to_cwd_when_root_is_none(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _patch_workspace_defaults(monkeypatch)
    monkeypatch.chdir(tmp_path)
    ws = Workspace()
    assert ws.root == tmp_path.resolve()
