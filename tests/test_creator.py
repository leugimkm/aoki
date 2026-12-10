import pytest

from aoki import creator as creator_mod
from aoki.config import AocConfig
from aoki.creator import TEMPLATE, CreatorConfig, FileCreator


def _patch_show(
    monkeypatch: pytest.MonkeyPatch, shown: list[str] | None = None
) -> None:
    def _fake_show(msg: str) -> None:
        if shown is not None:
            shown.append(msg)

    monkeypatch.setattr(creator_mod, "show", _fake_show)


def test_creator_config_for_puzzle_builds_expected_paths_and_entry(
    aoc_config: AocConfig,
) -> None:
    ws = aoc_config.workspace
    paths = CreatorConfig.for_puzzle(aoc_config, 2025, 7, title="Bridge Repair")
    assert paths.solution_file == ws / "solutions" / "2025" / "day_07.py"
    assert paths.solution_readme == ws / "solutions" / "2025" / "README.md"
    assert paths.puzzle_input == ws / "data" / "2025" / "inputs" / "07.in"
    assert paths.puzzle_readme == ws / "data" / "2025" / "readmes" / "07.md"
    assert paths.puzzle_sample == ws / "data" / "2025" / "samples" / "07.in"
    assert paths.puzzle_tests == ws / "data" / "tests" / "2025.in"
    assert paths.readme_entry == (
        "- [Day 07: Bridge Repair](https://adventofcode.com/2025/day/7) "
        "([view solution](day_07.py))\n"
    )


def test_post_init_loads_puzzle_paths(
    aoc_config: AocConfig, monkeypatch: pytest.MonkeyPatch
) -> None:
    expected_paths = CreatorConfig.for_puzzle(aoc_config, 2025, 1, "Historian Hysteria")
    calls: list[tuple[AocConfig, int, int, str]] = []

    def fake_for_puzzle(
        c: AocConfig, year: int, day: int, title: str = ""
    ) -> CreatorConfig:
        calls.append((c, year, day, title))
        return expected_paths

    monkeypatch.setattr(CreatorConfig, "for_puzzle", fake_for_puzzle)
    fc = FileCreator(
        config=aoc_config, year=2025, day=1, data="sample", title="Historian Hysteria"
    )
    assert calls == [(aoc_config, 2025, 1, "Historian Hysteria")]
    assert fc.paths == expected_paths


def test_create_files_creates_all_artifacts(
    aoc_config: AocConfig, monkeypatch: pytest.MonkeyPatch
) -> None:
    shown: list[str] = []
    _patch_show(monkeypatch, shown)
    fc = FileCreator(
        config=aoc_config,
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
    assert fc.paths.puzzle_sample.exists()
    assert fc.paths.puzzle_sample.read_text(encoding="utf-8") == ""
    assert fc.paths.puzzle_tests.read_text(encoding="utf-8") == ""
    assert len(shown) == 6


def test_solution_file_does_not_overwrite_existing(
    aoc_config: AocConfig, monkeypatch: pytest.MonkeyPatch
) -> None:
    shown: list[str] = []
    _patch_show(monkeypatch, shown)
    fc = FileCreator(config=aoc_config, year=2025, day=1, data="")
    fc.paths.solution_file.parent.mkdir(parents=True, exist_ok=True)
    custom_code = "def part_one(data):\n    return 42\n"
    fc.paths.solution_file.write_text(custom_code, encoding="utf-8")
    fc.solution_file()
    assert fc.paths.solution_file.read_text(encoding="utf-8") == custom_code
    assert any("already exists" in msg for msg in shown)


def test_puzzle_sample_creates_empty_file_and_does_not_overwrite_existing(
    aoc_config: AocConfig, monkeypatch: pytest.MonkeyPatch
) -> None:
    shown: list[str] = []
    _patch_show(monkeypatch, shown)
    fc = FileCreator(config=aoc_config, year=2025, day=1, data="")
    fc.puzzle_sample()
    assert fc.paths.puzzle_sample.exists()
    assert fc.paths.puzzle_sample.read_text(encoding="utf-8") == ""
    existing_sample = "3   4\n4   3\n"
    fc.paths.puzzle_sample.write_text(existing_sample, encoding="utf-8")
    fc.puzzle_sample()
    assert fc.paths.puzzle_sample.read_text(encoding="utf-8") == existing_sample
    assert any("already exists" in msg for msg in shown)


def test_puzzle_tests_creates_empty_file_and_does_not_overwrite_existing(
    aoc_config: AocConfig, monkeypatch: pytest.MonkeyPatch
) -> None:
    shown: list[str] = []
    _patch_show(monkeypatch, shown)
    fc = FileCreator(config=aoc_config, year=2025, day=1, data="")
    fc.puzzle_tests()
    assert fc.paths.puzzle_tests.exists()
    assert fc.paths.puzzle_tests.read_text(encoding="utf-8") == ""
    existing_content = "142 | 281\n"
    fc.paths.puzzle_tests.write_text(existing_content, encoding="utf-8")
    fc.puzzle_tests()
    assert fc.paths.puzzle_tests.read_text(encoding="utf-8") == existing_content
    assert any("already exists" in msg for msg in shown)


def test_puzzle_input_and_readme_overwrite_existing(
    aoc_config: AocConfig, monkeypatch: pytest.MonkeyPatch
) -> None:
    shown: list[str] = []
    _patch_show(monkeypatch, shown)
    fc = FileCreator(
        config=aoc_config,
        year=2025,
        day=1,
        data="old input\n",
        title="Initial Title",
        content="first version\n",
    )
    fc.puzzle_input()
    fc.puzzle_readme()
    assert fc.paths.puzzle_input.read_text(encoding="utf-8") == "old input\n"
    assert fc.paths.puzzle_readme.read_text(encoding="utf-8") == "first version\n"
    fc.data = "new input\n"
    fc.content = "updated version\n"
    fc.puzzle_input()
    fc.puzzle_readme()
    assert fc.paths.puzzle_input.read_text(encoding="utf-8") == "new input\n"
    assert fc.paths.puzzle_readme.read_text(encoding="utf-8") == "updated version\n"
    assert any("updated" in msg for msg in shown)


def test_solution_readme_update_behavior(
    aoc_config: AocConfig, monkeypatch: pytest.MonkeyPatch
) -> None:
    _patch_show(monkeypatch)
    fc = FileCreator(
        config=aoc_config,
        year=2025,
        day=1,
        data="",
        title="Initial Title",
        content="first version\n",
    )
    fc.solution_readme()
    first_entry = fc.paths.readme_entry
    assert (
        fc.paths.solution_readme.read_text(encoding="utf-8")
        == f"# Table of Contents\n\n## 2025\n\n{first_entry}"
    )
    updated_fc = FileCreator(
        config=aoc_config, year=2025, day=1, data="", title="Renamed Title"
    )
    updated_fc.solution_readme()
    assert (
        fc.paths.solution_readme.read_text(encoding="utf-8")
        == f"# Table of Contents\n\n## 2025\n\n{updated_fc.paths.readme_entry}"
    )
    ws_readme = aoc_config.workspace / aoc_config.readme_file
    assert ws_readme.exists()
    assert "- [AOC-2025](solutions/2025/README.md)" in ws_readme.read_text(
        encoding="utf-8"
    )
