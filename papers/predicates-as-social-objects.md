# Predicates as Social Objects in a Deflationary Ontology of Frames

*Guido Vetere · Isagog S.r.l. · Position paper · Working draft, 21 December 2026*

# Abstract

A community can agree that a sale took place while disagreeing over which commitments belong to the concept of sale. A knowledge graph should let its users discuss those commitments using the very predicates with which they record transactions. We argue for giving the named predicates of a vocabulary the status of socially identified objects, while keeping the annotations that discuss them outside that status. In Isagog, a frame is a concept whose instances are occurrents, and a semantic role is a relation whose subjects are occurrents. Both conditions are necessary. Neither suffices to admit a predicate into a frame catalogue. We show how this asymmetry separates the identity of an occurrence from the identity of its descriptions. We then examine the cost of expressing that distinction in OWL 2 Full. A small experiment shows why projecting a catalogue into an ordinary schema requires an explicit account of how catalogue membership is established.

# 1. Who sold the violin?

*Lucia sold the violin to Paolo.*
*Paolo bought the violin from Lucia.*

Suppose a curator has established that the two sentences concern the same transaction. We need one identifier for the transaction. We also need to say that the two verbs evoke the same frame and foreground different participants. Finally, a lexicographer may want to challenge the decision to assign both verbs to that frame. What should the lexicographer be able to refer to?

The obvious answer is the frame itself. Yet this answer leaves a design choice open. We could maintain a catalogue entry for the frame and link it to a class used to classify transactions. We could do the same for each role and the property used to record its fillers. In both cases we would have to explain what makes the two resources correspond, and when they may come apart.

Our position is that a second resource earns its place when it has independent conditions of identity. A particular edition of a dictionary entry has an editor and a publication date. A proposed classification has an author and may be withdrawn. Both can merit identifiers of their own. The mere fact that a predicate becomes the subject of a statement gives us no comparable reason to duplicate it.

We call this position *deflationary* in a restricted sense. We economise on the entities introduced to mediate between a predicate and its use. We accept the ontological commitment involved in treating a socially established predicate as an object.

# 2. Two questions of identity

The first question concerns the violin sale. It may also be recorded as a transfer of possession and, under an appropriate legal description, as performance of a contract. Whether those descriptions concern one occurrence is a question for the domain. Multiple classification permits a shared answer without forcing it. In particular, delivery may occur days after the sale. Collapsing the two events would then erase information.

The second question concerns the predicates. Suppose that every sale in a violin dealer’s register also happens to be a sale at auction. The two descriptions currently retrieve the same records. The distinction matters the moment the dealer sells an instrument by private treaty. Even complete agreement on the recorded cases gives us little reason to merge the predicates.

A predicate is socially identified insofar as a community can recognise it across uses, dispute its criteria of application and revise those criteria. This is a commitment of the model. The OWL axioms alone cannot determine which community sustains a predicate or when revision amounts to replacement. They do allow us to identify the object over which such disagreements arise.

This distinction also matters for signs. In Isagog Core, a sign can have any predicate as its interpretant: a concept, a relation or an attribute, but not an annotation. A curator can identify the transaction as the referent of a textual expression and the commercial transaction frame as its interpretant. Two readings can share a referent while differing in the concept under which they present it. A graph may record that difference without multiplying transactions. The word *seller* in a contract can likewise take the role itself as its interpretant, with no class standing in for the property.

# 3. A metamodel for predicates

Isagog Core 8.0 places `Predicate` under `Intangible`. It distinguishes three ways in which an object can function as a predicate. A `Concept` classifies entities. A `Relation` relates two entities. An `Attribute` associates an entity with a data value. The following inclusions summarise the implementation. We use OWL vocabulary under RDF-Based Semantics throughout [1, 2].

```text
Predicate ⊑ Intangible
Concept   ⊑ Predicate ⊓ owl:Class
Relation  ⊑ Predicate ⊓ owl:ObjectProperty
Attribute ⊑ Predicate ⊓ owl:DatatypeProperty
```

These inclusions run in one direction. An anonymous class expression introduced by a reasoner need not thereby become a socially identified concept. Nor do the three inclusions define a disjoint partition. In OWL 2 Full, the extension of `owl:ObjectProperty` comprises all RDF properties [2, §5]. The intended distinction between relations and attributes therefore depends on the Isagog classifications. It cannot be recovered by inspecting the OWL types alone.

