# Isagog Ontologies

Isagog ontologies provide a shared vocabulary for describing entities, events,
information and their relationships. They support knowledge representation,
text analysis and conversational AI.

[Documentation](https://ontology.isagog.com/en/) ·
[Documentazione in italiano](https://ontology.isagog.com/it/) ·
[Explore the ontologies](https://ontology.isagog.com/en/explorer/)

| Ontology | Scope | Download |
| --- | --- | --- |
| **Core** | Foundational concepts for entities, events, agents, information, signs and qualities. | [core.ttl](https://ontology.isagog.com/core.ttl) |
| **Agents** | Speech acts, conversations and the aspects remembered about conversation participants. | [agents.ttl](https://ontology.isagog.com/agents.ttl) |
| **Frames** | Semantic frames, participant roles and the lexical expressions that evoke them. | [frames.ttl](https://ontology.isagog.com/frames.ttl) |

Agents and Frames extend Core. The ontologies include labels and explanatory
text in English and Italian.

Previous versions are available in the [ontology collection](ontologies/).
Published distributions are listed in [Releases](https://github.com/Isagog/isagog-ontology/releases).

## Python package

`isagog-ontologies` bundles the Turtle documents and the catalog, and resolves
an ontology or version IRI to its local file without network access:

```sh
pip install "isagog-ontologies @ git+https://github.com/Isagog/isagog-ontology.git@ontologies-v3.0.0"
```

```python
from isagog_ontologies import ontology_resource
turtle = ontology_resource("https://ontology.isagog.com/core").read_text()
```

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
