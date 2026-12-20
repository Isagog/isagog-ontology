# Isagog Ontologies

Isagog ontologies provide a shared vocabulary for describing entities, events,
information and their relationships. They support knowledge representation,
text analysis and conversational AI.

[Documentation](https://ontology.isagog.com/en/) ·
[Documentazione in italiano](https://ontology.isagog.com/it/) ·
[Explore the ontologies](https://ontology.isagog.com/en/explorer/)

| Ontology | Version | Scope | Download |
| --- | --- | --- | --- |
| **Core** | 7.1 | Foundational concepts for entities, events, agents, information, signs and qualities. | [core.ttl](https://ontology.isagog.com/core.ttl) |
| **Agents** | 4.1 | Speech acts, conversations and the aspects remembered about conversation participants. | [agents.ttl](https://ontology.isagog.com/agents.ttl) |
| **Frames** | 5.3 | Semantic frames, participant roles and the lexical expressions that evoke them. | [frames.ttl](https://ontology.isagog.com/frames.ttl) |

Agents and Frames import Core. The ontologies are written in OWL and include
labels and explanatory text in English and Italian.

## Identifiers

Each ontology has three kinds of IRI, shown here for Core:

| IRI | Example | Resolves to |
| --- | --- | --- |
| Ontology | `https://ontology.isagog.com/core` | Documentation in a browser |
| Term namespace | `https://ontology.isagog.com/core#` | Documentation of the term in the explorer |
| Version | `https://ontology.isagog.com/core/7.1.ttl` | The Turtle document of that release |

`core.ttl`, `agents.ttl` and `frames.ttl` always serve the current release.
Version IRIs never change content: import a version IRI to fix the release you
depend on.

## Repository contents

- `ontologies/<ontology>/<version>.ttl`: the releases of Core, Agents and
  Frames, current and earlier.
- `ontologies/legacy/`: archived sources: top 4.7 (later renamed core),
  agents 1.0, and frame 1.1 and 2.0 (later renamed frames).
- `catalog.json`: for each release, its IRIs, file, imports, SHA-256 checksum,
  status (`current` or `legacy`) and license.
- `python/`: the `isagog-ontologies` package.
- `tests/`: checks of every release against the catalog.

Published versions are immutable: a change, even to documentation, is a new
release. Packaged distributions are listed in
[Releases](https://github.com/Isagog/isagog-ontology/releases); see
[Contributing](CONTRIBUTING.md) to prepare one.

## Python package

`isagog-ontologies` bundles the Turtle documents and the catalog, and resolves
an ontology or version IRI to its local file without network access:

```sh
pip install "isagog-ontologies @ git+https://github.com/Isagog/isagog-ontology.git@ontologies-v3.2.0"
```

```python
from isagog_ontologies import ontology_resource
turtle = ontology_resource("https://ontology.isagog.com/core").read_text()
```

## Citation

To cite the ontologies, use the metadata in [CITATION.cff](CITATION.cff)
(GitHub shows it as *Cite this repository*), or:

> Guido Vetere, Isagog S.r.l. *Isagog Ontologies*, version 3.2.0.
> https://ontology.isagog.com

## License and attribution

The current ontology releases are licensed under
[Creative Commons Attribution-NonCommercial 4.0 International](https://creativecommons.org/licenses/by-nc/4.0/).
Noncommercial reuse is permitted under its attribution and other terms.
For commercial permissions, contact [info@isagog.com](mailto:info@isagog.com).
See [Licensing](LICENSING.md) for the applicable terms and attribution.

Earlier releases retain the licenses supplied with them.

The `isagog-ontologies` Python package in `python/` is available under the
[MIT License](LICENSE).

For enquiries about the ontologies or licensing, contact
[info@isagog.com](mailto:info@isagog.com).
