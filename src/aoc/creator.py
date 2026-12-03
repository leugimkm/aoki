import os
from dataclasses import dataclass, field

from prototools.utils import text_align

from .config import BODY, PuzzleConfig, load_config
from .utils import create_file


@dataclass
class FileCreator:
    year: int
    day: int
    data: str
    title: str = ""
    content: str = ""
    cfg: PuzzleConfig = field(init=False)

    def __post_init__(self) -> None:
        self.cfg = load_config(self.year, self.day, self.title)

    @property
    def puzzle_path(self) -> str:
        return self.cfg["puzzle"]

    @property
    def input_path(self) -> str:
        return self.cfg["input"]

    @property
    def readme_path(self) -> str:
        return self.cfg["readme_path"]

    @property
    def readme(self) -> str:
        return self.cfg["puzzle_readme"]

    @property
    def readme_update(self) -> str:
        return self.cfg["readme_update"]

    def create_files(self) -> None:
        if os.path.exists(self.puzzle_path):
            text_align(f"Directory: {self.puzzle_path} already exists!")
            return
        create_file(self.puzzle_path, content=BODY)
        text_align(f"Directory: {self.puzzle_path} has been created!")
        create_file(self.input_path, content=self.data)
        text_align("Puzzle input has been downloaded!")
        create_file(self.readme_path, self.readme_update, mode="a")
        text_align("Readme has been updated!")
        self.update_puzzle_readme()

    def update_puzzle_readme(self) -> None:
        create_file(self.readme, content=self.content, mode="w")
        text_align("Puzzle README has been created/updated!")
