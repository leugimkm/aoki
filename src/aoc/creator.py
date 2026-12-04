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
        self.puzzle_readme()
        self.solution_readme()

    def solution_file(self, msg: str = "Solution file") -> None:
        exits, created = "already exists", "has been created"
        if self.config.solution_file.exists():
            show(f"{msg} {exits}: {self.config.solution_file}", width=width())
            return
        create_file(self.config.solution_file, content=SOLUTION_TEMPLATE)
        show(f"{msg} {created}: {self.config.solution_file}", width=width())

    def puzzle_input(self) -> None:
        create_file(self.config.puzzle_input, content=self.data)
        show("Puzzle input file has been downloaded!", width=width())

    def puzzle_readme(self) -> None:
        create_file(self.config.puzzle_readme, content=self.content, mode="w")
        show("Puzzle README has been created/updated!", width=width())

    def solution_readme(self) -> None:
        create_file(self.config.solution_readme, self.config.readme_entry, mode="a")
        show("Solution README has been updated!", width=width())
