# agentforge plugin

Agents that take an application from idea to release
([ADR-0008](../../docs/adr/0008-build-sdlc-agents-as-a-claude-code-plugin.md)).

| Agent | Job | State |
|---|---|---|
| planner | Product brief, design and task list | First draft |
| builder | One task, as a pull request with tests | Not started |
| tester | Review a change against the requirements | Not started |
| deployer | Run and diagnose the release pipeline | Not started |

## Try it while you change it

From the application's repository, load the plugin straight from your copy of agentforge. Changes
to an agent file take effect the next time you start Claude Code.

```
claude --plugin-dir ..\agentforge\plugins\agentforge --agent agentforge:planner
```

## Install it

```
claude plugin marketplace add rlpotter3/agentforge
claude plugin install agentforge@agentforge
claude --agent agentforge:planner
```

An installed plugin is a copy. Raise `version` in `.claude-plugin/plugin.json` when you change an
agent, then update the installed plugin.

Start the planner as the main agent, as shown. Called as a subagent, it could not ask you questions.