In the converse direction, the implementation classifies every named class, object property and datatype property of Core, Agents and Frames explicitly. Each of these terms is published, versioned and open to deprecation, and so meets the conditions of §2. This includes `Concept` itself: the concept of concept is a concept. Self-membership is harmless under RDF-Based Semantics, where `rdfs:Class` is likewise an instance of itself [1]. A paradox would require a class defined by comprehension over the concepts that do not apply to themselves, and the metamodel defines none. `Frame` and `Role` are concepts too, but neither is a frame or a role. Classifying `Frame` as a frame would make every frame an occurrent.

Annotation properties stay outside the three categories. They form the critical apparatus with which predicates are recorded, compared and disputed. Treating that apparatus as a further object of dispute would open a regress, so the metamodel stops there. Exclusion from the category of predicates does not exempt them from inference. Section 5.1 shows that their domain and range declarations can classify the terms they connect.

A relation also differs from a particular relationship. A graph can use a property to state that Lucia owns an instrument. If the history of that ownership matters, it can give the relationship an identifier and record its duration. Likewise, a particular quality may persist while its recorded value changes. Core retains `Relationship` and `Quality` for these purposes. No general rule turns each asserted triple into another individual.

## 3.1. Frames and roles

Isagog Frames 6.0 adds two conditions. Here the braces denote a singleton. The property names inside the restrictions belong to the RDF Schema vocabulary.

```text
Frame ⊑ Concept  ⊓ ∃ rdfs:subClassOf.{core:Occurrent}
Role  ⊑ Relation ⊓ ∃ rdfs:domain.{core:Occurrent}
```

The first restriction requires a particular superclass for every frame. Its existential quantifier ranges over the value of the superclass relation. A frame may have no instances. By the semantics of subclass inclusion, for any frame F and any x, if x instantiates F then x is an occurrent [2, Tables 5.6 and 5.8].

The second restriction requires a domain declaration for every role. If R is a role and R relates e to y, then e is an occurrent. A more specific domain adds a further condition. For example, a property with the additional domain CommercialTransaction classifies its subject as both a transaction and an occurrent. A missing subject type can therefore be inferred without raising a validation error.

Why stop at necessary conditions? Consider an auxiliary class defined to collect all events for which a database stores an end date. A community might recognise this as a useful concept. Its members are occurrents. Neither fact settles whether it offers a semantic analysis of an event type. Making the inclusion an equivalence would settle that editorial question by logical fiat. A similar argument applies to a property linking an event to the record from which it was extracted.

## 3.2. The same role in the catalogue and in the data

The following example uses illustrative catalogue terms. The prefixes `core:` and `fr:` denote the Isagog Core and Frames namespaces. The prefix `ex:` introduces local names. The two lexical units represent the relevant senses of the verbs.

```turtle
@prefix ex: <https://example.org/> .
@prefix fr: <https://ontology.isagog.com/frames#> .
@prefix core: <https://ontology.isagog.com/core#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
ex:CommercialTransaction a fr:Frame ;
    fr:has_role ex:seller, ex:buyer .

ex:seller a fr:Role ;
    rdfs:domain ex:CommercialTransaction .
ex:buyer a fr:Role ;
    rdfs:domain ex:CommercialTransaction .

ex:sell a fr:LexicalUnit ;
    fr:evokes ex:CommercialTransaction ;
    fr:profiles ex:seller .
ex:buy a fr:LexicalUnit ;
    fr:evokes ex:CommercialTransaction ;
    fr:profiles ex:buyer .

ex:sale17 a ex:CommercialTransaction ;
    ex:seller ex:Lucia ;
    ex:buyer ex:Paolo .
```

The object of `fr:profiles` in the entry for *sell* is the predicate of the statement identifying Lucia as the seller. The previous Isagog design linked a role class to a separate property through `fr:binds`. The current design removes that link. A role inventory still leaves open which roles are obligatory. Requiring a seller would call for an existential or minimum cardinality restriction on the transaction class.

The example lexicalises the roles in order to show that the catalogue and the data share the same property. The metamodel does not require such lexicalisation. When a language model recognises frames in text, a label and a comment on each role usually tell it enough, including which participant a verb foregrounds. Lexical units linked through `fr:profiles` become worthwhile when the application must integrate lexical reasoning carried out outside the model, for instance with a lexical resource or a valence-based parser.

The distinction has a practical consequence for annotation. An omitted seller in a sentence does not establish that the transaction lacked one. Conversely, an ontological commitment to a seller supplies no textual evidence for the seller’s identity. A system that evaluates extraction quality must keep those questions apart.

