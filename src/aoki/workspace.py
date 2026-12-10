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

## Getting Started

This workspace is managed using [AoKI](https://github.com/leugimkm/aoki),
a command-line toolkit for automating Advent of Code workflows (distributed
through [PyPI](https://pypi.org/project/aoki/)).

If you haven't initialized your workspace yet, run:

```bash
aoki init
```

Configure your Advent of Code session cookie in `.env`:

```bash
AOC_COOKIE="your-session-cookie"
```

## Usage

Run these commands from the workspace root:

|   Command | Description                                               |
| --------: | :-------------------------------------------------------- |
| `aoki -n` | Create puzzle files, download input, and open puzzle page |
| `aoki -t` | Run solution with sample data                             |
| `aoki -r` | Run solution with downloaded puzzle input                 |
| `aoki -a` | Run all available solutions for the selected year         |
| `aoki -d` | Download puzzle input                                     |
| `aoki -u` | Update or regenerate puzzle README file                   |
| `aoki -s` | Verify solutions against expected answers                 |

You can target a specific puzzle by providing its year and day:

```bash
aoki 2022 1
```

Run `aoki --help` for the complete command reference.

## Workspace Structure

```text
.
├── .aoki/
│   └── settings.toml
├── .env
├── README.md
├── data/
│   ├── <YYYY>/
│   │   ├── inputs/
│   │   ├── readmes/
│   │   └── samples/
│   └── tests/
└── solutions/
    └── <YYYY>/
        ├── day_<DD>.py
        └── README.md
```

## Privacy

> [!IMPORTANT]
> `data/` stores personal inputs, puzzle descriptions, sample inputs, and
> expected answers. Keep `data/` in a private repository, a private Git submodule,
> or exclude it from version control entirely
> (see the Advent of Code [FAQ](https://adventofcode.com/2026/about#faq_copying)).
>
> Keep `.env` private and never commit your `AOC_COOKIE`.

{TOC_START}
{TOC_END}
"""


def discover_years(config: AocConfig) -> list[int]:
    if not config.solutions_dir.is_dir():
        return []
    years = [
        int(entry.name)
        for entry in config.solutions_dir.iterdir()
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
        rel_puzzles = config.solutions_dir.relative_to(config.workspace).as_posix()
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
        for directory in (config.solutions_dir, *config.data_subdirs):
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
