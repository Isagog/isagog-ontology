# The Isagog Ontologies: Approach and Layering

*Guido Vetere · Isagog S.r.l. · Technical introduction · Working draft, 21 December 2026*

# Abstract

The Isagog ontologies are a small family of OWL ontologies designed to be read by two kinds of system at once: language models, which interpret the words, and knowledge graphs, which apply the axioms. This introduction presents the approach behind them and the way they are layered. A minimal Core ontology fixes the most general distinctions, such as those between continuants and occurrents and between agents, information and signs. Two specialised layers import it. Frames describes recurring situations through semantic roles. Agents describes speech acts, conversations and what an agent remembers about the people it talks to. Organisations build their domain ontologies on top of these layers. We explain the design principles that run through all three ontologies: concepts as perspectives rather than exclusive categories, minimal necessary conditions, the open world assumption, bilingual operational definitions, and the treatment of predicates as objects. A single example follows a sentence from a conversation to the facts it supports. We close with the reasoning setting and with the way the ontologies are identified, versioned and distributed. The online documentation at ontology.isagog.com accompanies this paper [1].

# 1. From a sentence to a graph

*Lucia tells an assistant: "I sold my violin to Paolo last spring."*

An application that hears this sentence has to do several things. It must recognise that a sale is being reported and identify the seller, the buyer and the goods. It must record the sale in a knowledge graph, where it can be queried and checked. It must also remember something about Lucia, for instance that string instruments matter to her, and it must keep track of the utterance itself as a move in a conversation.

A language model is good at the first task and unreliable at the second. A knowledge graph is the reverse. It will not read the sentence, but it will apply its rules consistently and trace every answer to data. The Isagog ontologies are designed to sit between the two. They give the model a closed and well-defined vocabulary in which to express what it reads, and they give the graph the axioms with which to reason about it.

This dual audience shapes the whole design. Terms are described in English and Italian in a way that a language model can apply as well as a person. Terms also carry axioms that a reasoner can apply. The two must agree. A definition that promises more than the axioms deliver misleads the model. Axioms that commit to more than the definition says surprise the user.

# 2. Approach

## 2.1. Concepts as perspectives

Traditional upper ontologies often sort everything into a tree of mutually exclusive categories. Isagog takes a different view. A concept is a way of looking at an entity, and the same entity can be looked at in several ways. Each perspective brings its own axioms, and a reasoner applies them all.

Core 8.0 states this in its header: "Core categories can overlap." No two of its top categories are declared disjoint. The distinction between continuants and occurrents is the clearest case. A continuant is "an entity considered as a whole that maintains its identity over time through change". An occurrent is "an entity considered in its happening or unfolding in time". The comment on each says that this perspective "does not preclude the same entity from also being classified" under the other. A music festival can be described as occupying three venues and as running from March to June.

The Agents ontology relies on the same principle. A speech act is classified both as an event and as information:

```text
SpeechAct ⊑ Event ⊓ Information
```

The same individual represents the occurrence of the communication and its content. No auxiliary object is needed to connect the two. Multiple classification is not a compromise here: each perspective keeps its own axioms.

## 2.2. Minimal commitments

Each layer commits to as little as it needs. Where a condition is stated, it is usually a necessary condition only. Frames 6.0, for example, requires every frame to be a subclass of `core:Occurrent`, but being such a subclass does not make a class a frame (§3.2). The companion paper on predicates explains why this asymmetry matters [2].

The same restraint applies to individual concepts. A sign requires a source and a signifier, but neither a referent nor an interpretant: reference may fail and interpretation may be pending or multiple. A collection requires at least one element, which need not be identified. A situation is a temporally extended condition, but its maximality is deliberately not axiomatised.

A few concepts are defined rather than merely constrained, because the definition yields useful inferences. Whatever initiates an occurrent is an agent, and every agent initiates some occurrent:

```text
Agent ≡ ∃ initiates.Occurrent
```

Layers also refrain from duplicating one another. Agents does not redefine participation, recipients or phases. It uses the Core relations for them and adds only what is specific to communication.

## 2.3. The open world

The ontologies are read under the open world assumption. Missing information means unknown, not false. If no start date is recorded for an event, it does not follow that the event never began. Core accordingly makes `begin` and `end` optional, and its definitions say so. An omitted seller in a sentence is likewise no evidence that a transaction had no seller.

