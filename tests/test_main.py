import logging
import sys
from argparse import Namespace
from types import SimpleNamespace

import pytest

from aoki import __main__ as main_mod
from aoki import test as test_mod
from aoki.config import AocConfig


def _ns(**overrides: object) -> Namespace:
    base = {
        "year": 2025,
        "day": 1,
        "new": False,
        "run": False,
        "all": False,
        "test": False,
        "download": False,
        "update": False,
        "suite": False,
    }
    base.update(overrides)
    return Namespace(**base)


@pytest.mark.parametrize("help_flag", ["-h", "--help"])
def test_main_help_bypasses_workspace_discovery(
    monkeypatch: pytest.MonkeyPatch, help_flag: str
) -> None:
    events: list[str] = []

    class FakeParser:
        def parse_args(self) -> Namespace:
            events.append("parse_help")
            return _ns()

    class FakeWorkspace:
        @classmethod
        def discover(cls):
            events.append("discover")
            return cls()

    monkeypatch.setattr(sys, "argv", ["aoc", help_flag])
    monkeypatch.setattr(main_mod, "build_help", lambda: FakeParser())
    monkeypatch.setattr(main_mod, "Workspace", FakeWorkspace)
    main_mod.main()
    assert events == ["parse_help"]


def test_main_missing_workspace_exits_with_code_one(
    monkeypatch: pytest.MonkeyPatch, caplog: pytest.LogCaptureFixture
) -> None:
    events: list[str] = []

    class FakeWorkspace:
        @classmethod
        def discover(cls):
            events.append("discover")
            raise FileNotFoundError(
                "No workspace found in /tmp/project. Run 'aoki init' first."
            )

    monkeypatch.setattr(sys, "argv", ["aoc"])
    monkeypatch.setattr(main_mod, "Workspace", FakeWorkspace)
    with (
        caplog.at_level(logging.ERROR, logger="aoki.__main__"),
        pytest.raises(SystemExit) as exc_info,
    ):
        main_mod.main()
    assert exc_info.value.code == 1
    assert events == ["discover"]
    assert "No workspace found in /tmp/project. Run 'aoki init' first." in caplog.text


def test_main_init_command_initializes_workspace(
    aoc_config: AocConfig, monkeypatch: pytest.MonkeyPatch
) -> None:
    shown: list[str] = []
    calls: list[str] = []

    class FakeWorkspace:
        def init(self) -> AocConfig:
            calls.append("init")
            return aoc_config

    monkeypatch.setattr(sys, "argv", ["aoc", "init"])
    monkeypatch.setattr(main_mod, "parse_init", lambda: calls.append("parse_init"))
    monkeypatch.setattr(main_mod, "Workspace", FakeWorkspace)
    monkeypatch.setattr(main_mod, "show", shown.append)
    main_mod.main()
    assert calls == ["parse_init", "init"]
    assert shown == [f"Workspace initialized: {aoc_config.workspace}"]


def test_main_default_runs_solver_once_and_does_not_create_client(
    aoc_config: AocConfig, monkeypatch: pytest.MonkeyPatch
) -> None:
    events: list[str] = []

    class FakeWorkspace:
        @classmethod
        def discover(cls):
            events.append("discover")
            return cls()

        def load(self) -> AocConfig:
            events.append("load")
            return aoc_config

    class FakeClient:
        def __init__(self, config: AocConfig) -> None:
            events.append("client_init")

    class FakeSolver:
        def __init__(self, config: AocConfig, year: int, day: int) -> None:
            events.append(f"solver_init:{year}:{day}")

        def run(self) -> None:
            events.append("solver_run")

    monkeypatch.setattr(sys, "argv", ["aoc"])
    monkeypatch.setattr(main_mod, "Workspace", FakeWorkspace)
    monkeypatch.setattr(main_mod, "parse_args", lambda c: _ns(year=2025, day=3))
    monkeypatch.setattr(main_mod, "AocClient", FakeClient)
    monkeypatch.setattr(main_mod, "PuzzleSolver", FakeSolver)
    monkeypatch.setattr(main_mod, "show", lambda msg: events.append(f"show:{msg}"))
    main_mod.main()
    assert events == [
        "discover",
        "load",
        "show:Puzzle input",
        "solver_init:2025:3",
        "solver_run",
    ]


@pytest.mark.parametrize(
    ("flag", "workflow_name", "expected_msg"),
    [
        ("download", "download_input", None),
        ("new", "new_puzzle", "Creating puzzle 2025 day 02"),
        ("update", "update_readme", "Updating README for 2025 day 02"),
    ],
)
def test_main_client_workflows(
    aoc_config: AocConfig,
    monkeypatch: pytest.MonkeyPatch,
    flag: str,
    workflow_name: str,
    expected_msg: str | None,
) -> None:
    shown: list[str] = []
    calls: list[tuple[AocConfig, object, int, int]] = []
    fake_client = SimpleNamespace(name="client")

    class FakeWorkspace:
        @classmethod
        def discover(cls):
            return cls()

        def load(self) -> AocConfig:
            return aoc_config

    def _fake_workflow(config: AocConfig, client: object, year: int, day: int) -> None:
        calls.append((config, client, year, day))

    monkeypatch.setattr(sys, "argv", ["aoc"])
    monkeypatch.setattr(main_mod, "Workspace", FakeWorkspace)
    monkeypatch.setattr(
        main_mod, "parse_args", lambda c: _ns(year=2025, day=2, **{flag: True})
    )
    monkeypatch.setattr(main_mod, "AocClient", lambda c: fake_client)
    monkeypatch.setattr(main_mod, workflow_name, _fake_workflow)
    monkeypatch.setattr(main_mod, "show", shown.append)
    main_mod.main()
    assert calls == [(aoc_config, fake_client, 2025, 2)]
    assert shown == ([expected_msg] if expected_msg else [])


def test_main_test_all_and_suite_flags(
    aoc_config: AocConfig, monkeypatch: pytest.MonkeyPatch
) -> None:
    actions: list[str] = []
    suite_configs: list[AocConfig] = []

    class FakeWorkspace:
        @classmethod
        def discover(cls):
            return cls()

        def load(self) -> AocConfig:
            return aoc_config

    class FakeSolver:
        def __init__(self, config: AocConfig, year: int, day: int) -> None:
            pass

        def run_test(self) -> None:
            actions.append("run_test")

        def run_all(self) -> None:
            actions.append("run_all")

    monkeypatch.setattr(sys, "argv", ["aoc"])
    monkeypatch.setattr(main_mod, "Workspace", FakeWorkspace)
    monkeypatch.setattr(main_mod, "PuzzleSolver", FakeSolver)
    monkeypatch.setattr(test_mod, "run_suite", lambda c: suite_configs.append(c))
    monkeypatch.setattr(main_mod, "show", lambda msg: actions.append(msg))
    monkeypatch.setattr(main_mod, "parse_args", lambda c: _ns(test=True))
    main_mod.main()
    monkeypatch.setattr(main_mod, "parse_args", lambda c: _ns(all=True, year=2025))
    main_mod.main()
    monkeypatch.setattr(main_mod, "parse_args", lambda c: _ns(suite=True))
    main_mod.main()
    assert "Test" in actions and "run_test" in actions
    assert "All from 2025" in actions and "run_all" in actions
    assert "Running test suite" in actions
    assert suite_configs == [aoc_config]
