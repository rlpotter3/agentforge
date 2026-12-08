"""Checks that every factory plugin is well formed (ADR-0008, ADR-0009).

These tests read files only. They catch a broken manifest or agent header before someone installs
a factory. They cannot tell whether an agent behaves well; that needs a trial run.
"""

import json
from pathlib import Path
from typing import Any

import pytest

# parents[2] walks up from this file: tests/plugin/ -> tests/ -> the repository root.
ROOT = Path(__file__).parents[2]
FACTORIES = sorted(path for path in (ROOT / "plugins").iterdir() if path.is_dir())
APPLICATION_FACTORY = ROOT / "plugins" / "application-factory"
AGENT_FILES = sorted((ROOT / "plugins").glob("*/agents/*.md"))


def read_json(path: Path) -> dict[str, Any]:
    # json.loads can return any JSON value, so the annotation states what we expect to get.
    data: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
    return data


def read_frontmatter(path: Path) -> dict[str, str]:
    """Return the `key: value` header between the two `---` lines of an agent file.

    The header format is YAML. Ours uses only single-line values, so this avoids adding a YAML
    library just for the tests.
    """
    lines = path.read_text(encoding="utf-8").splitlines()
    assert lines[0] == "---", f"{path.name} must start with a frontmatter block"
    end = lines.index("---", 1)
    pairs = (line.split(":", 1) for line in lines[1:end] if line.strip())
    return {key.strip(): value.strip() for key, value in pairs}


def tools_of(path: Path) -> set[str]:
    return {tool.strip() for tool in read_frontmatter(path)["tools"].split(",")}


def test_catalog_lists_every_factory() -> None:
    marketplace = read_json(ROOT / ".claude-plugin" / "marketplace.json")
    listed = {entry["name"]: (ROOT / entry["source"]).resolve() for entry in marketplace["plugins"]}

    # Comparing the two dictionaries catches a missing entry, a stale one and a wrong path.
    assert listed == {path.name: path.resolve() for path in FACTORIES}


@pytest.mark.parametrize("factory", FACTORIES, ids=lambda path: path.name)
def test_factory_is_named_after_its_folder(factory: Path) -> None:
    assert read_json(factory / ".claude-plugin" / "plugin.json")["name"] == factory.name


def test_application_factory_has_at_least_the_planner() -> None:
    assert (APPLICATION_FACTORY / "agents" / "planner.md").is_file()


# "parametrize" runs the test once per agent file, so a failure names the file at fault.
@pytest.mark.parametrize("path", AGENT_FILES, ids=lambda path: path.stem)
def test_agent_header_is_complete(path: Path) -> None:
    header = read_frontmatter(path)

    assert header["name"] == path.stem
    assert header["description"]
    # Without a tools line an agent inherits every tool, so require the choice to be explicit.
    assert header["tools"]


def test_planner_can_interview_but_cannot_run_commands() -> None:
    tools = tools_of(APPLICATION_FACTORY / "agents" / "planner.md")

    assert "AskUserQuestion" in tools
    assert tools.isdisjoint({"Bash", "PowerShell"})