This has a practical consequence for applications that combine extraction with reasoning. What a text fails to mention must not be turned into a negative fact. Closed-world checks, where an application needs them, are stated separately as validation rules rather than built into the ontology.

## 2.4. Definitions for two readers

Nearly all terms carry an `rdfs:label` and an `rdfs:comment` in English and Italian. Core and Agents also give almost every term a `core:definition` in both languages, while Frames mostly relies on labels and comments. The definition is concise and operational. Its annotation describes it as "intended for operational interpretation of the model, including in language model context". The comment is longer. It explains the axioms, the boundary cases and the choices that were rejected.

Language models receive a compact view of the ontology built from these definitions. In the Isagog platform, agents may extract facts only with concepts from the catalogue, and anything else is discarded. Text analysis recognises only the frames it expects, together with their roles. The vocabulary thus acts as a contract between the model and the graph.

## 2.5. Predicates as objects

Core 8.0 introduces a small metamodel. It places `Predicate` under `Intangible` and distinguishes three kinds of predicate:

```text
Concept   ⊑ Predicate ⊓ owl:Class
Relation  ⊑ Predicate ⊓ owl:ObjectProperty
Attribute ⊑ Predicate ⊓ owl:DatatypeProperty
```

Every named class, object property and datatype property of the three ontologies is classified accordingly. A predicate is defined as "a socially identified object used to predicate something of one or more arguments". This makes it possible to talk about the vocabulary in the same graph that uses it. A sign can take a concept or a relation as its interpretant. A frame can be both a class of occurrences and an entry in a catalogue. Annotation properties are kept outside the metamodel. They form the critical apparatus through which predicates are described and discussed.

The metamodel places the import closure in OWL 2 Full. The companion paper discusses this choice, its precedents and what can be projected into an ordinary runtime schema [2].

## 2.6. Alignment without import

Core records correspondences with DOLCE and with schema.org through the annotation properties `core:dolce` and `core:schema` [3, 4]. Frames records correspondences with Berkeley FrameNet and EventNet-ITA through `fr:framenet` and `fr:eventnet` [5, 6]. These are annotations, not imports. They help readers and tools relate Isagog terms to established resources, without committing an Isagog graph to the axioms of those resources.

# 3. Layering

The family consists of a minimal core and two specialised layers. Table 1 summarises the current releases, which together form bundle 4.0.0.

| Layer | Version | Imports | Contributes |
| --- | --- | --- | --- |
| Core | 8.0 | none | Foundational categories, relation families and the predicate metamodel |
| Frames | 6.0 | Core 8.0 | Frames, semantic roles, lexical units and attestations |
| Agents | 4.2 | Core 8.0 | Speech acts, conversations and remembered aspects |
| Domain | any | Core, and Frames or Agents as needed | The concepts of a particular organisation |

*Table 1. The layers of the Isagog ontologies.*

Frames and Agents are independent of each other. An application may import either or both. Both refer to Core terms directly, so a speech act and a frame occurrence can share participants and topics without any mapping between the two layers.

## 3.1. Core

Core contains the most general categories, each with modest commitments. Its top level distinguishes continuants from occurrents. Continuants divide into tangible and intangible entities, agents, locations and qualities. Tangible entities include sortal objects with their own unity criterion, such as persons, artifacts and natural things, and substances considered as a mass or quantity. Intangible entities include information, signs, collections, organisations, reified relationships and predicates. Occurrents include events, processes and situations. Since categories may overlap, these divisions describe perspectives rather than a partition. An organisation, for instance, is at once an agent, a collection and an intangible entity.

The object properties form families rooted in a generic `relatedness`: participation, composition, causation, collocation, connectedness, inherence and entailment. Participation links occurrents to continuants, with the initiator and the recipient as distinguished participants. Composition covers parts, elements, phases and the arguments of a relationship. Causation and connectedness link occurrents to one another. An occurrent can also result in a situation or presuppose one. Inherence connects intangible aspects, information and signs to what they depend on or concern.

