from pathlib import Path

import pytest

from aoki import config as config_mod
from aoki import workspace as workspace_mod
from aoki.config import AocConfig
from aoki.workspace import (
    Workspace,
    discover_years,
    render_toc_section,
    sync_workspace_readme,
)

SAMPLE_SETTINGS_TOML = (
    """
[defaults]
solutions = "solutions"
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


def _initialized_workspace(
    aoc_config: AocConfig, monkeypatch: pytest.MonkeyPatch
) -> Workspace:
    _patch_workspace_defaults(monkeypatch)
    ws = Workspace(aoc_config.workspace / "aoki_ws")
    ws.init()
    return ws


def test_workspace_init_creates_structure_and_returns_config(
    aoc_config: AocConfig, monkeypatch: pytest.MonkeyPatch
) -> None:
    _patch_workspace_defaults(monkeypatch)
    ws = Workspace(aoc_config.workspace / "aoki_ws")
    assert ws.initialized is False
    cfg = ws.init()
    assert isinstance(cfg, AocConfig)
    assert ws.initialized is True
    assert ws.config_file.is_file()
    assert ws.config_file.read_text(encoding="utf-8") == SAMPLE_SETTINGS_TOML
    assert ws.env_file.is_file()
    assert cfg.solutions_dir.is_dir()
    assert (cfg.data_dir / cfg.inputs_dir).is_dir()
    assert (cfg.data_dir / cfg.readmes_dir).is_dir()
    assert (cfg.data_dir / cfg.samples_dir).is_dir()
    assert (cfg.data_dir / cfg.tests_dir).is_dir()
    ws_readme = cfg.workspace / cfg.readme_file
    assert ws_readme.is_file()
    content = ws_readme.read_text(encoding="utf-8")
    assert "data/" in content
    assert ".env" in content
    assert "AOC-2022" not in content


def test_workspace_init_raises_if_already_initialized(
    aoc_config: AocConfig, monkeypatch: pytest.MonkeyPatch
) -> None:
    ws = _initialized_workspace(aoc_config, monkeypatch)
    with pytest.raises(FileExistsError, match="already initialized"):
        ws.init()


def test_workspace_load_reads_custom_settings(
    aoc_config: AocConfig, monkeypatch: pytest.MonkeyPatch
) -> None:
    ws = _initialized_workspace(aoc_config, monkeypatch)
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
    with pytest.raises(FileNotFoundError, match="aoki init"):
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


def test_discover_years_and_sync_workspace_readme_preserves_custom_notes(
    aoc_config: AocConfig,
) -> None:
    (aoc_config.solutions_dir / "2024").mkdir(parents=True)
    (aoc_config.solutions_dir / "2025").mkdir(parents=True)
    (aoc_config.solutions_dir / "notes").mkdir(parents=True)
    assert discover_years(aoc_config) == [2024, 2025]
    readme_path = aoc_config.workspace / aoc_config.readme_file
    readme_path.write_text(
        "# Custom Header\n\nKeep this note.\n\n"
        "<!-- AOC:TOC:START -->\nold\n<!-- AOC:TOC:END -->\n\nFooter note.\n",
        encoding="utf-8",
    )
    sync_workspace_readme(aoc_config)
    updated = readme_path.read_text(encoding="utf-8")
    assert "# Custom Header" in updated
    assert "Keep this note." in updated
    assert "Footer note." in updated
    assert "- [AOC-2024](solutions/2024/README.md)" in updated
    assert "- [AOC-2025](solutions/2025/README.md)" in updated
    assert "- [AOC-2022](solutions/2022/README.md)" not in updated
    assert "old" not in updated
    assert "old" not in render_toc_section(aoc_config)
