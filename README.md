![maintenance](https://img.shields.io/maintenance/yes/2026)
![License](https://img.shields.io/badge/license-MIT-green)
![uv](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/uv/main/assets/badge/v0.json)

    ▄░░░ ▀▀░░░▄ ▄░░░ ▀▀░░░▄ ▄░░░ ▀▀▀
    ▒▒▒▒ ▄▄▒▒▒▒ ▒▒▒▒   ▒▒▒▒ ▒▒▒▒
    ▓▓▓▓   ▓▓▓▓ ▓▓▓▓   ▓▓▓▓ ▓▓▓▓
    ████   ████ ▀███▄▄▄███▀ ▀███▄▄▄▄

Automation tooling for [Advent of Code](https://adventofcode.com), an annual
programming event featuring daily challenges throughout December.
The challenges cover a variety of topics, including algorithms, data structures,
mathematics, problem-solving, and programming concepts.

This repository provides a CLI (`aoc`) to initialize workspaces and puzzles,
download puzzle inputs, run solutions, and verify answers.

## Getting Started

### Requirements

Before getting started, make sure you have:

- **Python** installed (compatible with the version specified in `pyproject.toml`).
- **[uv](https://docs.astral.sh/uv/)** installed.
- An [Advent of Code](https://adventofcode.com) account and session cookie.

### Clone and synchronize

```sh
git clone https://github.com/leugimkm/aoc.git
cd aoc
uv sync
```

> [!IMPORTANT]
> `data/` stores personal inputs, puzzle descriptions, samples inputs, and
> expected answers. It is kept separate (as a private Git submodule) to avoid
> publishing personal data or copyrighted puzzle text (see the Advent of Code
> [FAQ](https://adventofcode.com/2026/about#faq_copying)).
>
> If you have access, run `git submodule update --init --recursive`; otherwise
> `uv run aoc -n` creates the local data structure for your account.

### Initialize the workspace

Create `.aoc/settings.toml`, `.env`, `data/` subdirectories, `puzzles/`, and the
workspace `README.md` (with privacy notes and a dynamic year index):

```sh
uv run aoc init
```

### Generated Workspace Layout

The CLI organizes the workspace into three main areas:

- `.aoc/`: workspace configuration (`settings.toml`).
- `data/`: puzzle inputs, readmes, samples, and expected answers.
- `puzzles/`: solution modules organized by year and day.

```text
<workspace>/
├── .aoc/
│   └── settings.toml
├── .env
├── README.md
├── data/
│   ├── <YYYY>/
│   │   ├── inputs/
│   │   │   ├── <DD>.in
│   │   │   └── ...
│   │   ├── readmes/
│   │   │   ├── <DD>.md
│   │   │   └── ...
│   │   └── samples/
│   │       ├── <DD>.in
│   │       └── ...
│   ├── ...
│   └── tests/
│       ├── <YYYY>.in
│       └── ...
└── puzzles/
    ├── <YYYY>/
    │   ├── day_<DD>.py
    │   ├── ...
    │   └── README.md
    └── ...
```

> [!NOTE]
> Actual files and directories depend on the initialized puzzles and configuration.

### Configure your session cookie

- Log in to **Advent of Code** and open browser Developer Tools.
- Under **Application** (or **Storage**), open **Cookies** for `https://adventofcode.com`.
- Copy the `session` cookie value and add it to `.env` in the workspace root:

  ```sh
  AOC_COOKIE="...your session cookie"
  ```

> [!IMPORTANT]
> Keep `.env` private and never commit your session cookie.

### Configuration

Configuration values are loaded from `.aoc/settings.toml` and merged with the
package defaults. Paths resolving outside the workspace are rejected.

```toml
[defaults]
root = "puzzles"
data = "data"
inputs = "inputs"
readmes = "readmes"
samples = "samples"
tests = "tests"

[files]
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

- `defaults.samples` (`samples`) resolves per puzzle as `data/<year>/samples/<day>.in`
  for sample runs (`-t`).
- `defaults.tests` (`tests`) resolves as `data/tests/<year>.in` for expected
  answers (`-s`).
- `cli.max_day` (`12`) applies from `start_year` (`2025`) onward; earlier years
  use `old_max_day` (`25`).

## Usage

### Initialize a puzzle

```sh
uv run aoc -n
```

- Creates `puzzles/<year>/day_<DD>.py`, `data/<year>/samples/<DD>.in` and
  `data/tests/<year>.in` only if missing.
- Writes or updates `data/<year>/inputs/<DD>.in` and `data/<year>/readmes/<DD>.md`.
- Adds or updates the entry in `puzzles/<year>/README.md` and syncs the
  workspace `README.md` index.

Generated solution template:

```py
def _parse(data):
    return


def part_one(data):
    data = _parse(data)


def part_two(data):
    data = _parse(data)
```

### Run solutions

#### Run using sample input

Place sample puzzle data in `data/<year>/samples<DD>.in`, then run:

```sh
uv run aoc -t
```

#### Run using downloaded input

Execute a solution using your personalized puzzle input:

```sh
uv run aoc -r
```

#### Run a specific puzzle

Pass the year and day as positional arguments:

```sh
uv run aoc 2022 4
```

This executes the solution for December 4th, 2022. You can also combine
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

|                  Command | Description                                   |
| -----------------------: | :-------------------------------------------- |
|        `uv run aoc init` | Initialize workspace and configuration        |
|          `uv run aoc -n` | Initialize puzzle file and download its input |
|          `uv run aoc -u` | Update or regenerate puzzle README file       |
|          `uv run aoc -t` | Run solution with sample input                |
|          `uv run aoc -r` | Run solution with downloaded puzzle input     |
|          `uv run aoc -d` | Download puzzle input                         |
|          `uv run aoc -a` | Run all available solutions                   |
|          `uv run aoc -s` | Run the automated verification suite          |
| `uv run aoc <yyyy> <dd>` | Run a specific puzzle (year and day)          |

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
