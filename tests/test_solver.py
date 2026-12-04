from dataclasses import dataclass, field
from typing import Any

import pytest

from aoc import solver as solver_mod
from aoc.solver import PuzzleSolver


@dataclass
class FakeData:
    yy: str
    dd: int
    calls: list[str] = field(default_factory=list)

    def input(self) -> list[str]:
        self.calls.append("input")
        return ["in_line_1", "in_line_2"]

    def test(self) -> list[str]:
        self.calls.append("test")
        return ["test_line_1"]

    def day(self, day: int) -> list[str]:
        self.calls.append(f"day:{day}")
        return [f"day_{day}"]


class FakePuzzle:
    def __init__(self, year: str, day: int) -> None:
        self.year = year
        self.day = day
        self.run_inputs: list[list[str]] = []

    def run(self, data: list[str]) -> tuple[int | str, int | str]:
        self.run_inputs.append(data)
        return (f"p1:{data[0]}", f"p2:{len(data)}")

    def run_all(self, data: Any):
        yield (101, 202), 1
        yield ("alpha", "beta"), 3


def _patch_solver_deps(monkeypatch: pytest.MonkeyPatch) -> list[tuple[str, int]]:
    created: list[tuple[str, int]] = []

    def fake_puzzle(year: str, day: int) -> FakePuzzle:
        created.append((year, day))
        return FakePuzzle(year, day)

    def fake_data(yy: str, dd: int) -> FakeData:
        return FakeData(yy, dd)

    monkeypatch.setattr(solver_mod, "Puzzle", fake_puzzle)
    monkeypatch.setattr(solver_mod, "Data", fake_data)
    return created


def test_init_sets_attributes_and_instantiates_puzzle_and_data(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    created = _patch_solver_deps(monkeypatch)
    s = PuzzleSolver(2025, 4)
    assert s.year == 2025
    assert s.day == 4
    assert created == [("2025", 4)]
    assert isinstance(s.puzzle, FakePuzzle)
    assert isinstance(s.data, FakeData)


def test_run_uses_data_input_and_prints_results(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    _patch_solver_deps(monkeypatch)
    s = PuzzleSolver(2025, 4)
    s.run()
    out = capsys.readouterr().out
    assert s.data.calls == ["input"]  # type: ignore
    assert s.puzzle.run_inputs == [["in_line_1", "in_line_2"]]  # type:ignore
    assert "--- AOC 2025 ... Day 04 ---" in out
    assert "Part one: p1:in_line_1" in out
    assert "Part two: p2:2" in out


def test_run_test_uses_data_test_and_prints_results(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    _patch_solver_deps(monkeypatch)
    s = PuzzleSolver(2025, 4)
    s.run_test()
    out = capsys.readouterr().out
    assert s.data.calls == ["test"]  # type: ignore
    assert s.puzzle.run_inputs == [["test_line_1"]]  # type: ignore
    assert "--- AOC 2025 ... Day 04 ---" in out
    assert "Part one: p1:test_line_1" in out
    assert "Part two: p2:1" in out


def test_run_all_prints_each_yielded_day(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    _patch_solver_deps(monkeypatch)
    s = PuzzleSolver(2025, 4)
    s.run_all()
    out = capsys.readouterr().out
    assert "--- AOC 2025 ... Day 01 ---" in out
    assert "Part one: 101" in out
    assert "Part two: 202" in out
    assert "--- AOC 2025 ... Day 03 ---" in out
    assert "Part one: alpha" in out
    assert "Part two: beta" in out
