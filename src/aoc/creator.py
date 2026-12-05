from dataclasses import dataclass, field

from prototools.utils import text_align as show

from .config import SOLUTION_TEMPLATE, PuzzleConfig, get_puzzle_config
from .utils import create_file
from .utils import get_console_width as width


@dataclass
class FileCreator:
    year: int
    day: int
    data: str
    title: str = ""
    content: str = ""
    config: PuzzleConfig = field(init=False)

    def __post_init__(self) -> None:
        self.config = get_puzzle_config(self.year, self.day, self.title)

    def create_files(self) -> None:
        self.puzzle_input()
        self.solution_file()
        self.solution_readme()
        self.puzzle_readme()
        self.puzzle_tests()

    def solution_file(self, msg: str = "Solution file") -> None:
        exists, created = "already exists", "has been created"
        if self.config.solution_file.exists():
            show(f"{msg} {exists}: {self.config.solution_file}", width=width())
            return
        create_file(self.config.solution_file, content=SOLUTION_TEMPLATE)
        show(f"{msg} {created}: {self.config.solution_file}", width=width())

    def solution_readme(self) -> None:
        readme = self.config.solution_readme
        if not readme.exists():
            header = f"# Table of Contents\n\n## {self.year}\n\n"
            create_file(readme, content=header, mode="w")
        create_file(readme, content=self.config.readme_entry, mode="a")
        show("Solution README has been updated!", width=width())

    def puzzle_input(self) -> None:
        create_file(self.config.puzzle_input, content=self.data)
        show("Puzzle input file has been downloaded!", width=width())

    def puzzle_readme(self) -> None:
        create_file(self.config.puzzle_readme, content=self.content, mode="w")
        show("Puzzle README has been created/updated!", width=width())

    def puzzle_tests(self, msg: str = "Puzzle tests file") -> None:
        exists, created = "already exists", "has been created"
        if self.config.puzzle_tests.exists():
            show(f"{msg} {exists}: {self.config.puzzle_tests}", width=width())
            return
        create_file(self.config.puzzle_tests, content="", mode="w")
        show(f"{msg} {created}: {self.config.puzzle_tests}", width=width())