Signs deserve particular attention, because text is the main input of Isagog applications and signs are where text meets the graph. The model follows Peirce's triad [7]. A sign has a source, the information object that yields it, and a signifier, its form given as a literal: a string, a URI or encoded binary data. It may also have a referent, the entity it points to, and an interpretant, the predicate under which it is understood. Only the source and the signifier are required. A mention whose referent is unresolved, or cannot be resolved, is still a sign, and so is one whose interpretation is pending or contested. Since the interpretant ranges over predicates, a mention can be read as falling under a concept or as expressing a relation or an attribute, and the predicate it points to is the very resource the graph uses to classify its data. Two readings can thus agree on what a mention refers to and differ in how they classify it, or the reverse. An optional interpreter records the agent, a person or an automaton, that produced a reading. Interpreters and interpretants on one sign are not paired with one another: attributing a particular reading to a particular agent requires representing the readings separately. When a textual identifier is enough, the attribute `core:concept` is a lighter alternative to the interpretant.

An information object can be about something, and it can yield signs. A property chain connects the two descriptions: if an information object yields a sign that refers to something, the information object is about that thing.

```text
yields ∘ referent ⊑ about
```

The chain does not run in reverse. A direct `about` link neither requires nor reconstructs a sign. Applications can therefore record topics cheaply and add signs only where the details of interpretation matter.

## 3.2. Frames

Frames describes the recurring situations that texts talk about, such as buying and selling, moving, meeting or deciding. It has three parts: a metamodel, an inventory of roles and an apparatus for attestation.

The metamodel states what it is to be a frame or a role. A frame is a concept whose instances are occurrents, and a role is a relation whose subjects are occurrents:

```text
Frame ⊑ Concept  ⊓ ∃ rdfs:subClassOf.{core:Occurrent}
Role  ⊑ Relation ⊓ ∃ rdfs:domain.{core:Occurrent}
```

A frame is therefore a class of events and an entry in a catalogue, identified by the same IRI. The roles it lists through `fr:has_role` are the very properties used in the data. Frames are distinguished by their required roles, which are expressed as existential or minimum cardinality restrictions. Relations between frames are not terms of this layer. They are class axioms over Core properties: causation and presupposition between distinct occurrents, phases and resulting states within one.

The role inventory is organised in two groups. Participant roles have a continuant as their value. They include the undergoer and its two specialisations, patient and theme, together with instrument, beneficiary, experiencer, stimulus, product and substrate, and the localist triad of origin, route and destination. Each participant role carries an entailment profile: seven yes-or-no questions about volition, sentience, causation, motion or location, change of state, independent existence and incrementality, in the tradition of proto-role analysis [8]. Circumstantial roles are organised by the four Aristotelian causes. The efficient cause is what brings the occurrent about. The material cause includes the subordinate means by which it is achieved. The formal cause is reduced to manner. The final cause includes purpose and motive.

Some classes are defined over the roles. A reciprocal occurrent is any occurrent with at least two coparticipants. Reciprocity is thus inferred from the data rather than asserted by an editor.

Frames also links its catalogue to evidence. The property `fr:attested_by` connects an occurrence of a frame to the information in which it was found. Its comment in Frames 6.0 calls it "the load bearing property of the whole design" and states that "a frame with no attested instances is a hypothesis, not an entry". An editorial status, *proposed*, *attested* or *deprecated*, and a count of attestations complete the record.

Lexical units link a lemma and part of speech to the frame it evokes and, optionally, to the role it foregrounds. *Sell* and *buy* evoke the same commercial transaction and foreground the seller and the buyer respectively. Perspective here is lexical, not ontological: the two verbs describe one event. Lexical units are optional. When frames are recognised by a language model, labels and comments on frames and roles are usually enough. Lexical units become worthwhile when an application must integrate lexical reasoning carried out outside the model.

## 3.3. Agents

Agents supplies the terms that a conversational agent needs to describe its own exchanges. It contributes three classes.

A speech act is a communicative act performed by an agent. As shown in §2.1, it is both an event and information. It has exactly one originator and exactly one illocution, such as *inform*, *request* or *confirm*, with recommended values drawn from FIPA and ISO 24617-2 [9, 10]. It may have at most one recipient. It concerns at least one entity through `core:about`. It may respond to an earlier act, and it may carry a salience weight. A conversation is an event whose phases are speech acts, and it provides the shared context in which they are interpreted.

An aspect is a quality of a conversation participant that an agent remembers as relevant: a need, an interest, a plan or a constraint. Like any Core quality, it qualifies its bearer and is distinct from its value, so it can persist while its value changes. Aspects make up the semantic memory of the agent. How long an aspect is remembered and how salient it is are left to the runtime, because they describe the memory rather than the person.

## 3.4. Domain ontologies

