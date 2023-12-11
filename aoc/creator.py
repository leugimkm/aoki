import os
from dataclasses import dataclass
from .config import load_config, BODY


@dataclass
class FileCreator:
    year: str
    day: str
    data: str

    def __post_init__(self) -> None:
        self.cfg = load_config(self.year, self.day)
        self.puzzle_path = self.cfg["puzzle"]
        self.input_path = self.cfg["input"]
        self.readme_path = self.cfg["readme_path"]
        self.readme = self.cfg["puzzle_readme"]
        self.readme_update = self.cfg["readme_update"]

    def create_file(self,filename: str, content: str, mode="w") -> None:
        with open(filename, mode, encoding="utf-8") as f:
            f.write(content)

    def create_files(self) -> None:
        if not os.path.exists(self.puzzle_path):
            self._create_files()
        else:
            print(f"Directory: {self.puzzle_path} already exists!")

    def _create_files(self) -> None:
        self.create_file(self.puzzle_path, content=BODY)
        print(f"Directory: {self.puzzle_path} has been created!")
        self.create_file(self.input_path, content=self.data)
        print(f"Puzzle input has been downloaded!")
        self.create_file(self.readme_path, self.readme_update, mode="a")
        print(f"Readme has been updated!")
        self.create_file(self.readme, content="")
        print(f"Puzzle readme has been created!")
