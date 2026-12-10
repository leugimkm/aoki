import sys
from pathlib import Path
from types import ModuleType
from typing import cast

import pytest

from aoki import models as models_mod
from aoki.config import AocConfig
from aoki.models import Data, Puzzle, PuzzleSolver


def _write_solution(cfg: AocConfig, year: int, day: int, body: str) -> Path:
    year_pkg_dir = cfg.solutions_dir / str(year)
    year_pkg_dir.mkdir(parents=True, exist_ok=True)
    (year_pkg_dir / "__init__.py").touch(exist_ok=True)
    sol_path = year_pkg_dir / f"day_{day:02}.py"
    sol_path.write_text(body, encoding="utf-8")
    return sol_path


def _clear_year_modules(year: int, max_day: int) -> None:
    sys.modules.pop(str(year), None)
    for d in range(1, max_day + 1):
        sys.modules.pop(f"{year}.day_{d:02}", None)


def _patch_solver_deps(
    monkeypatch: pytest.MonkeyPatch,
    *,
    run_result: tuple[int | str, int | str] = (11, 22),
    all_items: list[tuple[tuple[int | str, int | str], int]] | None = None,
) -> dict[str, object]:
    recorded: dict[str, object] = {
        "puzzle_args": None,
        "data_args": None,
        "run_inputs": [],
        "run_all_arg": None,
    }

    class FakePuzzle:
        def __init__(self, config: AocConfig, year: int, day: int) -> None:
            recorded["puzzle_args"] = (config, year, day)

        def run(self, dataset: list[str]) -> tuple[int | str, int | str]:
            cast_list = list(recorded["run_inputs"])  # type: ignore[arg-type]
            cast_list.append(dataset)
            recorded["run_inputs"] = cast_list
            return run_result

        def run_all(self, get_day_data):
            recorded["run_all_arg"] = get_day_data
            return iter(all_items or [((1, 2), 1), (("a", "b"), 2)])

    class FakeData:
        def __init__(self, config: AocConfig, year: int, day: int) -> None:
            recorded["data_args"] = (config, year, day)

        def input(self) -> list[str]:
            return ["real_1", "real_2"]

        def test(self) -> list[str]:
            return ["sample_1"]

        def day_data(self, day: int) -> list[str]:
            return [f"day_{day}"]

    monkeypatch.setattr(models_mod, "Puzzle", FakePuzzle)
    monkeypatch.setattr(models_mod, "Data", FakeData)
    return recorded


def test_data_reads_day_input_and_sample_file(aoc_config: AocConfig) -> None:
    day1_input = aoc_config.input_file(2025, 1)
    day2_input = aoc_config.input_file(2025, 2)
    sample_file = aoc_config.sample_file(2025, 1)
    day1_input.parent.mkdir(parents=True, exist_ok=True)
    day2_input.parent.mkdir(parents=True, exist_ok=True)
    sample_file.parent.mkdir(parents=True, exist_ok=True)
    day1_input.write_text("line1\nline2\n", encoding="utf-8")
    day2_input.write_text("other\n", encoding="utf-8")
    sample_file.write_text("sample_a\nsample_b\n", encoding="utf-8")
    data = Data(config=aoc_config, year=cast(int, "2025"), day=1)
    assert data.year == 2025
    assert data.input() == ["line1", "line2"]
    assert data.day_data(2) == ["other"]
    assert data.day_sample(1) == ["sample_a", "sample_b"]
    assert data.test() == ["sample_a", "sample_b"]


