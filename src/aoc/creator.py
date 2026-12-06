from dataclasses import dataclass, field
from pathlib import Path
from textwrap import dedent
from typing import Self

from .config import AocConfig
from .utils import create_file, show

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
    solution_file: Path
    solution_readme: Path
    readme_entry: str
    puzzle_input: Path
    puzzle_readme: Path
    puzzle_tests: Path

    @classmethod
    def for_puzzle(
        cls, config: AocConfig, year: int, day: int, title: str = ""
    ) -> Self:
        return cls(
            solution_file=config.solution_file(year, day),
            solution_readme=config.solution_readme(year),
            readme_entry=(
                f"- [Day {day:02}: {title}]"
                f"({config.get_url(year, day)}) "
                f"([view solution](day_{day:02}.py))\n"
            ),
            puzzle_input=config.input_file(year, day),
            puzzle_readme=config.puzzle_readme(year, day),
            puzzle_tests=config.expected_answers(year),
        )


@dataclass
class FileCreator:
    config: AocConfig
    year: int
    day: int
    data: str
    title: str = ""
    content: str = ""
    paths: CreatorConfig = field(init=False)

    def __post_init__(self) -> None:
        self.paths = CreatorConfig.for_puzzle(
            self.config, self.year, self.day, self.title
        )

    def _create_if_missing(self, path: Path, content: str, label: str) -> None:
        if path.exists():
            show(f"{label} already exists: {path}")
            return
        create_file(path, content=content, mode="w")
        show(f"{label} has been created: {path}")

    def create_files(self) -> None:
        self.puzzle_input()
        self.solution_file()
        self.solution_readme()
        self.puzzle_readme()
        self.puzzle_tests()

    def solution_file(self) -> None:
        self._create_if_missing(self.paths.solution_file, TEMPLATE, "Solution file")

    def puzzle_tests(self) -> None:
        self._create_if_missing(self.paths.puzzle_tests, "", "Puzzle tests file")

    def solution_readme(self) -> None:
        readme = self.paths.solution_readme
        if not readme.exists():
            header = f"# Table of Contents\n\n## {self.year}\n\n"
            create_file(readme, content=header, mode="w")
        existing = readme.read_text(encoding="utf-8")
        marker = f"(day_{self.day:02}.py)"
        lines = existing.splitlines(keepends=True)
        if any(marker in line for line in lines):
            updated = "".join(
                self.paths.readme_entry if marker in line else line for line in lines
            )
            readme.write_text(updated, encoding="utf-8")
        else:
            create_file(readme, content=self.paths.readme_entry, mode="a")
        show("Solution README has been updated!")

    def puzzle_input(self) -> None:
        create_file(self.paths.puzzle_input, content=self.data, mode="w")
        show("Puzzle input file has been downloaded!")

    def puzzle_readme(self) -> None:
        create_file(self.paths.puzzle_readme, content=self.content, mode="w")
        show("Puzzle README has been created/updated!")
