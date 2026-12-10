import logging
import os
import sys
from datetime import date
from pathlib import Path
from types import ModuleType

import pytest

from aoki import utils
from aoki.config import AocConfig


def test_lazy_factory() -> None:
    calls = 0

    def factory() -> dict[str, int]:
        nonlocal calls
        calls += 1
        return {"count": calls}

    get_value = utils.lazy_factory(factory)
    first, second = get_value(), get_value()
    assert calls == 1
    assert first is second
    assert first == {"count": 1}


def test_get_console_width(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        utils,
        "get_terminal_size",
        lambda *args, **kwargs: os.terminal_size((120, 40)),
    )
    assert utils.get_console_width() == 120


def test_show_alignments_and_edge_cases(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(utils, "get_console_width", lambda: 20)
    assert utils._show("Test") == f"{'=' * 15} Test"
    assert utils._show("Test", align="right") == f"{'=' * 15} Test"
    assert utils._show("Test", align="left") == f"Test {'=' * 15}"
    monkeypatch.setattr(utils, "get_console_width", lambda: 21)
    assert utils._show("Test", align="center") == f"{'=' * 7} Test {'=' * 8}"
    monkeypatch.setattr(utils, "get_console_width", lambda: 5)
    assert utils._show("Hello Advent of Code") == "Hello Advent of Code"
    with pytest.raises(ValueError, match="invalid alignment"):
        utils._show("Test", align="top")


def test_show_logs_info(
    monkeypatch: pytest.MonkeyPatch, caplog: pytest.LogCaptureFixture
) -> None:
    monkeypatch.setattr(utils, "get_console_width", lambda: 20)
    with caplog.at_level(logging.INFO, logger=utils.logger.name):
        utils.show("Test", align="left")
    assert any(
        record.levelno == logging.INFO and record.message == f"Test {'=' * 15}"
        for record in caplog.records
    )


def test_date_helpers(monkeypatch: pytest.MonkeyPatch) -> None:
    class FixedDate(date):
        @classmethod
        def today(cls) -> "FixedDate":
            return cls(2026, 12, 4)

    monkeypatch.setattr(utils, "date", FixedDate)
    assert utils.get_date() == (2026, 4)
    assert utils.get_year() == 2026
    assert utils.get_day() == 4


def test_get_dirnames(tmp_path: Path) -> None:
    (tmp_path / "2024").mkdir()
    (tmp_path / "2025").mkdir()
    (tmp_path / "notes.txt").write_text("ignore", encoding="utf-8")
    dirs = utils.get_dirnames(tmp_path)
    assert sorted(dirs) == ["2024", "2025"]


def test_get_data_and_get_test(aoc_config: AocConfig) -> None:
    tests_file = aoc_config.expected_answers(2024)
    tests_file.parent.mkdir(parents=True)
    tests_file.write_text("142 | 281\n10 | 20\n", encoding="utf-8")
    assert utils.get_data(tests_file) == ["142 | 281", "10 | 20"]
    assert utils.get_test(2024, aoc_config) == [("142", "281"), ("10", "20")]


def test_create_file_creates_parent_dirs_and_appends(tmp_path: Path) -> None:
    target = tmp_path / "nested" / "dir" / "sample.txt"
    utils.create_file(target, "line 1\n", mode="w")
    utils.create_file(target, "line 2\n", mode="a")
    assert target.read_text(encoding="utf-8") == "line 1\nline 2\n"


def test_get_modules_loads_existing_days_and_skips_missing(
    aoc_config: AocConfig, monkeypatch: pytest.MonkeyPatch
) -> None:
    year_dir = aoc_config.solutions_dir / "2025"
    year_dir.mkdir(parents=True)
    (year_dir / "__init__.py").touch()
    (year_dir / "day_01.py").write_text("VALUE = 10\n", encoding="utf-8")
    (year_dir / "day_03.py").write_text("VALUE = 30\n", encoding="utf-8")
    monkeypatch.setattr(sys, "path", list(sys.path))
    monkeypatch.delitem(sys.modules, "2025", raising=False)
    monkeypatch.delitem(sys.modules, "2025.day_01", raising=False)
    monkeypatch.delitem(sys.modules, "2025.day_03", raising=False)
    loaded: dict[int, ModuleType] = utils.get_modules(2025, 4, aoc_config)
    assert sorted(loaded) == [1, 3]
    assert [loaded[d].VALUE for d in sorted(loaded)] == [10, 30]


HTML_PART_ONE = """
<html>
<body>
<main>
<article class="day-desc">
<h2>--- Day 1: Historian Hysteria ---</h2>
<p>The <em>Chief Historian</em> is always present for the big Christmas sleigh launch.</p>
<pre><code>3   4
4   3
2   5</code></pre>
</article>
</main>
</body>
</html>
"""

HTML_BOTH_PARTS = """
<html>
<body>
<main>
<article class="day-desc">
<h2>--- Day 1: Historian Hysteria ---</h2>
<p>Part one description.</p>
</article>
<article class="day-desc">
<h2 id="part2">--- Part Two ---</h2>
<p>Part two description with <code>inline code</code>.</p>
</article>
</main>
</body>
</html>
"""


def test_parse_puzzle_part_one() -> None:
    title, markdown = utils.parse(HTML_PART_ONE)
    assert title == "Historian Hysteria"
    assert "# Day 1: Historian Hysteria" in markdown
    assert "## Part One" in markdown
    assert "*Chief Historian*" in markdown
    assert "3   4\n4   3\n2   5" in markdown
    assert "---" not in markdown
    assert markdown.endswith("\n")


def test_parse_puzzle_both_parts() -> None:
    title, markdown = utils.parse(HTML_BOTH_PARTS)
    assert title == "Historian Hysteria"
    assert "# Day 1: Historian Hysteria" in markdown
    assert "## Part One" in markdown
    assert "Part one description." in markdown
    assert "\n\n---\n\n" in markdown
    assert "## Part Two" in markdown
    assert "`inline code`" in markdown
    assert markdown.endswith("\n")


@pytest.mark.parametrize(
    ("invalid_html", "expected_title", "expected_md"),
    [
        ("", "", ""),
        ("<html><body><p>Not a puzzle page</p></body></html>", "", ""),
        (
            "<article class='day-desc'><h2>Malformed title</h2></article>",
            "Malformed title",
            "# Malformed title\n\n## Part One\n\n## Malformed title\n",
        ),
    ],
)
def test_parse_puzzle_edge_cases(
    invalid_html: str, expected_title: str, expected_md: str
) -> None:
    title, markdown = utils.parse(invalid_html)
    assert title == expected_title
    assert markdown == expected_md
