from pathlib import Path

import pytest

from aoc import creator as creator_mod
from aoc.config import AocConfig
from aoc.creator import TEMPLATE, CreatorConfig, FileCreator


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


def _patch_show(
    monkeypatch: pytest.MonkeyPatch, shown: list[str] | None = None
) -> None:
    def _fake_show(msg: str) -> None:
        if shown is not None:
            shown.append(msg)

    monkeypatch.setattr(creator_mod, "show", _fake_show)


def test_creator_config_for_puzzle_builds_expected_paths_and_entry(
    tmp_path: Path,
) -> None:
    cfg = _make_config(tmp_path)
    paths = CreatorConfig.for_puzzle(cfg, 2025, 7, title="Bridge Repair")
    assert paths.solution_file == tmp_path / "puzzles" / "2025" / "day_07.py"
    assert paths.solution_readme == tmp_path / "puzzles" / "2025" / "README.md"
    assert paths.puzzle_input == tmp_path / "data" / "2025" / "inputs" / "07.in"
    assert paths.puzzle_readme == tmp_path / "data" / "2025" / "readmes" / "07.md"
    assert paths.puzzle_tests == tmp_path / "data" / "tests" / "2025.in"
    assert paths.readme_entry == (
        "- [Day 07: Bridge Repair](https://adventofcode.com/2025/day/7) "
        "([view solution](day_07.py))\n"
    )


def test_post_init_loads_puzzle_paths(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    cfg = _make_config(tmp_path)
    expected_paths = CreatorConfig.for_puzzle(cfg, 2025, 1, "Historian Hysteria")
    calls: list[tuple[AocConfig, int, int, str]] = []

    def fake_for_puzzle(
        c: AocConfig, year: int, day: int, title: str = ""
    ) -> CreatorConfig:
        calls.append((c, year, day, title))
        return expected_paths

    monkeypatch.setattr(CreatorConfig, "for_puzzle", fake_for_puzzle)
    fc = FileCreator(
        config=cfg, year=2025, day=1, data="sample", title="Historian Hysteria"
    )
    assert calls == [(cfg, 2025, 1, "Historian Hysteria")]
    assert fc.paths == expected_paths


def test_create_files_creates_all_artifacts(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    cfg = _make_config(tmp_path)
    shown: list[str] = []
    _patch_show(monkeypatch, shown)
    fc = FileCreator(
        config=cfg,
        year=2025,
        day=1,
        data="1000\n2000\n",
        title="Historian Hysteria",
        content="# Day 1: Historian Hysteria\n",
    )
    fc.create_files()
    assert fc.paths.puzzle_input.read_text(encoding="utf-8") == "1000\n2000\n"
    assert fc.paths.solution_file.read_text(encoding="utf-8") == TEMPLATE
    assert (
        fc.paths.puzzle_readme.read_text(encoding="utf-8")
        == "# Day 1: Historian Hysteria\n"
    )
    expected_readme = f"# Table of Contents\n\n## 2025\n\n{fc.paths.readme_entry}"
    assert fc.paths.solution_readme.read_text(encoding="utf-8") == expected_readme
    assert fc.paths.puzzle_tests.read_text(encoding="utf-8") == ""
    assert len(shown) == 5


def test_solution_file_does_not_overwrite_existing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    cfg = _make_config(tmp_path)
    shown: list[str] = []
    _patch_show(monkeypatch, shown)
    fc = FileCreator(config=cfg, year=2025, day=1, data="")
    fc.paths.solution_file.parent.mkdir(parents=True, exist_ok=True)
    custom_code = "def part_one(data):\n    return 42\n"
    fc.paths.solution_file.write_text(custom_code, encoding="utf-8")
    fc.solution_file()
    assert fc.paths.solution_file.read_text(encoding="utf-8") == custom_code
    assert any("already exists" in msg for msg in shown)


def test_puzzle_tests_creates_empty_file_and_does_not_overwrite_existing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    cfg = _make_config(tmp_path)
    shown: list[str] = []
    _patch_show(monkeypatch, shown)
    fc = FileCreator(config=cfg, year=2025, day=1, data="")
    fc.puzzle_tests()
    assert fc.paths.puzzle_tests.exists()
    assert fc.paths.puzzle_tests.read_text(encoding="utf-8") == ""
    existing_content = "142 | 281\n"
    fc.paths.puzzle_tests.write_text(existing_content, encoding="utf-8")
    fc.puzzle_tests()
    assert fc.paths.puzzle_tests.read_text(encoding="utf-8") == existing_content
    assert any("already exists" in msg for msg in shown)


def test_puzzle_readme_and_solution_readme_update_behavior(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    cfg = _make_config(tmp_path)
    _patch_show(monkeypatch)
    fc = FileCreator(
        config=cfg,
        year=2025,
        day=1,
        data="",
        title="Initial Title",
        content="first version\n",
    )
    fc.puzzle_readme()
    assert fc.paths.puzzle_readme.read_text(encoding="utf-8") == "first version\n"
    fc.content = "updated version\n"
    fc.puzzle_readme()
    assert fc.paths.puzzle_readme.read_text(encoding="utf-8") == "updated version\n"
    fc.solution_readme()
    first_entry = fc.paths.readme_entry
    assert (
        fc.paths.solution_readme.read_text(encoding="utf-8")
        == f"# Table of Contents\n\n## 2025\n\n{first_entry}"
    )
    updated_fc = FileCreator(
        config=cfg, year=2025, day=1, data="", title="Renamed Title"
    )
    updated_fc.solution_readme()
    assert (
        fc.paths.solution_readme.read_text(encoding="utf-8")
        == f"# Table of Contents\n\n## 2025\n\n{updated_fc.paths.readme_entry}"
    )
