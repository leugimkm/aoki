import tomllib
from dataclasses import dataclass
from importlib.resources import files
from pathlib import Path
from typing import Any


def default_settings_text() -> str:
    return (
        files("aoc").joinpath("templates", "settings.toml").read_text(encoding="utf-8")
    )


def _load_defaults() -> dict[str, Any]:
    return tomllib.loads(default_settings_text())


@dataclass(frozen=True, slots=True)
class AocConfig:
    workspace: Path
    puzzles_dir: Path
    data_dir: Path
    inputs_dir: Path
    readmes_dir: Path
    samples_dir: Path
    tests_dir: Path
    readme_file: Path
    old_start_year: int
    old_max_day: int
    start_year: int
    max_day: int
    user_agent: str
    rate_limit: float
    retries: int
    timeout: float
    backoff: float

    @property
    def data_subdirs(self) -> tuple[Path, ...]:
        return tuple(
            self.data_dir / subdir
            for subdir in (
                self.inputs_dir,
                self.readmes_dir,
                self.samples_dir,
                self.tests_dir,
            )
        )

    def get_url(self, year: int, day: int) -> str:
        return f"https://adventofcode.com/{year}/day/{day}"

    def input_file(self, year: int, day: int) -> Path:
        return self.data_dir / str(year) / self.inputs_dir / f"{day:02}.in"

    def puzzle_readme(self, year: int, day: int) -> Path:
        return self.data_dir / str(year) / self.readmes_dir / f"{day:02}.md"

    def sample_file(self, year: int, day: int) -> Path:
        return self.data_dir / str(year) / self.samples_dir / f"{day:02}.in"

    def solution_file(self, year: int, day: int) -> Path:
        return self.puzzles_dir / str(year) / f"day_{day:02}.py"

    def solution_readme(self, year: int) -> Path:
        return self.puzzles_dir / str(year) / self.readme_file

    def expected_answers(self, year: int) -> Path:
        return self.data_dir / self.tests_dir / f"{year}.in"

    def max_day_for(self, year: int) -> int:
        return self.max_day if year >= self.start_year else self.old_max_day


def _workspace_path(workspace: Path, value: str) -> Path:
    ws_root = workspace.resolve()
    path = (ws_root / Path(value).expanduser()).resolve()
    if not path.is_relative_to(ws_root):
        raise ValueError(f"Path '{value}' resolves outside the workspace.")
    return path


def _relative_workspace_file(workspace: Path, value: str) -> Path:
    ws_root = workspace.resolve()
    return _workspace_path(ws_root, value).relative_to(ws_root)


def load_config(workspace: Path) -> AocConfig:
    ws = workspace.resolve()
    settings_file = ws / ".aoc" / "settings.toml"
    if not ws.is_dir():
        raise NotADirectoryError(f"Workspace does not exist: {ws}")
    if not settings_file.is_file():
        raise FileNotFoundError(
            f"Configuration not found: {settings_file}. "
            "Run 'aoc init' to initialize a workspace."
        )
    cfg = {k: v.copy() for k, v in _load_defaults().items()}
    custom = tomllib.loads(settings_file.read_text(encoding="utf-8"))
    for section, values in custom.items():
        if section in cfg and isinstance(values, dict):
            cfg[section].update(values)
    defaults, client, files_cfg, cli = (
        cfg["defaults"],
        cfg["client"],
        cfg["files"],
        cfg["cli"],
    )
    return AocConfig(
        workspace=ws,
        puzzles_dir=_workspace_path(ws, defaults["root"]),
        data_dir=_workspace_path(ws, defaults["data"]),
        inputs_dir=Path(defaults["inputs"]),
        readmes_dir=Path(defaults["readmes"]),
        samples_dir=Path(defaults["samples"]),
        tests_dir=Path(defaults["tests"]),
        readme_file=_relative_workspace_file(ws, files_cfg["readme"]),
        old_start_year=cli["old_start_year"],
        old_max_day=cli["old_max_day"],
        start_year=cli["start_year"],
        max_day=cli["max_day"],
        user_agent=client["user_agent"],
        rate_limit=client["rate_limit"],
        retries=client["retries"],
        timeout=client["timeout"],
        backoff=client["backoff"],
    )
