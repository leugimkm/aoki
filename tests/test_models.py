from pathlib import Path
from types import ModuleType

import pytest

from aoc import models as models_mod
from aoc.models import Data, Puzzle


def _make_solution_module(name: str, p1: int | str, p2: int | str) -> ModuleType:
    mod = ModuleType(name)
    mod.part_one = lambda data, v=p1: v  # type: ignore
    mod.part_two = lambda data, v=p2: v  # type: ignore
    return mod


def test_data_day_input_and_test(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    input_day_1 = tmp_path / "2025" / "inputs" / "01.in"
    input_day_2 = tmp_path / "2025" / "inputs" / "02.in"
    test_file = tmp_path / "test.cover"
    input_day_1.parent.mkdir(parents=True, exist_ok=True)
    input_day_1.write_text("a\nb\n", encoding="utf-8")
    input_day_2.write_text("c\n", encoding="utf-8")
    test_file.write_text("sample_1\nsample_2\n", encoding="utf-8")
    monkeypatch.setattr(
        models_mod,
        "puzzle_input",
        lambda yy, day: str(input_day_1 if day == 1 else input_day_2),
    )
    monkeypatch.setattr(models_mod, "TEST_FILE", str(test_file))
    d = Data(yy="2025", dd=1)
    assert d.day(1) == ["a", "b"]
    assert d.input() == ["a", "b"]
    assert d.day(2) == ["c"]
    assert d.test() == ["sample_1", "sample_2"]


def test_puzzle_post_init_and_run(monkeypatch: pytest.MonkeyPatch) -> None:
    m1 = _make_solution_module("2025.day_01", 10, 20)
    m2 = _make_solution_module("2025.day_02", 30, 40)
    monkeypatch.setattr(
        models_mod, "get_modules", lambda year, day, dirname, module_path: [m1, m2]
    )
    p = Puzzle(year="2025", day=2)
    assert p.solutions == [m1, m2]
    assert p.solution is m2
    assert p.run(["line1"]) == (30, 40)


def test_puzzle_run_all_yields_results_and_day_indices(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    m1 = _make_solution_module("2025.day_01", "p1_d1", "p2_d1")
    m2 = _make_solution_module("2025.day_02", "p1_d2", "p2_d2")
    f1 = tmp_path / "01.in"
    f2 = tmp_path / "02.in"
    f1.write_text("d1\n", encoding="utf-8")
    f2.write_text("d2\n", encoding="utf-8")
    monkeypatch.setattr(
        models_mod, "get_modules", lambda year, day, dirname, module_path: [m1, m2]
    )
    monkeypatch.setattr(
        models_mod, "puzzle_input", lambda yy, day: str(f1 if day == 1 else f2)
    )
    p = Puzzle(year="2025", day=2)
    data = Data(yy="2025", dd=2)
    results = list(p.run_all(data))
    assert results == [(("p1_d1", "p2_d1"), 1), (("p1_d2", "p2_d2"), 2)]
