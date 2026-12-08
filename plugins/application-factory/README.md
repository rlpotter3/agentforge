# application-factory

The first factory: agents that take an application from idea to release
([ADR-0008](../../docs/adr/0008-build-sdlc-agents-as-a-claude-code-plugin.md),
[ADR-0009](../../docs/adr/0009-separate-the-forge-from-its-factories.md)).

| Agent | Job | State |
|---|---|---|
| planner | Product brief, design and task list | First draft |
| builder | One task, as a pull request with tests | Not started |
| tester | Review a change against the requirements | Not started |
| deployer | Run and diagnose the release pipeline | Not started |

## Contracts

What each agent reads, writes and may do, in the application's repository. Add a row with each new
agent.

| Agent | Reads | Writes | Limits |
|---|---|---|---|
| planner | `CLAUDE.md`, `README.md`, `docs/` | `docs/product-brief.md`, `docs/design.md`, `docs/adr/`, `docs/tasks.md` | Cannot run commands. Told to write only under `docs/`. |

"Cannot" is enforced by the agent's tool list. "Told to" is an instruction that your review has to
check.

## Try it while you change it

From the application's repository, load the plugin straight from your copy of the forge. Changes to
an agent file take effect the next time you start Claude Code.

```
claude --plugin-dir ..\factorywright\plugins\application-factory --agent application-factory:planner
```

## Install it

```
claude plugin marketplace add rlpotter3/factorywright
claude plugin install application-factory@factorywright
claude --agent application-factory:planner
```

An installed plugin is a copy. Raise `version` in `.claude-plugin/plugin.json` when you change an
agent, then update the installed plugin.

Start the planner as the main agent, as shown. Called as a subagent, it could not ask you questions.
