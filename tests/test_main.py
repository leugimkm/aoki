from argparse import Namespace
from dataclasses import dataclass, field

import pytest

from aoc import __main__ as main_mod
from aoc import test as test_mod
from aoc.__main__ import _lazy_factory, main


@dataclass
class FakeClient:
    id: int


@dataclass
class FakeSolver:
    year: int
    day: int
    calls: list[str] = field(default_factory=list)

    def run(self) -> None:
        self.calls.append("run")

    def run_test(self) -> None:
        self.calls.append("run_test")

    def run_all(self) -> None:
        self.calls.append("run_all")


def _make_args(**overrides: object) -> Namespace:
    defaults: dict[str, object] = {
        "year": 2025,
        "day": 3,
        "test": False,
        "all": False,
        "download": False,
        "new": False,
        "update": False,
        "suite": False,
    }
    defaults.update(overrides)
    return Namespace(**defaults)


def _patch_main_env(
    monkeypatch: pytest.MonkeyPatch,
    args: Namespace,
) -> dict[str, list[object]]:
    log: dict[str, list[object]] = {
        "shown": [],
        "clients": [],
        "solvers": [],
        "downloaded": [],
        "created": [],
        "updated": [],
        "suite": [],
    }
    client_seq = 0

    def fake_client() -> FakeClient:
        nonlocal client_seq
        client_seq += 1
        c = FakeClient(id=client_seq)
        log["clients"].append(c)
        return c

    def fake_solver(year: int, day: int) -> FakeSolver:
        s = FakeSolver(year=year, day=day)
        log["solvers"].append(s)
        return s

    monkeypatch.setattr(main_mod, "parse_args", lambda: args)
    monkeypatch.setattr(main_mod, "AocClient", fake_client)
    monkeypatch.setattr(main_mod, "PuzzleSolver", fake_solver)
    monkeypatch.setattr(main_mod, "width", lambda: 100)
    monkeypatch.setattr(
        main_mod, "show", lambda msg, width=80: log["shown"].append((msg, width))
    )
    monkeypatch.setattr(
        main_mod,
        "download_puzzle_input",
        lambda client, year, day: log["downloaded"].append((client, year, day)),
    )
    monkeypatch.setattr(
        main_mod,
        "create_new_puzzle",
        lambda client, year, day: log["created"].append((client, year, day)),
    )
    monkeypatch.setattr(
        main_mod,
        "update_puzzle_readme",
        lambda client, year, day: log["updated"].append((client, year, day)),
    )
    monkeypatch.setattr(test_mod, "run_suite", lambda: log["suite"].append("ran"))
    return log


def test_lazy_factory_instantiates_once() -> None:
    calls = 0

    def build() -> dict[str, int]:
        nonlocal calls
        calls += 1
        return {"count": calls}

    getter = _lazy_factory(build)
    first = getter()
    second = getter()
    assert calls == 1
    assert first is second


def test_main_default_runs_solver_run(monkeypatch: pytest.MonkeyPatch) -> None:
    log = _patch_main_env(monkeypatch, _make_args(year=2025, day=3))
    main()
    assert log["shown"] == [("Puzzle input", 100)]
    assert len(log["solvers"]) == 1
    solver = log["solvers"][0]
    assert isinstance(solver, FakeSolver)
    assert (solver.year, solver.day) == (2025, 3)
    assert solver.calls == ["run"]
    assert log["clients"] == []


def test_main_test_flag(monkeypatch: pytest.MonkeyPatch) -> None:
    log = _patch_main_env(monkeypatch, _make_args(test=True))
    main()
    assert log["shown"] == [("Test", 100)]
    assert log["solvers"][0].calls == ["run_test"]  # type: ignore[attr-defined]


def test_main_all_flag(monkeypatch: pytest.MonkeyPatch) -> None:
    log = _patch_main_env(monkeypatch, _make_args(year=2024, all=True))
    main()
    assert log["shown"] == [("All from 2024", 100)]
    assert log["solvers"][0].calls == ["run_all"]  # type: ignore[attr-defined]


def test_main_download_flag(monkeypatch: pytest.MonkeyPatch) -> None:
    log = _patch_main_env(monkeypatch, _make_args(year=2025, day=6, download=True))
    main()
    assert len(log["clients"]) == 1
    assert log["downloaded"] == [(log["clients"][0], 2025, 6)]
    assert log["solvers"] == []


def test_main_new_flag(monkeypatch: pytest.MonkeyPatch) -> None:
    log = _patch_main_env(monkeypatch, _make_args(year=2025, day=7, new=True))
    main()
    assert log["shown"] == [("Creating puzzle 2025 day 07", 100)]
    assert len(log["clients"]) == 1
    assert log["created"] == [(log["clients"][0], 2025, 7)]


def test_main_update_flag(monkeypatch: pytest.MonkeyPatch) -> None:
    log = _patch_main_env(monkeypatch, _make_args(year=2025, day=8, update=True))
    main()
    assert log["shown"] == [("Updating README for 2025 day 08", 100)]
    assert len(log["clients"]) == 1
    assert log["updated"] == [(log["clients"][0], 2025, 8)]


def test_main_suite_flag(monkeypatch: pytest.MonkeyPatch) -> None:
    log = _patch_main_env(monkeypatch, _make_args(suite=True))
    main()
    assert log["shown"] == [("Running test suite", 100)]
    assert log["suite"] == ["ran"]
    assert log["clients"] == []
    assert log["solvers"] == []
