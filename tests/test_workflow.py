from dataclasses import dataclass, field
from typing import cast

import pytest

from aoki import workflow as workflow_mod
from aoki.client import AocClient
from aoki.config import AocConfig
from aoki.workflow import (
    _build_creator,
    download_input,
    new_puzzle,
    update_readme,
)


@dataclass
class FakeClient:
    html: str | None = "<html><h2>--- Day 1: Historian Hysteria ---</h2></html>"
    puzzle_input: str | None = "100\n200\n"
    calls: list[tuple[str, int, int]] = field(default_factory=list)

    def get_html(self, year: int, day: int) -> str | None:
        self.calls.append(("get_html", year, day))
        return self.html

    def get_input(self, year: int, day: int) -> str | None:
        self.calls.append(("get_input", year, day))
        return self.puzzle_input


@dataclass
class FakeCreator:
    config: AocConfig
    year: int
    day: int
    data: str
    title: str = ""
    content: str = ""
    actions: list[str] = field(default_factory=list)

    def create_files(self) -> None:
        self.actions.append("create_files")

    def puzzle_readme(self) -> None:
        self.actions.append("puzzle_readme")


def _as_client(fake: FakeClient) -> AocClient:
    return cast(AocClient, fake)


def test_build_creator_parses_html_and_passes_fields(
    aoc_config: AocConfig, monkeypatch: pytest.MonkeyPatch
) -> None:
    created: list[FakeCreator] = []

    def fake_file_creator(
        config: AocConfig,
        year: int,
        day: int,
        data: str,
        title: str = "",
        content: str = "",
    ) -> FakeCreator:
        c = FakeCreator(config, year, day, data, title=title, content=content)
        created.append(c)
        return c

    monkeypatch.setattr(workflow_mod, "FileCreator", fake_file_creator)
    monkeypatch.setattr(
        workflow_mod,
        "parse",
        lambda html: ("Historian Hysteria", "# Day 1: Historian Hysteria\n"),
    )
    client = FakeClient(html="<article>...</article>")
    creator = _build_creator(aoc_config, _as_client(client), 2025, 1, data="input_data")
    assert client.calls == [("get_html", 2025, 1)]
    assert len(created) == 1
    assert creator is created[0]
    assert creator.config is aoc_config
    assert creator.year == 2025
    assert creator.day == 1
    assert creator.data == "input_data"
    assert creator.title == "Historian Hysteria"
    assert creator.content == "# Day 1: Historian Hysteria\n"


def test_create_new_puzzle_opens_browser_by_default(
    aoc_config: AocConfig, monkeypatch: pytest.MonkeyPatch
) -> None:
    opened_urls: list[str] = []
    created: list[FakeCreator] = []

    def fake_file_creator(
        config: AocConfig,
        year: int,
        day: int,
        data: str,
        title: str = "",
        content: str = "",
    ) -> FakeCreator:
        c = FakeCreator(config, year, day, data, title=title, content=content)
        created.append(c)
        return c

    monkeypatch.setattr(workflow_mod, "FileCreator", fake_file_creator)
    monkeypatch.setattr(workflow_mod, "parse", lambda html: ("Title", "Body"))
    monkeypatch.setattr(
        workflow_mod.webbrowser, "open_new_tab", lambda url: opened_urls.append(url)
    )
    client = FakeClient(html="<html/>", puzzle_input="line1\n")
    new_puzzle(aoc_config, _as_client(client), 2025, 2)
    assert client.calls == [("get_input", 2025, 2), ("get_html", 2025, 2)]
    assert created[0].data == "line1\n"
    assert created[0].actions == ["create_files"]
    assert opened_urls == [aoc_config.get_url(2025, 2)]


def test_create_new_puzzle_skips_browser_when_disabled_and_handles_none(
    aoc_config: AocConfig, monkeypatch: pytest.MonkeyPatch
) -> None:
    opened_urls: list[str] = []
    created: list[FakeCreator] = []

    def fake_file_creator(
        config: AocConfig,
        year: int,
        day: int,
        data: str,
        title: str = "",
        content: str = "",
    ) -> FakeCreator:
        c = FakeCreator(config, year, day, data, title=title, content=content)
        created.append(c)
        return c

    monkeypatch.setattr(workflow_mod, "FileCreator", fake_file_creator)
    monkeypatch.setattr(workflow_mod, "parse", lambda html: ("", ""))
    monkeypatch.setattr(
        workflow_mod.webbrowser, "open_new_tab", lambda url: opened_urls.append(url)
    )
    client = FakeClient(html=None, puzzle_input=None)
    new_puzzle(aoc_config, _as_client(client), 2025, 3, open_browser=False)
    assert created[0].data == ""
    assert created[0].actions == ["create_files"]
    assert opened_urls == []


def test_update_puzzle_readme_calls_creator_puzzle_readme(
    aoc_config: AocConfig, monkeypatch: pytest.MonkeyPatch
) -> None:
    created: list[FakeCreator] = []

    def fake_file_creator(
        config: AocConfig,
        year: int,
        day: int,
        data: str,
        title: str = "",
        content: str = "",
    ) -> FakeCreator:
        c = FakeCreator(config, year, day, data, title=title, content=content)
        created.append(c)
        return c

    monkeypatch.setattr(workflow_mod, "FileCreator", fake_file_creator)
    monkeypatch.setattr(workflow_mod, "parse", lambda html: ("Day Title", "New MD\n"))
    client = FakeClient(html="<html/>")
    update_readme(aoc_config, _as_client(client), 2025, 4)
    assert client.calls == [("get_html", 2025, 4)]
    assert len(created) == 1
    assert created[0].data == ""
    assert created[0].title == "Day Title"
    assert created[0].content == "New MD\n"
    assert created[0].actions == ["puzzle_readme"]


def test_download_puzzle_input_writes_file(aoc_config: AocConfig) -> None:
    client = FakeClient(puzzle_input="10\n20\n30\n")
    download_input(aoc_config, _as_client(client), 2025, 5)
    target = aoc_config.input_file(2025, 5)
    assert client.calls == [("get_input", 2025, 5)]
    assert target.read_text(encoding="utf-8") == "10\n20\n30\n"


def test_download_puzzle_input_raises_when_none(aoc_config: AocConfig) -> None:
    client = FakeClient(puzzle_input=None)
    with pytest.raises(ValueError, match="Failed to download puzzle input."):
        download_input(aoc_config, _as_client(client), 2025, 5)
