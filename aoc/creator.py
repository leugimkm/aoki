import os
from dataclasses import dataclass

from prototools.utils import text_align

from .config import BODY, load_config
from .utils import create_file


@dataclass
class FileCreator:
    year: str
    day: str
    data: str

    def __post_init__(self) -> None:
        year = int(self.year)
        day = int(self.day)
        self.cfg = load_config(year, day)
        self.puzzle_path = self.cfg["puzzle"]
        self.input_path = self.cfg["input"]
        self.readme_path = self.cfg["readme_path"]
        self.readme = self.cfg["puzzle_readme"]
        self.readme_update = self.cfg["readme_update"]

    def create_files(self) -> None:
        if not os.path.exists(self.puzzle_path):
            self._run()
        else:
            text_align(f"Directory: {self.puzzle_path} already exists!")

    def _run(self) -> None:
        create_file(self.puzzle_path, content=BODY)
        text_align(f"Directory: {self.puzzle_path} has been created!")
        create_file(self.input_path, content=self.data)
        text_align("Puzzle input has been downloaded!")
        create_file(self.readme_path, self.readme_update, mode="a")
        text_align("Readme has been updated!")
        create_file(self.readme, content="")
        text_align("Puzzle readme has been created!")