# 4. What the proposal inherits

RDFS already supplies a close structural precedent. Every instance of `rdfs:Datatype` is a subclass of `rdfs:Literal`. Every instance of `rdfs:ContainerMembershipProperty` is a subproperty of `rdfs:member` [1]. Isagog expresses analogous domain commitments through restrictions on the schema vocabulary.

FrameBase represents frames as classes and frame elements as properties, with a metaschema for both [3]. Framester goes further in connecting frame semantics to linguistic resources. It uses OWL 2 punning to represent frames as classes and individuals, and semantic roles as properties and individuals [4]. The violin example alone would give little reason to prefer one approach over the other.

The difference becomes visible when we ask what follows from declaring something a frame. Under OWL 2 Direct Semantics, using one IRI as an individual and a class leaves the two interpretations independent [5]. In Isagog the declaration entails a condition on the extension of the class. The same issue arises for a role and the subjects of the corresponding property. These two inferences motivate the choice of OWL 2 Full.

Motik showed why free use of built-in vocabulary makes general reasoning problematic and investigated decidable alternatives [6]. Lenzerini, Lepore and Poggi developed a metamodeling semantics for OWL 2 QL in which domain objects can receive class and property extensions [7]. Their results make a useful distinction clear. Treating predicates as objects is one decision. Choosing which statements about those objects may affect inference is another. Results for OWL 2 QL under that semantics do not establish decidability for Isagog.

Our contribution is a proposed criterion for these decisions. Keep a single resource when catalogue reference and predicative use concern the same socially identified object. State explicitly which catalogue classifications constrain its extension. Reserve independent resources for things whose histories or identity conditions can diverge.

# 5. What can be carried into a runtime schema?

The full metamodel is outside OWL 2 DL. For applications that only query occurrences and their participants, the two restrictions suggest a small projection. For each known frame F emit the class declaration and F ⊑ Occurrent. For each known role R emit the object property declaration and the domain axiom for Occurrent. Retain the application data and the relevant domain axioms.

Each emitted statement follows from the corresponding membership premise and the metamodel. This establishes soundness of these individual steps. The word *known* hides the difficult part.

## 5.1. A four-triple difference

Consider a catalogue containing just the following application statement alongside the Frames vocabulary.

```turtle
@prefix ex: <https://example.org/> .
@prefix fr: <https://ontology.isagog.com/frames#> .
@prefix core: <https://ontology.isagog.com/core#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
ex:Transfer fr:has_role ex:seller .
```

The vocabulary declares `fr:Frame` as the domain of `fr:has_role` and `fr:Role` as its range. Under RDF-Based Semantics, the statement therefore classifies both terms, even though `fr:has_role` is declared as an annotation property. An annotation can have inferential consequences in this setting [1, 2].

We ran the repository’s SPARQL CONSTRUCT query with RDFLib on the Frames 6.0 graph extended by this statement. With simple graph matching the query emitted zero triples about the two example terms. We then materialised the relevant RDFS domain and range consequences and ran the same query again. It emitted four triples about them.

```turtle
@prefix ex: <https://example.org/> .
@prefix fr: <https://ontology.isagog.com/frames#> .
@prefix core: <https://ontology.isagog.com/core#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
ex:Transfer a owl:Class ;
    rdfs:subClassOf core:Occurrent .
ex:seller a owl:ObjectProperty ;
    rdfs:domain core:Occurrent .
```

Add the assertion `ex:e ex:seller ex:Lucia` to an otherwise empty application graph. With the second projection, RDFS domain reasoning yields `ex:e a core:Occurrent`. With the first, the projected schema supplies no basis for that answer. A decision about how to read catalogue annotations has changed an answer about the world.

`fr:has_role` is not the only such annotation. `fr:evokes` has `fr:Frame` as its range and `fr:profiles` has `fr:Role` as its range. In the example of §3.2, remove the explicit frame and role memberships together with the `fr:has_role` statement. The two lexical entries still classify CommercialTransaction as a frame and both seller and buyer as roles. The relations between frames deprecated in Frames 5.2 also have `fr:Frame` as their domain and range, as does `fr:specialises`. A catalogue that still uses them classifies frames in the same way.

## 5.2. A limited preservation claim