Each organisation that adopts the Isagog ontologies builds its own domain ontology on top of them. Its concepts are attached to the Core perspectives, its event types are declared as frames, and its participants are declared as roles. A domain ontology can be extracted under supervision from texts and schemas. Agents propose concepts and relations, and domain experts approve them. The vocabulary that reaches the knowledge graph has therefore been reviewed by the people who will use it.

# 4. One example across the layers

The following graph records Lucia's sentence from §1. The prefixes `core:`, `fr:` and `ag:` denote the Core, Frames and Agents namespaces. The prefix `ex:` introduces the terms of an illustrative domain ontology and the application data.

```turtle
@prefix ex: <https://example.org/> .
@prefix core: <https://ontology.isagog.com/core#> .
@prefix fr: <https://ontology.isagog.com/frames#> .
@prefix ag: <https://ontology.isagog.com/agents#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

# Domain ontology
ex:Violin rdfs:subClassOf core:Artifact ;
    rdfs:label "violin"@en , "violino"@it .

ex:CommercialTransaction a fr:Frame ;
    rdfs:subClassOf core:Event ;
    fr:has_role ex:seller , ex:buyer , ex:goods .
ex:seller a fr:Role ;
    rdfs:subPropertyOf fr:core_role ;
    rdfs:domain ex:CommercialTransaction .
ex:buyer a fr:Role ;
    rdfs:subPropertyOf fr:core_role ;
    rdfs:domain ex:CommercialTransaction .
ex:goods a fr:Role ;
    rdfs:subPropertyOf fr:theme ;
    rdfs:domain ex:CommercialTransaction .

# The conversation
ex:conv1 a ag:Conversation .
ex:utt1 a ag:SpeechAct ;
    core:phase_of ex:conv1 ;
    ag:originator ex:Lucia ;
    ag:illocution "inform" ;
    core:text "I sold my violin to Paolo last spring." ;
    core:about ex:sale17 .

# What the sentence reports
ex:sale17 a ex:CommercialTransaction ;
    ex:seller ex:Lucia ;
    ex:buyer ex:Paolo ;
    ex:goods ex:violin1 ;
    fr:attested_by ex:utt1 .
ex:violin1 a ex:Violin .

# A mention in the utterance
ex:sign3 a core:Sign ;
    core:source ex:utt1 ;
    core:signifier "my violin" ;
    core:referent ex:violin1 ;
    core:interpretant ex:Violin .

# What the assistant remembers
ex:aspect5 a ag:Aspect ;
    core:qualifies ex:Lucia ;
    ag:aspect_kind "interest" ;
    core:value "string instruments" .
```

Each layer contributes part of the description, and the reasoner connects them. The frame declaration makes `ex:sale17` an occurrent and, through the subclass axiom of the domain ontology, an event. The roles are subproperties of `fr:core_role`, so Lucia, Paolo and the violin become participants of the sale and are classified as continuants. The violin is also an artifact and therefore a tangible object. The utterance is both an event, phase of a conversation, and an information object, about the sale. Its originator is an agent. The sign records how the words *my violin* were read: they refer to a particular instrument and present it as a violin. Through the property chain of §3.1, the utterance is also about the violin. The same individual `ex:Lucia` is the seller in the reported event, the originator of the speech act and the bearer of a remembered aspect. No mapping between layers is required.

The time of the sale is left unrecorded. "Last spring" could be resolved against the date of the conversation and stored with `core:begin` and `core:end`. Until it is, the open world assumption treats the time as unknown. The attestation link keeps the sale traceable to the sentence that reported it. A curator who doubts the extraction can inspect the source, and a frame that never receives such links remains a hypothesis.

# 5. Reasoning

On the graph side, concepts are axioms applied by an inference engine. Three of the axioms stated above illustrate the kind of inference involved. Whoever brings an event about is an agent. An event with at least two coparticipants is reciprocal. A document that yields a sign referring to something is about that thing. Natural-language questions become SPARQL queries over the ontology vocabulary. Consistency checks flag violations of the axioms, and every answer can be traced to data and rules. The definitions steer the model and the axioms constrain the graph, and the same vocabulary serves both.

The predicate metamodel places the import closure in OWL 2 Full [11]. Applications that only query occurrences and their participants do not need the metamodel at runtime. The repository documents a SPARQL CONSTRUCT query that generates, for each declared frame and role, the corresponding class or property declaration together with its Occurrent condition. The result can be merged into the runtime graph and checked against the target OWL profile before DL reasoning. The companion paper examines what this projection preserves and what it may lose [2].

