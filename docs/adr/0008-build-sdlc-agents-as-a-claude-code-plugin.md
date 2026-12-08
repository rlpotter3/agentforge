# ADR-0008: Build agentforge as SDLC agents in a Claude Code plugin

- **Status:** Accepted. Plugin name and folder (decisions 2 and 7) changed by [ADR-0009](0009-separate-the-forge-from-its-factories.md)
- **Date:** 2026-12-07

## Context

agentforge is an agent factory: a set of agents that carry an application through the software
development lifecycle. It starts with agents for planning (requirements and design), building
(development), testing and deployment. The first application is Mainstreet-Digital.

The forces are:

- The first Google Play release is targeted for 2027-01-15. A new personal developer account needs
  [12 testers opted in to a closed test for 14 continuous days](https://support.google.com/googleplay/android-developer/answer/14151465)
  before it can apply for production access, so a usable build is needed by 2026-12-18.
- A factory is easier to get right when a real product shows what it needs.
- The maintainer works alone and wants to review each step.
- Agents that read and change a codebase need an agent loop, file and shell tools, permissions and
  context management. Building those is a project of its own.
- Earlier decisions assumed we would write that layer ourselves
  ([ADR-0006](0006-model-provider-interface.md)) and route its model calls through a gateway
  ([ADR-0005](0005-route-model-calls-through-litellm-proxy.md)). Neither has been built.

## Decision

1. **agentforge consists of four agents:** planner, builder, tester and deployer.
2. **Each agent is a Claude Code agent definition**: a Markdown file holding its role, instructions
   and allowed tools. Together they form one Claude Code plugin in `plugins/agentforge/`, listed in
   `.claude-plugin/marketplace.json` so that an application repository can install it.
3. **Agents hand off through files in the application's repository** (product brief, design, task
   list, pull requests), not through conversation history.
4. **A person approves at the gates:** the scope and design, each merge, and each release.
5. **The tester starts with a fresh context** and judges a change against the written requirements,
   not against the builder's account of it.
6. **Releases run as a fixed CI pipeline.** The deployer starts it and diagnoses failures. It does
   not improvise signing steps, and signing keys are never given to an agent.
7. **An agent that must converse with the maintainer runs as the session's main agent**
   (`claude --agent agentforge:planner`), because a subagent cannot ask the user questions.
8. **Build the agents alongside Mainstreet-Digital**, adding factory capability when a step has to
   be repeated.
9. **Not now:** our own agent loop or provider interface, the LiteLLM proxy, Google's Agent
   Development Kit, guardrail frameworks, and Claude through Google Cloud. Each can return through
   a new ADR when an application needs it.

This replaces ADR-0005 and ADR-0006, and the provider interface and fake provider in decisions 2,
3 and 5 of [ADR-0002](0002-access-claude-through-anthropic-api.md). The rest of ADR-0002 stays:
applications call Claude through the Anthropic API, configuration comes from environment variables,
and automated tests make no network calls and need no credentials.

## Alternatives considered

- **Claude Agent SDK:** the same harness as Claude Code, as a Python library. It suits unattended
  orchestration, but means writing and hosting code before the agents' behaviour is settled.
- **Anthropic Managed Agents:** Anthropic hosts the loop and a sandbox. A likely next step if the
  agents need to run unattended. It is in beta and charges for session runtime on top of tokens.
- **Our own loop on the Messages API:** full control and the most to learn, but we would build
  tools, sandboxing and permissions before the first agent did useful work.
- **Google's Agent Development Kit:** it has its own agent and model abstractions, and none of our
  agents needs them yet.
- **Build the factory completely, then the application:** the factory's requirements would be
  guesses, and the release date would not hold.

## Consequences

- The agents can be used on the day they are written, with very little code to maintain.
- agentforge depends on Claude Code, and so does anyone who wants to use it. The role instructions
  are plain text, which limits the cost of moving to another runtime.
- A tool list limits which tools an agent has, not which files it may change. Rules such as "the
  planner writes only under `docs/`" are instructions, backed by human review of the changes.
- Tests can check that agent definitions are well formed, but not that an agent behaves well. That
  needs trial runs against sample inputs, and later `claude plugin eval`.
- The Python package stays a skeleton until something needs code.
  [ADR-0003](0003-use-python-for-the-platform.md) and
  [ADR-0004](0004-python-tooling-and-project-layout.md) still apply to code we write.
- Follow-up work: the builder, tester and deployer agents, and the release pipeline.
- Each application records its own technology choices in its own repository.