For a fixed inventory of named predicates, consider only the following operations. Read explicit frame and role memberships, add those licensed by every domain or range declaration in the Frames vocabulary whose value is `fr:Frame` or `fr:Role`, emit the two schema conditions, and propagate types along the resulting subclass and domain links. Assume application facts cannot introduce further catalogue memberships and that the same remaining schema rules are available on both sides.

For this restricted rule set, separating catalogue inference from application inference preserves the resulting application types. All premises needed to emit schema conditions are available before application reasoning starts. Each later typing step therefore has the same premises in either evaluation order. Induction on the length of a derivation gives the claim. The example above shows what fails if the first phase skips a source of membership.

This argument concerns a finite, one-way set of rules. It gives no completeness result for the full import closure. Equality, additional subproperties of catalogue annotations and rules feeding application conclusions back into the catalogue all require separate treatment. The repository tests check selected consequences and the projection query. They do not certify a complete OWL DL extraction or a Pellet reasoning run.

# 6. When is a role the same role?

The strongest objection to the proposal concerns reuse. Suppose two catalogues share a role called *seller*. One gives it the domain CommercialTransaction and the other gives it the domain Auction. Merging their graphs under a single property IRI makes every use of that property imply both types. A private sale can silently become an auction.

A curator now has a concrete identity test. Does the auction restriction belong to the shared relation wherever it is used, or only to its use in one frame? In the latter case the curator can keep a shared property and place a local constraint on the auction class. A specialised subproperty is appropriate when the application must distinguish the auction role in queries. A catalogue-specific account of the role may itself deserve an identifier if competing accounts must coexist.

The same test exposes an open problem in frame individuation. The individuation criterion stated in Frames 6.0 distinguishes frames by their obligatory roles. Opening and closing a door can have the same obligatory participants yet impose incompatible result states. One could analyse both as specialisations of a change of state, or admit two frames. The metamodel deliberately leaves this choice open. An empirical comparison should ask whether annotators recover the intended distinctions and whether queries about resulting states receive the right answers.

# 7. Conclusion

A useful way to evaluate a metamodel is to ask which facts about the world should follow from a decision about the vocabulary. Admitting a frame commits us to treating its instances as occurrents. Recording the lexical prominence of the seller provides no grounds for identifying who sold the violin. Between those two cases lies the practical problem of deciding which catalogue statements can change application answers.

Isagog makes that boundary inspectable. Its value will depend on whether ontology authors can defend the identity commitments they make and state precisely which inferences survive when the catalogue is removed.

# References

[1] Brickley, D. and Guha, R. V., eds. (2014). [RDF Schema 1.1](https://www.w3.org/TR/2014/REC-rdf-schema-20140225/). W3C Recommendation, §§2.4, 3.1–3.2, 5.1.5.

[2] Schneider, M., ed. (2012). [OWL 2 Web Ontology Language RDF-Based Semantics](https://www.w3.org/TR/owl2-rdf-based-semantics/). Second edition. W3C Recommendation, §5.

[3] Rouces, J., de Melo, G. and Hose, K. (2015). [FrameBase: Representing N-ary Relations using Semantic Frames](https://www.framebase.org/files/papers/RoucesDeMeloHose2015framebase.pdf). ESWC. See also the [FrameBase schema](https://www.framebase.org/schema).

[4] Gangemi, A., Alam, M., Asprino, L., Presutti, V. and Reforgiato Recupero, D. (2016). [Framester: A Wide Coverage Linguistic Linked Data Hub](https://www.fiz-karlsruhe.de/sites/default/files/FIZ/Dokumente/Forschung/ISE/Publications/EKAW-16.pdf). EKAW.

[5] Motik, B., Patel-Schneider, P. F. and Cuenca Grau, B., eds. (2012). [OWL 2 Web Ontology Language Direct Semantics](https://www.w3.org/TR/owl2-direct-semantics/). Second edition. W3C Recommendation, §2.

[6] Motik, B. (2007). [On the Properties of Metamodeling in OWL](https://www.cs.ox.ac.uk/people/boris.motik/pubs/motik07metamodeling-journal.pdf). Journal of Logic and Computation, 17(4), 617–637.

[7] Lenzerini, M., Lepore, L. and Poggi, A. (2021). [Metamodeling and metaquerying in OWL 2 QL](https://doi.org/10.1016/j.artint.2020.103432). Artificial Intelligence, 292, 103432.

**Implementation examined.** [Isagog Ontologies](https://github.com/Isagog/isagog-ontology), local working draft of bundle 4.0.0, Core 8.0 and Frames 6.0. The examples use the projection query in the draft README.
