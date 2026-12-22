# Isagog Ontologies

Isagog ontologies provide a shared vocabulary for describing entities, events,
information and their relationships. They support knowledge representation,
text analysis and conversational AI.

[Documentation](https://ontology.isagog.com/en/) ·
[Documentazione in italiano](https://ontology.isagog.com/it/) ·
[Explore the ontologies](https://ontology.isagog.com/en/explorer/)

| Ontology | Version | Scope | Download |
| --- | --- | --- | --- |
| **Core** | 8.0 | Foundational concepts for entities, events, agents, information, signs and qualities. | [core.ttl](https://ontology.isagog.com/core.ttl) |
| **Agents** | 4.2 | Speech acts, conversations and the aspects remembered about conversation participants. | [agents.ttl](https://ontology.isagog.com/agents.ttl) |
| **Frames** | 6.0 | Semantic frames, participant roles and the lexical expressions that evoke them. | [frames.ttl](https://ontology.isagog.com/frames.ttl) |

Agents and Frames import Core. The ontologies are written in OWL and include
labels and explanatory text in English and Italian.

## Migrating to Core 8.0 and Frames 6.0

Core groups concepts, relations and attributes under `core:Predicate`.
They are classes, object properties and datatype properties respectively.
`core:Relationship` and `core:Quality` retain their previous meanings.

Declare each frame with `a frames:Frame`, replacing `rdfs:subClassOf frames:Frame`.
Keep subclass links between specific frames. Replace each role class and
its `frames:binds` link with the property itself, typed as `frames:Role`.
Use that property in `frames:has_role` and `frames:profiles`. For role
specialisation use `rdfs:subPropertyOf`.

```turtle
@prefix ex: <https://example.org/> .
@prefix frames: <https://ontology.isagog.com/frames#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

ex:CommercialTransaction a frames:Frame ;
    frames:has_role ex:seller .
ex:seller a frames:Role ;
    rdfs:domain ex:CommercialTransaction .
ex:transaction a ex:CommercialTransaction ;
    ex:seller ex:Mario .
```

Every frame is a subclass of `core:Occurrent`. Every role has
`core:Occurrent` as a domain. Both conditions are necessary only.

The import closure uses OWL 2 Full, including for Agents 4.2. The following
query generates schema triples for explicitly declared frames and roles.
Merge them into the runtime graph, separate the metamodel and check the
target profile before DL reasoning. The package supplies the full sources.

```sparql
PREFIX frames: <https://ontology.isagog.com/frames#>
PREFIX core: <https://ontology.isagog.com/core#>
PREFIX owl: <http://www.w3.org/2002/07/owl#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
CONSTRUCT {
    ?frame a owl:Class ; rdfs:subClassOf core:Occurrent .
    ?role a owl:ObjectProperty ; rdfs:domain core:Occurrent .
}
WHERE {
    { ?frame a frames:Frame }
    UNION
    { ?role a frames:Role }
}
```

## Identifiers

Each ontology has three kinds of IRI, shown here for Core:

| IRI | Example | Resolves to |
| --- | --- | --- |
| Ontology | `https://ontology.isagog.com/core` | Documentation in a browser |
| Term namespace | `https://ontology.isagog.com/core#` | Documentation of the term in the explorer |
| Version | `https://ontology.isagog.com/core/8.0.ttl` | The Turtle document of that release |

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
- `papers/`: papers on the ontologies, in PDF.

Published versions are immutable: a change, even to documentation, is a new
release. Packaged distributions are listed in
[Releases](https://github.com/Isagog/isagog-ontology/releases); see
[Contributing](CONTRIBUTING.md) to prepare one.

## Python package

`isagog-ontologies` bundles the Turtle documents and the catalog, and resolves
an ontology or version IRI to its local file without network access:

```sh
pip install "isagog-ontologies @ git+https://github.com/Isagog/isagog-ontology.git@ontologies-v4.0.0"
```

```python
from isagog_ontologies import ontology_resource
turtle = ontology_resource("https://ontology.isagog.com/core").read_text()
```

## Papers

- [The Isagog Ontologies: Approach and Layering](papers/isagog-ontologies-introduction.pdf):
  an introduction to the
  design principles and to the layering of Core, Frames and Agents.
- [Predicates as Social Objects in a Deflationary Ontology of Frames](papers/predicates-as-social-objects.pdf):
  a position paper on the
  predicate metamodel of Core 8.0 and Frames 6.0.
- [Speech Acts, Conversations and Memory: The Isagog Agents Ontology](papers/isagog-agents-ontology.pdf):
  a technical paper on speech acts, conversations and remembered aspects
  in Agents 4.2.
- [Roles, Causes and Evidence: The Isagog Frames Ontology](papers/isagog-frames-ontology.pdf):
  a technical paper on participant and circumstantial roles, relations
  between frames and corpus evidence in Frames 6.0.

All are working drafts.

## Citation

To cite the ontologies, use the metadata in [CITATION.cff](CITATION.cff)
(GitHub shows it as *Cite this repository*), or:

> Guido Vetere, Isagog S.r.l. *Isagog Ontologies*, version 4.0.0.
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
