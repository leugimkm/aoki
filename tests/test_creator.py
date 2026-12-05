from dataclasses import dataclass
from pathlib import Path

import pytest

from aoc import creator as creator_mod
from aoc import utils as utils_mod
from aoc.creator import CreatorConfig, FileCreator


@dataclass
class DummyPuzzleConfig:
    puzzle_input: Path
    solution_file: Path
    puzzle_readme: Path
    solution_readme: Path
    readme_entry: str
    puzzle_tests: Path


def _make_config(base: Path) -> DummyPuzzleConfig:
    return DummyPuzzleConfig(
        puzzle_input=base / "data" / "2025" / "inputs" / "01.in",
        solution_file=base / "puzzles" / "2025" / "day_01.py",
        puzzle_readme=base / "data" / "2025" / "readmes" / "01.md",
        solution_readme=base / "puzzles" / "2025" / "README.md",
        readme_entry=(
            "- [Day 01: Historian Hysteria](https://adventofcode.com/2025/day/1)"
            " ([view solution](day_01.py))\n"
        ),
        puzzle_tests=base / "data" / "tests" / "2025.in",
    )


def _patch_ui(
    monkeypatch: pytest.MonkeyPatch, *, shown: list[str] | None = None
) -> None:
    def _fake_show(msg: str) -> None:
        if shown is not None:
            shown.append(msg)

    if hasattr(creator_mod, "show"):
        monkeypatch.setattr(creator_mod, "show", _fake_show)
    else:
        monkeypatch.setattr(utils_mod, "show", _fake_show)


def test_creator_config_for_puzzle_builds_expected_paths_and_entry(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(creator_mod, "PUZZLES_DIR", Path("puzzles"))
    monkeypatch.setattr(creator_mod, "DATA_DIR", Path("data"))
    monkeypatch.setattr(creator_mod, "READMES_DIR", Path("readmes"))
    monkeypatch.setattr(creator_mod, "TESTS_DIR", Path("tests"))
    monkeypatch.setattr(creator_mod, "README_FILE", "README.md")
    monkeypatch.setattr(
        creator_mod,
        "input_file",
        lambda y, d: Path("data") / str(y) / "inputs" / f"{d:02}.in",
    )
    cfg = CreatorConfig.for_puzzle(2025, 7, title="Bridge Repair")
    assert cfg.solution_file == Path("puzzles/2025/day_07.py")
    assert cfg.solution_readme == Path("puzzles/2025/README.md")
    assert cfg.puzzle_input == Path("data/2025/inputs/07.in")
    assert cfg.puzzle_readme == Path("data/2025/readmes/07.md")
    assert cfg.puzzle_tests == Path("data/tests/2025.in")
    assert cfg.readme_entry == (
        "- [Day 07: Bridge Repair](https://adventofcode.com/2025/day/7) "
        "([view solution](day_07.py))\n"
    )


def test_post_init_loads_puzzle_config(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    expected_cfg = _make_config(tmp_path)
    received_args: list[tuple[int, int, str]] = []

    def fake_for_puzzle(year: int, day: int, title: str = "") -> DummyPuzzleConfig:
        received_args.append((year, day, title))
        return expected_cfg

    monkeypatch.setattr(CreatorConfig, "for_puzzle", fake_for_puzzle)
    fc = FileCreator(year=2025, day=1, data="sample", title="Historian Hysteria")
    assert received_args == [(2025, 1, "Historian Hysteria")]
    assert fc.config == expected_cfg


def test_create_files_creates_all_artifacts(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    cfg = _make_config(tmp_path)
    shown: list[str] = []
    monkeypatch.setattr(CreatorConfig, "for_puzzle", lambda *a, **kw: cfg)
    _patch_ui(monkeypatch, shown=shown)
    fc = FileCreator(
        year=2025,
        day=1,
        data="1000\n2000\n",
        title="Historian Hysteria",
        content="# Day 1: Historian Hysteria\n",
    )
    fc.create_files()
    assert cfg.puzzle_input.read_text(encoding="utf-8") == "1000\n2000\n"
    assert cfg.solution_file.read_text(encoding="utf-8") == creator_mod.TEMPLATE
    assert (
        cfg.puzzle_readme.read_text(encoding="utf-8") == "# Day 1: Historian Hysteria\n"
    )
    expected_readme = f"# Table of Contents\n\n## 2025\n\n{cfg.readme_entry}"
    assert cfg.solution_readme.read_text(encoding="utf-8") == expected_readme
    assert cfg.puzzle_tests.read_text(encoding="utf-8") == ""
    assert len(shown) == 5


def test_solution_file_does_not_overwrite_existing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    cfg = _make_config(tmp_path)
    cfg.solution_file.parent.mkdir(parents=True, exist_ok=True)
    custom_code = "def part_one(data):\n    return 42\n"
    cfg.solution_file.write_text(custom_code, encoding="utf-8")
    shown: list[str] = []
    monkeypatch.setattr(CreatorConfig, "for_puzzle", lambda *a, **kw: cfg)
    _patch_ui(monkeypatch, shown=shown)
    fc = FileCreator(year=2025, day=1, data="")
    fc.solution_file()
    assert cfg.solution_file.read_text(encoding="utf-8") == custom_code
    assert any("already exists" in msg for msg in shown)


def test_puzzle_tests_creates_empty_file_and_does_not_overwrite_existing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    cfg = _make_config(tmp_path)
    shown: list[str] = []
    monkeypatch.setattr(CreatorConfig, "for_puzzle", lambda *a, **kw: cfg)
    _patch_ui(monkeypatch, shown=shown)
    fc = FileCreator(year=2025, day=1, data="")
    fc.puzzle_tests()
    assert cfg.puzzle_tests.exists()
    assert cfg.puzzle_tests.read_text(encoding="utf-8") == ""
    existing_content = "142 | 281\n"
    cfg.puzzle_tests.write_text(existing_content, encoding="utf-8")
    fc.puzzle_tests()
    assert cfg.puzzle_tests.read_text(encoding="utf-8") == existing_content
    assert any("already exists" in msg for msg in shown)


def test_puzzle_readme_and_solution_readme_update_behavior(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    cfg = _make_config(tmp_path)
    monkeypatch.setattr(CreatorConfig, "for_puzzle", lambda *a, **kw: cfg)
    _patch_ui(monkeypatch)
    fc = FileCreator(year=2025, day=1, data="", content="first version\n")
    fc.puzzle_readme()
    assert cfg.puzzle_readme.read_text(encoding="utf-8") == "first version\n"
    fc.content = "updated version\n"
    fc.puzzle_readme()
    assert cfg.puzzle_readme.read_text(encoding="utf-8") == "updated version\n"
    fc.solution_readme()
    assert (
        cfg.solution_readme.read_text(encoding="utf-8")
        == f"# Table of Contents\n\n## 2025\n\n{cfg.readme_entry}"
    )
    fc.solution_readme()
    assert (
        cfg.solution_readme.read_text(encoding="utf-8")
        == f"# Table of Contents\n\n## 2025\n\n{cfg.readme_entry * 2}"
    )
