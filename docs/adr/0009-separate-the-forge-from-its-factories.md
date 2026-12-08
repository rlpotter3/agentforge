# ADR-0009: Separate the forge from its factories

- **Status:** Accepted
- **Date:** 2026-12-08

## Context

[ADR-0008](0008-build-sdlc-agents-as-a-claude-code-plugin.md) put four agents in one plugin that
carries the project's name. That merges two things:

- the **forge**, which creates and manages agents, and
- a **factory**, a set of agents that work together to produce something. The first one produces
  applications, and later factories may produce other things.

Building an agent runtime or platform is not the aim, because mature ones exist. For application
development in particular, [Spec Kit](https://github.com/github/spec-kit) and
[BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) already cover much of what our first
factory does. What this project can add is a way to specify, test and govern agents, shown on an
application that really ships.

The first release is still targeted for 2027-01-15.

## Decision

1. **This repository is the forge.** It holds the catalog of factories
   (`.claude-plugin/marketplace.json`) and, in time, the rules every factory follows.
2. **A factory is one Claude Code plugin** in `plugins/<factory>/`.
3. **The first factory is `application-factory`:** the planner, builder, tester and deployer. Each
   application it produces has its own repository.
4. **No forge tooling before the first application is released.** Templates and an agent that
   drafts new agents wait until there are working agents to learn from.
5. **Until then, collect what the forge will need:** for each agent, what it reads, writes and may
   do, and, in [`docs/agent-notes.md`](../agent-notes.md), each mistake an agent makes.

This changes the plugin's name and folder in decisions 2 and 7 of ADR-0008: the planner is now run
with `claude --agent application-factory:planner`. The rest of ADR-0008 stands.

## Alternatives considered

- **Keep one plugin named after the project:** simplest today, but a second factory would force the
  split after others had installed the plugin.
- **One repository per factory:** clean separation, but more to maintain for one person with one
  factory.
- **Build the forge first:** one factory is too little to generalise from, and the release date
  would not hold.
- **Use Spec Kit or BMAD-METHOD as the application factory:** both are established. Switching before
  the release costs learning time, and designing the agents is part of the aim. Compare again after
  the release.

## Consequences

- A second factory is a new folder and one catalog entry.
- Users install a factory, not the whole forge.
- The application factory is not novel by itself. The project has to earn its value through how
  agents are tested and governed.
- The project's name is close to Salesforce's "Agentforce". Renaming is a separate decision.
