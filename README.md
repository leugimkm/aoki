![maintenance](https://img.shields.io/maintenance/yes/2026)
![License](https://img.shields.io/badge/license-MIT-green)
![uv](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/uv/main/assets/badge/v0.json)

    ▄░░░ ▀▀░░░▄ ▄░░░ ▀▀░░░▄ ▄░░░ ▀▀▀
    ▒▒▒▒ ▄▄▒▒▒▒ ▒▒▒▒   ▒▒▒▒ ▒▒▒▒
    ▓▓▓▓   ▓▓▓▓ ▓▓▓▓   ▓▓▓▓ ▓▓▓▓
    ████   ████ ▀███▄▄▄███▀ ▀███▄▄▄▄

Solutions and automation tooling for [Advent of Code](https://adventofcode.com),
an annual programming event featuring daily challenges throughout December.
The challenges cover a variety of topics, including algorithms, data structures,
mathematics, problem-solving, and programming concepts.

This repository contains solutions organized by year and day, along with a
lightweight CLI (`aoc`) to automate puzzle initialization, download inputs, run
solutions, and verify outputs with automated tests.

## Getting Started

### Requirements

Before getting started, make sure you have:

- **Python** installed (compatible with the version specified in `pyproject.toml`).
- **[uv](https://docs.astral.sh/uv/)** installed.
- An [Advent of Code](https://adventofcode.com) account.
- A valid Advent of Code session cookie for downloading inputs.

### Clone the repository

```sh
git clone https://github.com/leugimkm/aoc.git
cd aoc
```

> [!NOTE]
> The `data/` directory is linked as a private Git submodule containing
> inputs, readmes and expected answers.
>
> For external contributors or personal use, `data/` will be empty upon cloning.
> Once you configure your session cookie, running `uv run aoc -n` will
> automatically generate `data/<year>/inputs/`, `data/<year>/readmes/`,
> `data/tests/<year>.in` (if it does not already exist), and the puzzle files
> under `puzzles/<year>/` for your own account.

### Install dependencies

Install and synchronize the project dependencies:

```sh
uv sync
```

### Initialize the workspace

Initialize the workspace structure (`.aoc/settings.toml`, `.env`, `test.cover`,
`puzzles/`, and `data/` subdirectories):

```sh
uv run aoc init
```

### Generated Workspace Layout

```text
<workspace>/
├── .aoc/
│   └── settings.toml
├── .env
├── test.cover
├── data/
│   ├── 2015/
│   │   ├── inputs/
│   │   │   ├── 01.in
│   │   │   ├── ...
│   │   │   └── 25.in
│   │   └── readmes/
│   │       ├── 01.md
│   │       ├── ...
│   │       └── 25.md
│   ├── ...
│   ├── 2026/
│   │   ├── inputs/
│   │   │   ├── 01.in
│   │   │   ├── ...
│   │   │   └── 12.in
│   │   └── readmes/
│   │       ├── 01.md
│   │       ├── ...
│   │       └── 12.md
│   └── tests/
│       ├── 2015.in
│       ├── ...
│       └── 2026.in
└── puzzles/
    ├── 2015/
    │   ├── day_01.py
    │   ├── ...
    │   ├── day_25.py
    │   └── README.md
    ├── ...
    └── 2026/
        ├── day_01.py
        ├── ...
        ├── day_12.py
        └── README.md
```

> [!NOTE]
>
> The structures above are illustrative. Actual files and directories depend on
> the available puzzles and workspace configuration.
>
> `data/` directory should be linked as a private Git submodule.

### Configure your session cookie

To download your personalized puzzle inputs, you need to configure your
_Advent of Code_ session cookie:

- Log in to **Advent of Code**.
- Open your browser's Developer Tools.
- Navigate to the **Application** (or **Storage**) tab.
- Find **Cookies** and select `https://adventofcode.com`.
- Copy the value of the `session` cookie.

Create a `.env` file in the repository root:

```sh
AOC_COOKIE="...your session cookie"
```

> [!IMPORTANT]
> Keep your session cookie private. Do not commit your `.env` file or share your cookie with anyone.

### Configuration

Workspace paths, client behavior, and CLI bounds are loaded as an immutable
`AocConfig` by `src/aoc/config.py` from `.aoc/settings.toml` (merged with
package defaults).

Default configuration:

```toml
[defaults]
root = "puzzles"
data = "data"
inputs = "inputs"
readmes = "readmes"
tests = "tests"

[files]
test_file = "test.cover"
readme = "README.md"

[cli]
old_start_year = 2015
old_max_day = 25
start_year = 2025
max_day = 12

[client]
user_agent = "github.com/leugimkm/aoc"
rate_limit = 3.0
retries = 3
timeout = 15.0
backoff = 1.0
```

You can customize these values to adapt the directory structure and file names
within the workspace (paths resolving outside the workspace are rejected). Note
that `tests` is resolved relative to data (`data/tests/<year>.in`), solution
modules live under `puzzles/<year>/day_<DD>.py`, and `max_day` applies starting
from `start_year` (`2025` onward).

## Usage

### Initialize a puzzle

Run the main script to initialize puzzle files and directories:

```sh
uv run aoc -n
```

> [!NOTE]
>
> Initializing a puzzle:
>
> - Creates `puzzles/<year>/day_<DD>.py` only if it does not already exist.
> - Creates `data/tests/<year>.in` as an empty file only if it does not already exist, preserving existing expected answers.
> - Writes or updates `data/<year>/inputs/<DD>.in` and `data/<year>/readmes/<DD>.md`.
> - Appends a puzzle entry to `puzzles/<year>/README.md`.

Each generated puzzle module starts with:

```py
def _parse(data):
    return


def part_one(data):
    data = _parse(data)


def part_two(data):
    data = _parse(data)
```

### Run solutions

#### Run using sample data

Add sample input to `test.cover` (configured via `files.test_file` in
`.aoc/settings.toml`) at the workspace root, then execute:

```sh
uv run aoc -t
```

#### Run using downloaded input

Execute the solution with the corresponding input file:

```sh
uv run aoc -r
```

#### Run a specific puzzle

Pass the year and day as arguments:

```sh
uv run aoc 2024 4
```

This executes the solution for December 4th, 2024. You can also combine
`<yyyy> <dd>` with action flags such as `-n`, `-u`, or `-d` when targeting a
specific puzzle.

#### Run automated tests

Expected answers for each year are stored in `data/tests/<year>.in`, with one
line per puzzle using `|` to separate `part_one` and `part_two`:

```text
<part_one_answer> | <part_two_answer>
```

Example:

```text
142 | 281
10 | 20
```

Add your expected answers to `data/tests/<year>.in` and run the verification
suite to validate puzzle solutions;

```sh
uv run aoc -s
```

This allows you to verify both `part_one` and `part_two` across multiple puzzles.

## Command reference

|                  Command | Description                               |
| -----------------------: | :---------------------------------------- |
|        `uv run aoc init` | Initialize workspace and `.aoc` config    |
|          `uv run aoc -n` | Initialize puzzle file and download input |
|          `uv run aoc -u` | Update or regenerate puzzle README file   |
|          `uv run aoc -t` | Run using sample data                     |
|          `uv run aoc -r` | Run using downloaded input                |
|          `uv run aoc -d` | Download puzzle input                     |
|          `uv run aoc -a` | Run all available solutions               |
|          `uv run aoc -s` | Run test suite                            |
| `uv run aoc <yyyy> <dd>` | Run a specific puzzle (year and day)      |

## Project Structure

```text
.
├── .gitignore
├── src/
│   └── aoc/
│       ├── __init__.py
│       ├── __main__.py
│       ├── base.py
│       ├── client.py
│       ├── config.py
│       ├── creator.py
│       ├── models.py
│       ├── solver.py
│       ├── test.py
│       ├── utils.py
│       ├── workflow.py
│       └── workspace.py
├── tests/
│   ├── conftest.py
│   ├── test_base.py
│   ├── test_client.py
│   ├── test_config.py
│   ├── test_creator.py
│   ├── test_main.py
│   ├── test_models.py
│   ├── test_solver.py
│   ├── test_test.py
│   ├── test_utils.py
│   ├── test_workflow.py
│   └── test_workspace.py
├── LICENSE
├── pyproject.toml
├── README.md
└── uv.lock
```

## Table of Contents

Explore the solutions organized by year:

- [AOC-2015](puzzles/2015/README.md)
- [AOC-2016](puzzles/2016/README.md)
- [AOC-2017](puzzles/2017/README.md)
- [AOC-2018](puzzles/2018/README.md)
- [AOC-2019](puzzles/2019/README.md)
- [AOC-2020](puzzles/2020/README.md)
- [AOC-2021](puzzles/2021/README.md)
- [AOC-2022](puzzles/2022/README.md)
- [AOC-2023](puzzles/2023/README.md)
- [AOC-2024](puzzles/2024/README.md)
- [AOC-2025](puzzles/2025/README.md)
- [AOC-2026](puzzles/2026/README.md)

## Contributing

Contributions are welcome! If you have a different solution or a more efficient
approach to any of the puzzles, feel free to contribute.

To submit a contribution:

- Fork this repository.
- Create a branch for your changes.
- Implement your solution or improvement.
- Submit a pull request describing your approach.

## License

This project is licensed under the terms of the [MIT License](LICENSE).
