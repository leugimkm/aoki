import tomllib
from dataclasses import dataclass
from importlib.resources import files
from pathlib import Path
from typing import Any


def default_settings_text() -> str:
    """Read the default configuration template.

    Loads the packaged ``settings.toml`` template from the ``aoki``
    package resources.

    Returns:
        str: Contents of the default settings file as UTF-8 text.
    """
    return (
        files("aoki").joinpath("templates", "settings.toml").read_text(encoding="utf-8")
    )


def _load_defaults() -> dict[str, Any]:
    """Load the default configuration settings.

    Reads and parses the default TOML configuration template.

    Returns:
        dict[str, Any]: Parsed configuration containing the default
        settings for the application.
    """
    return tomllib.loads(default_settings_text())


@dataclass(frozen=True, slots=True)
class AocConfig:
    """Immutable configuration for the Advent of Code application.

    Stores workspace paths, directory names, Advent of Code event
    settings, and HTTP client configuration.

    The configuration is immutable and uses slots to reduce memory
    overhead and prevent the creation of arbitrary instance attributes.

    Attributes:
        workspace (Path): Root directory of the application workspace.
        solutions_dir (Path): Directory containing puzzle solutions.
        data_dir (Path): Root directory containing puzzle data.
        inputs_dir (Path): Relative directory name for puzzle inputs.
        readmes_dir (Path): Relative directory name for puzzle README files.
        samples_dir (Path): Relative directory name for sample inputs.
        tests_dir (Path): Relative directory name for expected test answers.
        readme_file (Path): README filename used for yearly solution documentation.
        old_start_year (int): First supported year in the legacy Advent of Code range.
        old_max_day (int): Maximum puzzle day for years before ``start_year``.
        start_year (int): First year using the current Advent of Code configuration.
        max_day (int): Maximum puzzle day for the current Advent of Code range.
        user_agent (str): User-Agent header sent with HTTP requests.
        rate_limit (float): Minimum interval between consecutive HTTP requests, in seconds.
        retries (int): Maximum number of HTTP request attempts.
        timeout (float): Maximum duration to wait for an HTTP response, in seconds.
        backoff (float): Base delay used for incremental retry backoff, in seconds.
    """

    workspace: Path
    solutions_dir: Path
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
        """Get the configured data subdirectories.

        Constructs the paths for all data-related directories by
        combining their configured names with the data root directory.

        Returns:
            tuple[Path, ...]: Tuple containing the input, README,
            sample, and test directories under the data directory.
        """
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
        """Build the URL for a specific Advent of Code puzzle.

        Args:
            year (int): Advent of Code event year.
            day (int): Puzzle day.

        Returns:
            str: URL of the requested puzzle page.
        """
        return f"https://adventofcode.com/{year}/day/{day}"

    def input_file(self, year: int, day: int) -> Path:
        """Get the path to a puzzle input file.

        Builds the path using the configured data directory,
        year, input subdirectory, and zero-padded puzzle day.

        Args:
            year (int): Advent of Code event year.
            day (int): Puzzle day.

        Returns:
            Path: Path to the corresponding input file.
        """
        return self.data_dir / str(year) / self.inputs_dir / f"{day:02}.in"

    def puzzle_readme(self, year: int, day: int) -> Path:
        """Get the path to a puzzle README file.

        Builds the path to the Markdown documentation associated
        with a specific puzzle.

        Args:
            year (int): Advent of Code event year.
            day (int): Puzzle day.

        Returns:
            Path: Path to the puzzle README file.
        """
        return self.data_dir / str(year) / self.readmes_dir / f"{day:02}.md"

    def sample_file(self, year: int, day: int) -> Path:
        """Get the path to a puzzle sample input file.

        Builds the path to the sample input associated with
        a specific Advent of Code puzzle.

        Args:
            year (int): Advent of Code event year.
            day (int): Puzzle day.

        Returns:
            Path: Path to the corresponding sample input file.
        """
        return self.data_dir / str(year) / self.samples_dir / f"{day:02}.in"

    def solution_file(self, year: int, day: int) -> Path:
        """Get the path to a puzzle solution file.

        Builds the path to the Python solution module using the
        configured solutions directory, year, and zero-padded day.

        Args:
            year (int): Advent of Code event year.
            day (int): Puzzle day.

        Returns:
            Path: Path to the corresponding Python solution file.
        """
        return self.solutions_dir / str(year) / f"day_{day:02}.py"

    def solution_readme(self, year: int) -> Path:
        """Get the path to a yearly solutions README file.

        Builds the path to the README file associated with
        a specific year's solutions.

        Args:
            year (int): Advent of Code event year.

        Returns:
            Path: Path to the yearly solutions README file.
        """
        return self.solutions_dir / str(year) / self.readme_file

    def expected_answers(self, year: int) -> Path:
        """Get the path to a year's expected answers file.

        Builds the path to the file containing expected test answers
        for the specified Advent of Code year.

        Args:
            year (int): Advent of Code event year.

        Returns:
            Path: Path to the expected answers file.
        """
        return self.data_dir / self.tests_dir / f"{year}.in"

    def max_day_for(self, year: int) -> int:
        """Determine the maximum puzzle day for a given year.

        Selects the maximum puzzle day according to whether the
        specified year belongs to the legacy or current configuration.

        Args:
            year (int): Advent of Code event year.

        Returns:
            int: Maximum puzzle day allowed for the specified year.
        """
        return self.max_day if year >= self.start_year else self.old_max_day


