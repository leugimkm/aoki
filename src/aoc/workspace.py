from pathlib import Path
from typing import Self

from .config import AocConfig, default_settings_text, load_config
from .utils import create_file


class Workspace:
    def __init__(self, root: Path | None = None) -> None:
        self.root = (root or Path.cwd()).resolve()

    @property
    def config_file(self) -> Path:
        return self.root / ".aoc" / "settings.toml"

    @property
    def env_file(self) -> Path:
        return self.root / ".env"

    @property
    def initialized(self) -> bool:
        return self.config_file.is_file()

    def init(self) -> AocConfig:
        if self.initialized:
            raise FileExistsError(f"Workspace already initialized: {self.root}")
        create_file(self.config_file, content=default_settings_text(), mode="w")
        config = self.load()
        for directory in (config.puzzles_dir, *config.data_subdirs):
            directory.mkdir(parents=True, exist_ok=True)
        for empty_file in (self.env_file, config.sample_file):
            create_file(empty_file, content="", mode="a")
        return config

    def load(self) -> AocConfig:
        return load_config(self.root)

    @classmethod
    def discover(cls, root: Path | None = None) -> Self:
        workspace = cls(root)
        if not workspace.initialized:
            raise FileNotFoundError(
                f"No workspace found in {workspace.root}. Run 'aoc init' first."
            )
        return workspace
