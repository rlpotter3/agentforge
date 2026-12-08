# factorywright

**Status: Day 3 of 30**

factorywright is an open-source agent forge: a place to create, test and govern agents. Agents that
work together are grouped into factories. The first, the
[application factory](plugins/application-factory/README.md), takes an application from idea to
release.
It was formerly called agentforge
([ADR-0010](docs/adr/0010-rename-the-project-to-factorywright.md)).

| Agent | Job | State |
|---|---|---|
| planner | Product brief, design and task list | First draft |
| builder | One task, as a pull request with tests | Planned |
| tester | Review a change against the requirements | Planned |
| deployer | Run and diagnose the release pipeline | Planned |

Each factory ships as a Claude Code plugin. The first application built with this one is
Mainstreet-Digital.

## Project principles

- **Tested:** every feature ships with automated tests.
- **Secure by default:** no secrets in the repository. Configuration comes from the environment.
- **Decisions are documented:** architectural decisions are recorded as ADRs in [`docs/adr/`](docs/adr/).

## Roadmap

The project is being built in public over 30 days, targeting the first application's Google Play
release by mid-January 2027. The agents are built alongside the application, as it needs them.
Decisions are recorded as ADRs.

## Getting started

1. [Install uv](https://docs.astral.sh/uv/getting-started/installation/). On Windows:
   `winget install --id=astral-sh.uv -e`, then open a new terminal.
2. Install Python and the dependencies into a local virtual environment (`.venv/`):

   ```
   uv sync
   ```

3. Run the checks. All four must pass before a change is merged:

   ```
   uv run ruff format --check
   uv run ruff check
   uv run pyright
   uv run pytest
   ```

`uv run ruff format` (without `--check`) fixes formatting.

## Contributing

Contributions are welcome. [CONTRIBUTING.md](CONTRIBUTING.md) explains how to make a change and
what a pull request needs, including tests, handling of secrets and architecture decision records.

## License

[Apache License 2.0](LICENSE)