# 6. Identification, versioning and distribution

Each ontology has three kinds of IRI. For Core, the ontology IRI `https://ontology.isagog.com/core` resolves to its documentation. The term namespace `https://ontology.isagog.com/core#` resolves to the documentation of individual terms in the explorer. The version IRI `https://ontology.isagog.com/core/8.0.ttl` resolves to the Turtle document of that release. Frames and Agents follow the same pattern. The documents `core.ttl`, `frames.ttl` and `agents.ttl` always serve the current release.

Published versions are immutable. Any change, even to documentation, produces a new release. Importing a version IRI therefore fixes the exact content one depends on. A machine-readable catalogue records, for every release, its IRIs, file, imports, checksum, status and licence. The repository keeps the earlier releases, going back to the original top-level ontology from which Core derives [12].

The ontologies are distributed in three ways. The website offers documentation in English and Italian and an explorer for browsing concepts and relations [1]. The repository provides the Turtle sources, the catalogue and the release history [12]. A Python package bundles the documents and the catalogue, and resolves an ontology or version IRI to a local file without network access.

The current releases are licensed under Creative Commons Attribution-NonCommercial 4.0 International. Commercial licences are available from Isagog. Earlier releases retain the licences with which they were published.

# 7. Conclusion

The Isagog ontologies are small by design. Core fixes a few general distinctions and lets them overlap. Frames and Agents add the vocabulary of situations and of conversations, and domain ontologies add the vocabulary of a particular organisation. Throughout, each term is written for two readers: a definition that a language model can apply, and axioms that a reasoner can enforce. The resulting structure is intended to let an application move from what someone says to facts that can be queried, checked and traced back to their source.

# References

[1] Isagog S.r.l. (2026). [Isagog ontologies](https://ontology.isagog.com/en/). Online documentation and explorer.

[2] Vetere, G. (2026). [Predicates as Social Objects in a Deflationary Ontology of Frames](https://github.com/Isagog/isagog-ontology/blob/main/papers/predicates-as-social-objects.md). Position paper, working draft.

[3] Borgo, S., Ferrario, R., Gangemi, A., Guarino, N., Masolo, C., Porello, D., Sanfilippo, E. M. and Vieu, L. (2022). [DOLCE: A descriptive ontology for linguistic and cognitive engineering](https://doi.org/10.3233/AO-210259). Applied Ontology, 17(1), 45–69.

[4] Guha, R. V., Brickley, D. and Macbeth, S. (2016). [Schema.org: Evolution of structured data on the web](https://doi.org/10.1145/2844544). Communications of the ACM, 59(2), 44–51.

[5] Ruppenhofer, J., Ellsworth, M., Petruck, M. R. L., Johnson, C. R., Baker, C. F. and Scheffczyk, J. (2016). [FrameNet II: Extended Theory and Practice](https://framenet.icsi.berkeley.edu/documentation). Revised edition. International Computer Science Institute, Berkeley.

[6] Rovera, M. (2024). [EventNet-ITA: Italian Frame Parsing for Events](https://doi.org/10.18653/v1/2024.latechclfl-1.9). Proceedings of LaTeCH-CLfL 2024, 77–90.

[7] Peirce, C. S. (1931–1958). *Collected Papers of Charles Sanders Peirce*. Hartshorne, C., Weiss, P. and Burks, A. W., eds. Harvard University Press.

[8] Dowty, D. (1991). [Thematic proto-roles and argument selection](https://doi.org/10.2307/415037). Language, 67(3), 547–619.

[9] Foundation for Intelligent Physical Agents (2002). [FIPA Communicative Act Library Specification](http://www.fipa.org/specs/fipa00037/SC00037J.html). SC00037J.

[10] ISO 24617-2:2012. Language resource management — Semantic annotation framework (SemAF) — Part 2: Dialogue acts. International Organization for Standardization.

[11] Schneider, M., ed. (2012). [OWL 2 Web Ontology Language RDF-Based Semantics](https://www.w3.org/TR/owl2-rdf-based-semantics/). Second edition. W3C Recommendation.

[12] Vetere, G. and Isagog S.r.l. (2026). [Isagog Ontologies](https://github.com/Isagog/isagog-ontology), bundle 4.0.0: Core 8.0, Frames 6.0, Agents 4.2.
