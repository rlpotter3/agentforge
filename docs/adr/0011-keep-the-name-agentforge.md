# ADR-0011: Keep the name agentforge

- **Status:** Accepted
- **Date:** 2026-12-08

## Context

[ADR-0010](0010-rename-the-project-to-factorywright.md) renamed the project to factorywright
because "agentforge" is one letter away from Salesforce's "Agentforce". The same day, before that
change was merged, the maintainer reconsidered. This is a personal open-source project, far from
Salesforce's market, and the name is not used for a business or anything sold. The Google Cloud
development project also carries it.

## Decision

Keep the name **agentforge** for the repository, the catalog of factories and the Python package.

## Alternatives considered

- **Rename to factorywright:** avoids the similarity. Not worth the change for a project of this
  size.

## Consequences

- People may confuse the project with, or assume a link to, Salesforce's product.
- Not trading under the name lowers the risk but does not remove it. Salesforce could ask for a
  change.
- Look at the name again before selling anything, publishing the package or listing a factory in a
  public directory. Renaming gets harder as people come to depend on it.
