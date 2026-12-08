# ADR-0010: Rename the project to factorywright

- **Status:** Superseded by [ADR-0011](0011-keep-the-name-agentforge.md)
- **Date:** 2026-12-08

## Context

The project was called agentforge. That is one letter away from Salesforce's "Agentforce", an agent
product whose name is
[filed as a US trademark](https://trademarks.justia.com/987/10/agentforce-98710682.html), including
for software. The project is public and would be mistaken for, or associated with, that product.
Little depends on the name yet: there are no releases and nobody has installed a factory.

## Decision

The project is **factorywright**: a "wright" is a maker, as in shipwright, and the forge makes
factories. The name applies to the repository, the catalog of factories and the Python package.

On 2026-12-08 we found no use of the name in GitHub repository names, PyPI, npm, a web search or the
[US trademark search](https://tmsearch.uspto.gov). We did not check other countries, state
registrations, unregistered business use or web domains.

## Alternatives considered

- **Keep agentforge:** no work, but the confusion grows with every post and user.
- **factorysmith:** keeps the forge image, but "Factory Smith" is a live US trademark in another
  class.
- **makerwright:** unused, but says less about what the project does.

## Consequences

- The catalog is added with `claude plugin marketplace add rlpotter3/factorywright` and the factory
  installed as `application-factory@factorywright`.
- GitHub redirects the old repository address, as long as no new repository takes the old name.
- Earlier decision records and build logs keep the old name, as a record of the time.
- The Google Cloud development project keeps its original ID, which cannot be changed.
- A close existing mark, FACTORYWORKS, covers factory software. Search properly before selling
  anything under this name.
