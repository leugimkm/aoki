from pathlib import Path
from types import ModuleType

import pytest

from aoc import test as test_mod
from aoc.test import SolutionTest, run_suite


def _make_solution_module(name: str, p1: object, p2: object) -> ModuleType:
    mod = ModuleType(name)
    mod.part_one = lambda data, v=p1: v  # type: ignore
    mod.part_two = lambda data, v=p2: v  # type: ignore
    return mod


def _patch_solution_test_env(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    answers: list[tuple[str, ...]],
    modules: list[ModuleType],
) -> dict[int, Path]:
    input_paths: dict[int, Path] = {}
    for day in range(1, len(modules) + 1):
        p = tmp_path / f"{day:02}.in"
        p.write_text(f"input_day_{day}\n", encoding="utf-8")
        input_paths[day] = p
    monkeypatch.setattr(test_mod, "get_date", lambda: (2025, len(modules)))
    monkeypatch.setattr(test_mod, "get_test", lambda year, dirname: answers)
    monkeypatch.setattr(
        test_mod, "get_modules", lambda year, day, dirname, module_path: modules
    )
    monkeypatch.setattr(
        test_mod, "puzzle_input", lambda year, day: str(input_paths[day])
    )
    return input_paths


def test_solution_test_passes_when_answers_match(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    m1 = _make_solution_module("2025.day_01", 11, 22)
    m2 = _make_solution_module("2025.day_02", "ans_p1_d2", "ans_p2_d2")
    _patch_solution_test_env(
        monkeypatch,
        tmp_path,
        answers=[("11", "22"), ("ans_p1_d2", "ans_p2_d2")],
        modules=[m1, m2],
    )
    suite = pytest.importorskip("unittest").defaultTestLoader.loadTestsFromTestCase(
        SolutionTest
    )
    result = (
        pytest.importorskip("unittest")
        .TextTestRunner(stream=pytest.importorskip("io").StringIO())
        .run(suite)
    )
    assert result.wasSuccessful()


def test_solution_test_fails_on_mismatched_answer(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    m1 = _make_solution_module("2025.day_01", 999, 22)
    _patch_solution_test_env(
        monkeypatch, tmp_path, answers=[("11", "22")], modules=[m1]
    )
    unittest = pytest.importorskip("unittest")
    io_mod = pytest.importorskip("io")
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(SolutionTest)
    result = unittest.TextTestRunner(stream=io_mod.StringIO()).run(suite)
    assert not result.wasSuccessful()
    assert len(result.failures) == 1


def test_solution_test_fails_when_expected_answers_missing_for_day(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    m1 = _make_solution_module("2025.day_01", 11, 22)
    m2 = _make_solution_module("2025.day_02", 33, 44)
    _patch_solution_test_env(
        monkeypatch, tmp_path, answers=[("11", "22")], modules=[m1, m2]
    )
    unittest = pytest.importorskip("unittest")
    io_mod = pytest.importorskip("io")
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(SolutionTest)
    result = unittest.TextTestRunner(stream=io_mod.StringIO()).run(suite)
    assert not result.wasSuccessful()
    assert len(result.failures) == 2


def test_run_suite_exits_with_one_on_failure(monkeypatch: pytest.MonkeyPatch) -> None:
    class DummyResult:
        wasSuccessful = staticmethod(lambda: False)

    class DummyRunner:
        def __init__(self, verbosity: int = 2) -> None:
            self.verbosity = verbosity

        def run(self, suite) -> DummyResult:
            return DummyResult()

    monkeypatch.setattr(test_mod.unittest, "TextTestRunner", DummyRunner)
    with pytest.raises(SystemExit) as exc_info:
        run_suite()
    assert exc_info.value.code == 1
