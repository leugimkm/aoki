import pytest

from aoki import solver as solver_mod
from aoki.config import AocConfig
from aoki.solver import PuzzleSolver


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

    monkeypatch.setattr(solver_mod, "Puzzle", FakePuzzle)
    monkeypatch.setattr(solver_mod, "Data", FakeData)
    return recorded


def test_init_sets_attributes_and_instantiates_puzzle_and_data(
    aoc_config: AocConfig, monkeypatch: pytest.MonkeyPatch
) -> None:
    recorded = _patch_solver_deps(monkeypatch)
    solver = PuzzleSolver(aoc_config, 2025, 4)
    assert solver.config is aoc_config
    assert solver.year == 2025
    assert solver.day == 4
    assert recorded["puzzle_args"] == (aoc_config, 2025, 4)
    assert recorded["data_args"] == (aoc_config, 2025, 4)


def test_run_uses_data_input_and_prints_results(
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


def test_run_test_uses_data_test_and_prints_results(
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


def test_run_all_prints_each_yielded_day(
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
