from importlib.resources import files
from pathlib import Path
from typing import Self

from .config import AocConfig, load_config


class Workspace:
    def __init__(self, root: Path | None = None):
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
        self.config_file.parent.mkdir(parents=True, exist_ok=True)
        template = (
            files("aoc")
            .joinpath("templates", "settings.toml")
            .read_text(encoding="utf-8")
        )
        self.config_file.write_text(template, encoding="utf-8")
        config = self.load()
        for path in (
            config.puzzles_dir,
            config.data_dir / config.inputs_dir,
            config.data_dir / config.readmes_dir,
            config.data_dir / config.tests_dir,
        ):
            path.mkdir(parents=True, exist_ok=True)
        self.env_file.touch(exist_ok=True)
        config.sample_file.touch(exist_ok=True)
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
