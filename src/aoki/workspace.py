from pathlib import Path
from typing import Self

from .config import AocConfig, default_settings_text, load_config
from .utils import create_file

TOC_START = "<!-- AOC:TOC:START -->"
TOC_END = "<!-- AOC:TOC:END -->"

WORKSPACE_README_TEMPLATE = f"""\
# Advent of Code Solutions

Solutions for [Advent of Code](https://adventofcode.com), an annual programming
event featuring daily challenges throughout December.
The challenges cover a variety of topics, including algorithms, data structures,
mathematics, problem-solving, and programming concepts.

> [!IMPORTANT]
> Keep `data/` private or ignored in Git. It contains personal puzzle inputs,
> sample inputs, expected answers, and copyrighted Advent of Code descriptions.
> Keep `.env` private and never commit your `AOC_COOKIE`.

{TOC_START}
{TOC_END}
"""


def discover_years(config: AocConfig) -> list[int]:
    if not config.puzzles_dir.is_dir():
        return []
    years = [
        int(entry.name)
        for entry in config.puzzles_dir.iterdir()
        if entry.is_dir() and entry.name.isdigit() and len(entry.name) == 4
    ]
    return sorted(years)


def render_toc_section(config: AocConfig) -> str:
    years = discover_years(config)
    if not years:
        lines = [
            "## Table of Contents",
            "",
            "No puzzle years initialized yet. Run `aoki -n` to create your first puzzle.",
        ]
    else:
        rel_puzzles = config.puzzles_dir.relative_to(config.workspace).as_posix()
        lines = [
            "## Table of Contents",
            "",
            "Explore the solutions organized by year:",
            "",
        ]
        for year in years:
            lines.append(f"- [AOC-{year}]({rel_puzzles}/{year}/README.md)")
    body = "\n".join(lines)
    return f"{TOC_START}\n{body}\n{TOC_END}"


def sync_workspace_readme(config: AocConfig) -> None:
    readme_path = config.workspace / config.readme_file
    toc_block = render_toc_section(config)
    if not readme_path.exists():
        initial = WORKSPACE_README_TEMPLATE.replace(
            f"{TOC_START}\n{TOC_END}", toc_block
        )
        create_file(readme_path, content=initial, mode="w")
        return
    current = readme_path.read_text(encoding="utf-8")
    start_idx = current.find(TOC_START)
    end_idx = current.find(TOC_END)
    if start_idx != -1 and end_idx != -1 and end_idx >= start_idx:
        end_pos = end_idx + len(TOC_END)
        updated = current[:start_idx] + toc_block + current[end_pos:]
    else:
        separator = "" if current.endswith("\n") else "\n"
        updated = f"{current}{separator}\n{toc_block}\n"
    readme_path.write_text(updated, encoding="utf-8")


class Workspace:
    def __init__(self, root: Path | None = None) -> None:
        self.root = (root or Path.cwd()).resolve()

    @property
    def config_file(self) -> Path:
        return self.root / ".aoki" / "settings.toml"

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
        create_file(self.env_file, content="", mode="a")
        sync_workspace_readme(config)
        return config

    def load(self) -> AocConfig:
        return load_config(self.root)

    @classmethod
    def discover(cls, root: Path | None = None) -> Self:
        workspace = cls(root)
        if not workspace.initialized:
            raise FileNotFoundError(
                f"No workspace found in {workspace.root}. Run 'aoki init' first."
            )
        return workspace
