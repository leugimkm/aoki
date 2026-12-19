from dataclasses import dataclass, field
from pathlib import Path
from textwrap import dedent
from typing import Self

from .config import AocConfig
from .utils import create_file, show
from .workspace import sync_workspace_readme

TEMPLATE = dedent("""\
def _parse(data):
    return


def part_one(data):
    data = _parse(data)


def part_two(data):
    data = _parse(data)
""")


@dataclass(frozen=True, slots=True)
class CreatorConfig:
    """Immutable configuration for creating Advent of Code puzzle files.

    Stores the paths and metadata required to create solution files,
    puzzle inputs, documentation, samples, and expected test answers.

    Attributes:
        solution_file (Path): Path to the puzzle solution Python file.
        solution_readme (Path): Path to the yearly solutions README file.
        readme_entry (str): Markdown entry for the yearly solutions README.
        puzzle_input (Path): Path to the puzzle input file.
        puzzle_readme (Path): Path to the puzzle README file.
        puzzle_sample (Path): Path to the puzzle sample input file.
        puzzle_tests (Path): Path to the expected answers file.
    """

    solution_file: Path
    solution_readme: Path
    readme_entry: str
    puzzle_input: Path
    puzzle_readme: Path
    puzzle_sample: Path
    puzzle_tests: Path

    @classmethod
    def for_puzzle(
        cls, config: AocConfig, year: int, day: int, title: str = ""
    ) -> Self:
        """Build the file creation configuration for a specific puzzle.

        Resolves all required file paths using the application
        configuration and generates the corresponding README entry.

        Args:
            config (AocConfig): Advent of Code application configuration.
            year (int): Advent of Code event year.
            day (int): Puzzle day.
            title (str): Optional title of the puzzle.

        Returns:
            Self: Creator configuration containing the resolved file
            paths and generated README entry.
        """
        solution_file = config.solution_file(year, day)
        return cls(
            solution_file=solution_file,
            solution_readme=config.solution_readme(year),
            readme_entry=(
                f"- [Day {day:02}: {title}]"
                f"({config.get_url(year, day)}) "
                f"([view solution]({solution_file.name}))\n"
            ),
            puzzle_input=config.input_file(year, day),
            puzzle_readme=config.puzzle_readme(year, day),
            puzzle_sample=config.sample_file(year, day),
            puzzle_tests=config.expected_answers(year),
        )


@dataclass
class FileCreator:
    """Create and update files associated with an Advent of Code puzzle.

    Manages the creation and updating of puzzle inputs, solution files,
    README documentation, sample inputs, and expected test answers.

    Existing solution, sample, and test files are preserved, while
    puzzle inputs and README files are created or overwritten.

    Attributes:
        config (AocConfig): Advent of Code application configuration.
        year (int): Advent of Code event year.
        day (int): Puzzle day.
        data (str): Content of the puzzle input file.
        title (str): Optional title of the puzzle.
        content (str): Content of the puzzle README file.
        paths (CreatorConfig): Resolved paths and metadata for the puzzle.
    """

    config: AocConfig
    year: int
    day: int
    data: str
    title: str = ""
    content: str = ""
    paths: CreatorConfig = field(init=False)

    def __post_init__(self) -> None:
        """Initialize the file paths for the requested puzzle.

        Builds the creator configuration using the application
        settings, puzzle year, day, and title.
        """
        self.paths = CreatorConfig.for_puzzle(
            self.config, self.year, self.day, self.title
        )

    def _create_if_missing(self, path: Path, content: str, label: str) -> None:
        """Create a file only if it does not already exist.

        Preserves existing files without modifying their contents.
        Creates missing files using the specified content.

        Args:
            path (Path): Destination file path.
            content (str): Content to write when creating the file.
            label (str): Human-readable file description for status messages.
        """
        if path.exists():
            show(f"{label} already exists: {path}")
            return
        create_file(path, content=content, mode="w")
        show(f"{label} has been created: {path}")

    def _write_file(self, path: Path, content: str, label: str) -> None:
        """Create or overwrite a file with the specified content.

        Determines whether the destination file already exists and
        displays the corresponding creation or update message.

        Args:
            path (Path): Destination file path.
            content (str): Content to write to the file.
            label (str): Human-readable file description for status messages.
        """
        existed = path.exists()
        create_file(path, content=content, mode="w")
        action = "updated" if existed else "created"
        show(f"{label} has been {action}: {path}")

    def create_files(self) -> None:
        """Create or update all files associated with the puzzle.

        Processes the puzzle input, solution file, yearly solutions
        README, puzzle README, sample input, and expected answers file.

        Existing solution, sample, and test files are preserved.
        """
        self.puzzle_input()
        self.solution_file()
        self.solution_readme()
        self.puzzle_readme()
        self.puzzle_sample()
        self.puzzle_tests()

    def solution_file(self) -> None:
        """Create the puzzle solution file if it does not exist.

        Initializes the solution file with the default Python template.
        Existing solution files are preserved without modification.
        """
        self._create_if_missing(self.paths.solution_file, TEMPLATE, "Solution file")

    def puzzle_sample(self) -> None:
        """Create an empty puzzle sample file if it does not exist.

        Preserves the contents of an existing sample input file.
        """
        self._create_if_missing(self.paths.puzzle_sample, "", "Puzzle sample file")

    def puzzle_tests(self) -> None:
        """Create an empty expected answers file if it does not exist.

        Preserves the contents of an existing expected answers file.
        """
        self._create_if_missing(self.paths.puzzle_tests, "", "Puzzle tests file")

    def puzzle_input(self) -> None:
        """Create or update the puzzle input file.

        Writes the downloaded puzzle input data to the configured
        destination, overwriting any existing contents.
        """
        self._write_file(self.paths.puzzle_input, self.data, "Puzzle input file")

    def puzzle_readme(self) -> None:
        """Create or update the puzzle README file.

        Writes the provided Markdown content to the configured
        puzzle documentation file, overwriting any existing contents.
        """
        self._write_file(self.paths.puzzle_readme, self.content, "Puzzle README file")

    def solution_readme(self) -> None:
        """Update the yearly solutions README with the puzzle entry.

        Creates the README with an initial table of contents if it
        does not exist.

        Replaces an existing entry referencing the puzzle solution
        file or appends a new entry when no matching entry is found.

        Synchronizes the workspace README after updating the yearly
        solutions documentation.
        """
        readme = self.paths.solution_readme
        if not readme.exists():
            header = f"# Table of Contents\n\n## {self.year}\n\n"
            create_file(readme, content=header, mode="w")
        marker = f"({self.paths.solution_file.name})"
        replaced = False
        updated_lines: list[str] = []
        for line in readme.read_text(encoding="utf-8").splitlines(keepends=True):
            if marker in line:
                updated_lines.append(self.paths.readme_entry)
                replaced = True
            else:
                updated_lines.append(line)
        if replaced:
            readme.write_text("".join(updated_lines), encoding="utf-8")
        else:
            create_file(readme, content=self.paths.readme_entry, mode="a")
        sync_workspace_readme(self.config)
        show("Solution README has been updated!")
