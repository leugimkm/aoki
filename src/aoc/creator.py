from dataclasses import dataclass, field
from pathlib import Path

from .config import (
    DATA_DIR,
    PUZZLES_DIR,
    README_ENTRY,
    README_FILE,
    READMES_DIR,
    TEMPLATE,
    TESTS_DIR,
    get_url,
    input_file,
)
from .utils import create_file, show


@dataclass(frozen=True, slots=True)
class CreatorConfig:
    solution_file: Path
    solution_readme: Path
    readme_entry: str
    puzzle_input: Path
    puzzle_readme: Path
    puzzle_tests: Path

    @classmethod
    def for_puzzle(cls, year: int, day: int, title: str = "") -> "CreatorConfig":
        year_ = str(year)
        return cls(
            solution_file=PUZZLES_DIR / year_ / f"day_{day:02}.py",
            solution_readme=PUZZLES_DIR / year_ / README_FILE,
            readme_entry=README_ENTRY.format(
                day=day, title=title, link=get_url(year, day)
            ),
            puzzle_input=input_file(year, day),
            puzzle_readme=DATA_DIR / year_ / READMES_DIR / f"{day:02}.md",
            puzzle_tests=DATA_DIR / TESTS_DIR / f"{year}.in",
        )


@dataclass
class FileCreator:
    year: int
    day: int
    data: str
    title: str = ""
    content: str = ""
    config: CreatorConfig = field(init=False)

    def __post_init__(self) -> None:
        self.config = CreatorConfig.for_puzzle(self.year, self.day, self.title)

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
        self._create_if_missing(self.config.solution_file, TEMPLATE, "Solution file")

    def puzzle_tests(self) -> None:
        self._create_if_missing(self.config.puzzle_tests, "", "Puzzle tests file")

    def solution_readme(self) -> None:
        readme = self.config.solution_readme
        if not readme.exists():
            header = f"# Table of Contents\n\n## {self.year}\n\n"
            create_file(readme, content=header, mode="w")
        create_file(readme, content=self.config.readme_entry, mode="a")
        show("Solution README has been updated!")

    def puzzle_input(self) -> None:
        create_file(self.config.puzzle_input, content=self.data)
        show("Puzzle input file has been downloaded!")

    def puzzle_readme(self) -> None:
        create_file(self.config.puzzle_readme, content=self.content, mode="w")
        show("Puzzle README has been created/updated!")