def test_puzzle_loads_solutions_runs_single_and_runs_all_in_order(
    aoc_config: AocConfig, monkeypatch: pytest.MonkeyPatch
) -> None:
    _write_solution(
        aoc_config,
        2025,
        2,
        "def part_one(data):\n    return f'd2p1:{len(data)}'\n\n"
        "def part_two(data):\n    return f'd2p2:{len(data)}'\n",
    )
    _write_solution(
        aoc_config,
        2025,
        1,
        "def part_one(data):\n    return sum(int(x) for x in data)\n\n"
        "def part_two(data):\n    return sum(int(x) * 2 for x in data)\n",
    )
    aoc_config.input_file(2025, 1).parent.mkdir(parents=True, exist_ok=True)
    aoc_config.input_file(2025, 1).write_text("2\n3\n", encoding="utf-8")
    aoc_config.input_file(2025, 2).write_text("10\n", encoding="utf-8")
    monkeypatch.setattr(sys, "path", list(sys.path))
    _clear_year_modules(2025, aoc_config.max_day_for(2025))
    data = Data(config=aoc_config, year=2025, day=1)
    puzzle = Puzzle(config=aoc_config, year=cast(int, "2025"), day=1)
    assert puzzle.year == 2025
    assert sorted(puzzle.solutions) == [1, 2]
    assert isinstance(puzzle.solution, ModuleType)
    assert puzzle.run(data.input()) == (5, 10)
    all_results = list(puzzle.run_all(data.day_data))
    assert all_results == [((5, 10), 1), (("d2p1:1", "d2p2:1"), 2)]


def test_puzzle_raises_when_day_solution_is_missing(
    aoc_config: AocConfig, monkeypatch: pytest.MonkeyPatch
) -> None:
    _write_solution(
        aoc_config,
        2025,
        1,
        "def part_one(data):\n    return 1\n\ndef part_two(data):\n    return 2\n",
    )
    monkeypatch.setattr(sys, "path", list(sys.path))
    _clear_year_modules(2025, aoc_config.max_day_for(2025))
    with pytest.raises(FileNotFoundError, match="Solution not found"):
        Puzzle(config=aoc_config, year=2025, day=4)


def test_puzzle_raises_attribute_error_when_part_is_missing(
    aoc_config: AocConfig, monkeypatch: pytest.MonkeyPatch
) -> None:
    _write_solution(aoc_config, 2025, 1, "def part_one(data):\n    return 1\n")
    monkeypatch.setattr(sys, "path", list(sys.path))
    _clear_year_modules(2025, aoc_config.max_day_for(2025))
    puzzle = Puzzle(config=aoc_config, year=2025, day=1)
    with pytest.raises(AttributeError, match="part_two"):
        puzzle.run(["1"])


def test_solver_init_sets_attributes_and_instantiates_puzzle_and_data(
    aoc_config: AocConfig, monkeypatch: pytest.MonkeyPatch
) -> None:
    recorded = _patch_solver_deps(monkeypatch)
    solver = PuzzleSolver(aoc_config, 2025, 4)
    assert solver.config is aoc_config
    assert solver.year == 2025
    assert solver.day == 4
    assert recorded["puzzle_args"] == (aoc_config, 2025, 4)
    assert recorded["data_args"] == (aoc_config, 2025, 4)


def test_solver_run_uses_data_input_and_prints_results(
    aoc_config: AocConfig,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    recorded = _patch_solver_deps(monkeypatch, run_result=(100, 200))
    solver = PuzzleSolver(aoc_config, 2025, 3)
    solver.run()
    assert recorded["run_inputs"] == [["real_1", "real_2"]]
    out = capsys.readouterr().out
    assert "--- AOC 2025 ... Day 03 ---" in out
    assert "Part one: 100" in out
    assert "Part two: 200" in out


def test_solver_run_test_uses_data_test_and_prints_results(
    aoc_config: AocConfig,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    recorded = _patch_solver_deps(monkeypatch, run_result=("p1", "p2"))
    solver = PuzzleSolver(aoc_config, 2025, 7)
    solver.run_test()
    assert recorded["run_inputs"] == [["sample_1"]]
    out = capsys.readouterr().out
    assert "--- AOC 2025 ... Day 07 ---" in out
    assert "Part one: p1" in out
    assert "Part two: p2" in out


def test_solver_run_all_prints_each_yielded_day(
    aoc_config: AocConfig,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    recorded = _patch_solver_deps(
        monkeypatch,
        all_items=[((10, 20), 1), ((30, 40), 2)],
    )
    solver = PuzzleSolver(aoc_config, 2025, 1)
    solver.run_all()
    assert callable(recorded["run_all_arg"])
    out = capsys.readouterr().out
    assert "--- AOC 2025 ... Day 01 ---" in out
    assert "Part one: 10\nPart two: 20" in out
    assert "--- AOC 2025 ... Day 02 ---" in out
    assert "Part one: 30\nPart two: 40" in out
