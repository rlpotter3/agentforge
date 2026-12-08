# Build log: Day 3 of 30

**Date:** 2026-12-07

## Summary

I retried Claude on Google Cloud, stepped back from the platform plan and changed direction:
agentforge is now a factory of agents for the software development lifecycle, built alongside its
first application, Mainstreet-Digital. I did the work with Claude Code.

## What I did

### Model access

- Retested Claude on Vertex AI. It failed again with HTTP 429.
- Tried the Anthropic-managed Claude service on Google Cloud. It also failed with HTTP 429: the
  project's request quota is zero.

### Direction

- Decided to stop pursuing Claude through Google Cloud for now and keep using the Anthropic API.
- Recorded [ADR-0008](../adr/0008-build-sdlc-agents-as-a-claude-code-plugin.md): four agents
  (planner, builder, tester, deployer) in a Claude Code plugin. It supersedes the LiteLLM proxy and
  provider interface decisions.
- Moved the Google Play release target to 2027-01-15.

### Build

- Drafted the planner agent and tests for the plugin files. The tests and CI passed, and a short
  trial run started correctly. The agent's design and task list stages are untried.
- Opened pull request #7.

### Planning

- Rebuilt the daily plan around the new approach and the 14-day closed test that Google Play
  requires.

## Challenges

- **Claude on Google Cloud cost an afternoon.** Neither route worked, and the console did not match
  the instructions I was following.
- **The plan chose tools before the product.** Several parts were scheduled before there was a
  product brief to justify them.
- **The closed test sets the schedule.** At least 12 testers need to be opted in by 2026-12-18.

## Added 2026-12-08, before merging

- Separated the forge from its factories
  ([ADR-0009](../adr/0009-separate-the-forge-from-its-factories.md)): agentforge is the forge, and
  the four agents are its first factory, `application-factory`.
- Renamed the project to factorywright, because of Salesforce's "Agentforce"
  ([ADR-0010](../adr/0010-rename-the-project-to-factorywright.md)), then decided to keep agentforge
  ([ADR-0011](../adr/0011-keep-the-name-agentforge.md)).

## Open items

- Check the Play Console account type and identity verification.
- Find testers.
- Write the product brief with the planner.

## Next

The product brief, then the design and task list.