def _workspace_path(workspace: Path, value: str) -> Path:
    """Resolve a configuration path within the workspace.

    Expands user-directory references, resolves the resulting path,
    and ensures that it remains inside the workspace directory.

    Args:
        workspace (Path): Root directory of the application workspace.
        value (str): Relative or absolute path value to resolve.

    Returns:
        Path: Resolved absolute path within the workspace.

    Raises:
        ValueError: If the resolved path points outside the workspace.
    """
    ws_root = workspace.resolve()
    path = (ws_root / Path(value).expanduser()).resolve()
    if not path.is_relative_to(ws_root):
        raise ValueError(f"Path '{value}' resolves outside the workspace.")
    return path


def _relative_workspace_file(workspace: Path, value: str) -> Path:
    """Resolve a workspace file and return its relative path.

    Resolves the specified path within the workspace and converts
    it into a path relative to the workspace root.

    Args:
        workspace (Path): Root directory of the application workspace.
        value (str): Relative or absolute path value to resolve.

    Returns:
        Path: Resolved path relative to the workspace root.

    Raises:
        ValueError: If the resolved path points outside the workspace.
    """
    ws_root = workspace.resolve()
    return _workspace_path(ws_root, value).relative_to(ws_root)


def load_config(workspace: Path) -> AocConfig:
    """Load and validate the application configuration.

    Loads the default configuration and optionally merges custom
    settings from ``.aoki/settings.toml`` in the workspace.

    Custom settings override their corresponding default values.
    The resulting configuration is converted into an immutable
    ``AocConfig`` instance.

    Directory paths are resolved relative to the workspace, and
    workspace existence is validated before loading the settings.

    Args:
        workspace (Path): Root directory of the application workspace.

    Returns:
        AocConfig: Fully initialized application configuration.

    Raises:
        NotADirectoryError: If the specified workspace does not exist
            or is not a directory.
        tomllib.TOMLDecodeError: If a configuration TOML file contains
            invalid syntax.
        ValueError: If a configured path resolves outside the workspace.
        KeyError: If a required configuration section or setting is missing.
    """
    ws = workspace.resolve()
    if not ws.is_dir():
        raise NotADirectoryError(f"Workspace does not exist: {ws}")
    cfg = {k: v.copy() for k, v in _load_defaults().items()}
    settings_file = ws / ".aoki" / "settings.toml"
    if settings_file.is_file():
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
        solutions_dir=_workspace_path(ws, defaults["solutions"]),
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
