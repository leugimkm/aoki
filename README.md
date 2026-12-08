![maintenance](https://img.shields.io/maintenance/yes/2026)
![License](https://img.shields.io/badge/license-MIT-green)
![uv](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/uv/main/assets/badge/v0.json)

    ▄░░░ ▀▀░░░▄ ▄░░░ ▀▀░░░▄ ░░░░   ░░░░ ▀░░░░▀
    ▒▒▒▒ ▄▄▒▒▒▒ ▒▒▒▒   ▒▒▒▒ ▒▒▒▒ ▄▄▒▒█   ▒▒▒▒
    ▓▓▓▓   ▓▓▓▓ ▓▓▓▓   ▓▓▓▓ ▓▓▓▓   ▓▓▓▌  ▓▓▓▓
    ████   ████ ▀███▄▄▄███▀ ████   ████ ▄████▄

A command-line toolkit for managing [Advent of Code](https://adventofcode.com)
workspaces, downloading personalized puzzle inputs, running solutions, and
verify answers from your terminal.

## Getting Started

### Requirements

- **Python** version compatible with `pyproject.toml`.
- **[uv](https://docs.astral.sh/uv/)** or **pip**.
- An [Advent of Code](https://adventofcode.com) account and session cookie.

### Installation

#### Using uv

Install globally as a CLI tool:

```sh
uv tool install aoki
```

Or add it as a project dependency:

```sh
uv add aoki
```

#### Using pip

```sh
pip install aoki
```

### Initialize the workspace

Create `.aoki/settings.toml`, `.env`, `data/` subdirectories, `puzzles/`, and the
workspace `README.md` (with privacy notes and a dynamic year index):

```sh
uv run aoki init
```

### Generated Workspace Layout

The CLI organizes the workspace into three main areas:

- `.aoki/`: workspace configuration (`settings.toml`).
- `data/`: puzzle inputs, readmes, samples, and expected answers.
- `puzzles/`: solution modules organized by year and day.

```text
<workspace>/
├── .aoki/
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

> [!IMPORTANT]
> `data/` stores personal inputs, puzzle descriptions, samples inputs, and
> expected answers. Keep it separate or ignored in Git to avoid publishing
> personal data or copyrighted puzzle descriptions (see the Advent of Code
> [FAQ](https://adventofcode.com/2026/about#faq_copying)).
>
> If you use a private data submodule, run
> `git submodule update --init --recursive`; otherwise `uv run aoc -n` creates
> the local data structure for your account.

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

Configuration values are loaded from `.aoki/settings.toml` and merged with the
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
uv run aoki -n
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

Place sample puzzle data in `data/<year>/samples/<DD>.in`, then run:

```sh
uv run aoki -t
```

#### Run using downloaded input

Execute a solution using your personalized puzzle input:

```sh
uv run aoki -r
```

#### Run a specific puzzle

Pass the year and day as positional arguments:

```sh
uv run aoki 2022 4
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
uv run aoki -s
```

This allows you to verify both `part_one` and `part_two` across multiple puzzles.

## Command reference

|                   Command | Description                                   |
| ------------------------: | :-------------------------------------------- |
|        `uv run aoki init` | Initialize workspace and configuration        |
|          `uv run aoki -n` | Initialize puzzle file and download its input |
|          `uv run aoki -u` | Update or regenerate puzzle README file       |
|          `uv run aoki -t` | Run solution with sample input                |
|          `uv run aoki -r` | Run solution with downloaded puzzle input     |
|          `uv run aoki -d` | Download puzzle input                         |
|          `uv run aoki -a` | Run all available solutions                   |
|          `uv run aoki -s` | Run the automated verification suite          |
| `uv run aoki <yyyy> <dd>` | Run a specific puzzle (year and day)          |

## Project Structure

```text
.
├── .gitignore
├── src/
│   └── aoki/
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

## Contributing

Contributions are welcome! Whether it's fixing a bug, improving existing
functionality, or proposing a new feature, your help is appreciated.

### Local setup

Clone the repository and synchronize dependencies:

```sh
git clone https://github.com/leugimkm/aoki.git
cd aoki
uv sync
```

### Workflow

- Create a feature branch:

  ```sh
  git checkout -b feature/my-feature
  ```

- Implement your changes, Add or update tests, and update documentation if
  user-facing behavior changes.
- Run the test suite before opening a pull request:

  ```sh
  uv run pytest -v
  ```

- Commit your changes, push your branch, and open a pull request.

### Guidelines

- Scope & clarity: Keep changes focused, simple, and aligned with existing code
  conventions and supported Python versions.
- Tests: Keep tests passing and add coverage for bug fixes or new behavior.
- Big changes: Open an issue first to discuss major architectural or CLI changes.

Thank you for helping improve AOKI!

## License

This project is licensed under the terms of the [MIT License](LICENSE).
