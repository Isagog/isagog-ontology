"""Catalog, import closure and migration invariants for the public releases."""

from hashlib import sha256
from pathlib import Path

import pytest
from isagog_ontologies import current_ontology, load_catalog, ontology_resource
from rdflib import Graph, Literal, URIRef
from rdflib.compare import isomorphic
from rdflib.namespace import OWL, RDF, RDFS

ROOT = Path(__file__).resolve().parents[1]
DC_LICENSE = URIRef("http://purl.org/dc/elements/1.1/license")
NC_LICENSE = "https://creativecommons.org/licenses/by-nc/4.0/"


@pytest.mark.parametrize("entry", load_catalog()["ontologies"], ids=lambda e: e["version_iri"])
def test_catalog_matches_turtle_and_imports_resolve(entry):
    resource = ontology_resource(entry["version_iri"])
    assert resource is not None and resource.is_file()
    data = resource.read_bytes()
    assert sha256(data).hexdigest() == entry["sha256"]
    graph = Graph().parse(data=data, format="turtle")
    ontology = URIRef(entry["ontology_iri"])
    assert set(graph.subjects(RDF.type, OWL.Ontology)) == {ontology}
    assert set(graph.objects(ontology, OWL.versionIRI)) == {URIRef(entry["version_iri"])}
    assert sorted(map(str, graph.objects(ontology, OWL.imports))) == sorted(entry["imports"])
    assert set(graph.objects(ontology, DC_LICENSE)) == {URIRef(entry["license_url"])}
    for iri in entry["imports"]:
        assert ontology_resource(iri).is_file()


def test_unversioned_iris_select_current_release_and_archive_stays_explicit():
    for module in ("core", "agents", "frames"):
        entry = current_ontology(module)
        assert (
            ontology_resource(entry["ontology_iri"]).read_bytes()
            == ontology_resource(entry["version_iri"]).read_bytes()
        )
    assert (
        ontology_resource("https://isagog.com/ontology/top").read_bytes()
        == ontology_resource("https://isagog.com/ontology/top/4.7").read_bytes()
    )
    assert ontology_resource("https://isagog.com/ontology/core/4.7") is None
    assert ontology_resource("https://example.org/missing") is None


def test_current_publications_declare_noncommercial_license():
    catalog = load_catalog()
    assert catalog["current_license"] == "CC-BY-NC-4.0"
    for module in ("core", "agents", "frames"):
        entry = current_ontology(module)
        assert entry["license"] == catalog["current_license"]
        assert entry["license_url"] == NC_LICENSE
        if module != "core":
            assert entry["imports"] == [current_ontology("core")["version_iri"]]


@pytest.mark.parametrize(
    "module,version,checksum",
    [
        ("core", "6.0", "911b9f27e0bba093d68c88b90e577306c23c46c50f5ebd25ea8d162151fbf86f"),
        ("agents", "3.0", "55de5a5dcaeb02116961ae547af169b112c55c38f1e76fd44a366601233b6571"),
        ("frames", "3.0", "5633884e5f5ee0817b9861d351901741cf61145b042531603d0f2d21e7103a29"),
    ],
)
def test_previous_cc_by_releases_keep_bytes_and_license(module, version, checksum):
    iri = f"https://ontology.isagog.com/{module}/{version}.ttl"
    data = ontology_resource(iri).read_bytes()
    assert sha256(data).hexdigest() == checksum
    graph = Graph().parse(data=data, format="turtle")
    assert graph.value(URIRef(f"https://ontology.isagog.com/{module}"), DC_LICENSE) == URIRef(
        "http://creativecommons.org/licenses/by/4.0/"
    )


@pytest.mark.parametrize(
    "old_module,old_version,new_module,new_version",
    [
        ("top", "4.7", "core", "5.0"),
        ("agents", "1.0", "agents", "2.0"),
        ("frame", "1.1", "frame", "2.0"),
    ],
)
def test_rename_preserves_all_axioms(old_module, old_version, new_module, new_version):
    old = Graph().parse(ROOT / f"ontologies/legacy/{old_module}/{old_version}.ttl")
    resource = ontology_resource(f"https://isagog.com/ontology/{new_module}/{new_version}")
    new = Graph().parse(data=resource.read_bytes(), format="turtle")
    transformed = Graph()
    metadata = {OWL.versionIRI, OWL.versionInfo, RDFS.label, RDFS.comment}

    def rename(term):
        if isinstance(term, URIRef):
            return URIRef(
                str(term).replace(
                    "https://isagog.com/ontology/top", "https://isagog.com/ontology/core"
                )
            )
        if isinstance(term, Literal):
            return Literal(
                str(term).replace("top:", "core:"), lang=term.language, datatype=term.datatype
            )
        return term

    # Only ontology-level release metadata and documentation may differ.
    for s, p, o in old:
        if str(s) == f"https://isagog.com/ontology/{old_module}" and p in metadata:
            continue
        # Operational definitions are documentation as well; their text stays identical.
        transformed.add((rename(s), rename(p), rename(o)))
    cleaned = Graph()
    for s, p, o in new:
        if str(s) == f"https://isagog.com/ontology/{new_module}" and p in metadata:
            continue
        if p == OWL.imports:
            o = URIRef(str(o).replace("/core/5.0", "/core/4.7"))
        cleaned.add((s, p, o))
    assert isomorphic(transformed, cleaned)
    assert not any(
        isinstance(term, URIRef) and str(term).startswith("https://isagog.com/ontology/top")
        for triple in new
        for term in triple
    )


@pytest.mark.parametrize("module", ["core", "agents", "frames"])
def test_static_alias_and_immutable_version_resolve_to_the_same_document(module):
    entry = current_ontology(module)
    assert entry["ontology_iri"] == f"https://ontology.isagog.com/{module}"
    assert entry["document_url"] == entry["ontology_iri"] + ".ttl"
    assert entry["namespace"] == entry["ontology_iri"] + "#"
    source = (ROOT / entry["file"]).read_bytes()
    for iri in (entry["document_url"], entry["version_iri"]):
        assert ontology_resource(iri).read_bytes() == source


# The releases that moved each module to the static namespaces; later
# releases may change axioms (frames 5.0 does).
MIGRATED = {"core": "7.0", "agents": "4.0", "frames": "4.0"}


def _release(module, version):
    return next(
        e for e in load_catalog()["ontologies"] if e["id"] == module and e["version"] == version
    )


@pytest.mark.parametrize("module", ["core", "agents", "frames"])
def test_static_namespace_migration_preserves_axioms(module):
    previous = {"core": ("core", "5.0"), "agents": ("agents", "2.0"), "frames": ("frame", "2.0")}
    replacements = {}
    for current, (old, version) in previous.items():
        replacements[f"https://isagog.com/ontology/{old}"] = (
            f"https://ontology.isagog.com/{current}"
        )
        replacements[f"https://isagog.com/ontology/{old}/{version}"] = _release(
            current, MIGRATED[current]
        )["version_iri"]

    def rename(term):
        if isinstance(term, URIRef):
            text = str(term)
            for old, new in sorted(replacements.items(), key=lambda item: -len(item[0])):
                if text == old or text.startswith(old + "#"):
                    return URIRef(new + text[len(old) :])
        if isinstance(term, Literal):
            return Literal(
                str(term).replace("frame:", "frames:"), lang=term.language, datatype=term.datatype
            )
        return term

    old_module, version = previous[module]
    resource = ontology_resource(f"https://isagog.com/ontology/{old_module}/{version}")
    old = Graph().parse(data=resource.read_bytes(), format="turtle")
    entry = _release(module, MIGRATED[module])
    new = Graph().parse(ROOT / entry["file"])
    metadata = {OWL.versionIRI, OWL.versionInfo, RDFS.label, RDFS.comment, DC_LICENSE}
    transformed, actual = Graph(), Graph()
    for s, p, o in old:
        if str(s) == f"https://isagog.com/ontology/{old_module}" and p in metadata:
            continue
        transformed.add(tuple(rename(term) for term in (s, p, o)))
    for s, p, o in new:
        if str(s) == entry["ontology_iri"] and p in metadata:
            continue
        actual.add((s, p, o))
    assert isomorphic(transformed, actual)
    assert not any(
        isinstance(term, URIRef) and str(term).startswith("https://isagog.com/ontology/")
        for triple in new
        for term in triple
    )


def test_archiving_frame_keeps_its_published_content():
    published_checksum = "f08d12f1b55b1d281e8b37127a4317f029a46177142d3ad5b554daff0b2d88e2"
    resource = ontology_resource("https://isagog.com/ontology/frame/2.0")
    assert sha256(resource.read_bytes()).hexdigest() == published_checksum


def test_frames_5_realises_efficient_cause_by_caused_by_and_adds_involved_occurrent():
    graph = Graph().parse(ROOT / _release("frames", "5.0")["file"])
    core, frames = "https://ontology.isagog.com/core#", "https://ontology.isagog.com/frames#"
    efficient = URIRef(frames + "efficient")
    assert (URIRef(core + "caused_by"), RDFS.subPropertyOf, efficient) in graph
    assert (URIRef(core + "causes"), RDFS.subPropertyOf, efficient) not in graph
    involved = URIRef(frames + "involved_occurrent")
    assert (involved, RDFS.domain, URIRef(core + "Occurrent")) in graph
    assert (involved, RDFS.range, URIRef(core + "Occurrent")) in graph
    assert (involved, RDFS.subPropertyOf, URIRef(core + "relatedness")) in graph


def test_frames_5_keeps_catalogue_statements_out_of_instance_axioms():
    graph = Graph().parse(ROOT / _release("frames", "5.0")["file"])
    core, frames = "https://ontology.isagog.com/core#", "https://ontology.isagog.com/frames#"

    def parents(name):
        return set(graph.objects(URIRef(frames + name), RDFS.subClassOf))

    assert parents("Frame") == {URIRef(core + "Concept"), URIRef(core + "Occurrent")}
    assert parents("Role") == {URIRef(core + "Concept")}
    assert parents("LexicalUnit") == {URIRef(core + "Information")}
    for name in ("has_role", "evokes", "profiles", "attestations"):
        assert set(graph.objects(URIRef(frames + name), RDF.type)) == {OWL.AnnotationProperty}
    for name in ("definition", "specialises"):
        assert graph.value(URIRef(frames + name), OWL.deprecated).toPython() is True


def test_frames_5_1_relations_between_frames_are_annotations_or_class_axioms():
    graph = Graph().parse(ROOT / _release("frames", "5.1")["file"])
    frames = "https://ontology.isagog.com/frames#"
    relation = URIRef(frames + "frame_relation")
    assert set(graph.objects(relation, RDF.type)) == {OWL.AnnotationProperty}
    for name in ("precedes_in_scenario", "typical_purpose"):
        term = URIRef(frames + name)
        assert set(graph.objects(term, RDF.type)) == {OWL.AnnotationProperty}
        assert (term, RDFS.subPropertyOf, relation) in graph
    # Relations with a class counterpart are the class axioms themselves, so no
    # object property of this layer relates frames as individuals, apart from
    # the deprecated :specialises.
    frame = URIRef(frames + "Frame")
    for prop in graph.subjects(RDF.type, OWL.ObjectProperty):
        if graph.value(prop, OWL.deprecated) is None:
            assert (prop, RDFS.domain, frame) not in graph


def test_frames_5_1_every_participant_role_has_a_documented_profile():
    graph = Graph().parse(ROOT / _release("frames", "5.1")["file"])
    frames = "https://ontology.isagog.com/frames#"
    profile = URIRef(frames + "entailment_profile")
    core_role = URIRef(frames + "core_role")
    roles = set(graph.transitive_subjects(RDFS.subPropertyOf, core_role)) - {core_role}
    assert URIRef("https://ontology.isagog.com/core#initiator") in roles
    assert URIRef("https://ontology.isagog.com/core#recipient") in roles
    for role in roles:
        values = str(graph.value(role, profile)).split(",")
        assert len(values) == 7 and set(values) <= {"+", "-", "?"}, role
    # The seven dimensions and the assignment steps are documented in both languages.
    comments = {c.language: str(c) for c in graph.objects(profile, RDFS.comment)}
    for lang, dimensions in {
        "en": (
            "volition",
            "sentience",
            "causation",
            "movement",
            "change of state",
            "independent existence",
            "incrementality",
        ),
        "it": (
            "volizione",
            "senzienza",
            "causazione",
            "movimento",
            "mutamento di stato",
            "esistenza indipendente",
            "incrementalita'",
        ),
    }.items():
        for number, name in enumerate(dimensions, start=1):
            assert f"{number}. {name}:" in comments[lang]
        for step in ("(a)", "(b)", "(c)", "(d)"):
            assert step in comments[lang]


def test_frames_5_2_deprecates_frame_relation_terms_without_new_axioms():
    # Relations between frames are class axioms over core properties, so 5.2
    # deprecates the 5.1 annotations and otherwise only changes documentation.
    frames = "https://ontology.isagog.com/frames#"
    deprecated = {
        URIRef(frames + n) for n in ("frame_relation", "precedes_in_scenario", "typical_purpose")
    }

    def axioms(version):
        entry = _release("frames", version)
        graph = Graph().parse(ROOT / entry["file"])
        ontology = URIRef(entry["ontology_iri"])
        kept = Graph()
        for s, p, o in graph:
            if p in {RDFS.comment, OWL.deprecated}:
                continue
            if s == ontology and p in {OWL.versionIRI, OWL.versionInfo}:
                continue
            kept.add((s, p, o))
        return graph, kept

    graph, new = axioms("5.2")
    for term in deprecated:
        assert graph.value(term, OWL.deprecated).toPython() is True
    assert isomorphic(axioms("5.1")[1], new)


@pytest.mark.parametrize(
    "module,previous,version",
    [("core", "7.0", "7.1"), ("agents", "4.0", "4.1"), ("frames", "5.2", "5.3")],
)
def test_core_7_1_releases_change_only_imports_and_documentation(module, previous, version):
    # Core 7.1 drops the names of specific knowledge graphs from the comment on
    # :anthroponym; agents 4.1 and frames 5.3 only import it.
    core = "https://ontology.isagog.com/core"
    metadata = {OWL.versionIRI, OWL.versionInfo, RDFS.comment}

    def axioms(release):
        entry = _release(module, release)
        kept = Graph()
        for s, p, o in Graph().parse(ROOT / entry["file"]):
            if p == RDFS.comment and str(s) in {entry["ontology_iri"], f"{core}#anthroponym"}:
                continue
            if str(s) == entry["ontology_iri"] and p in metadata:
                continue
            if p == OWL.imports:
                o = URIRef(str(o).replace(f"{core}/7.1.ttl", f"{core}/7.0.ttl"))
            kept.add((s, p, o))
        return kept

    assert isomorphic(axioms(previous), axioms(version))
    text = (ROOT / _release(module, version)["file"]).read_text(encoding="utf-8").lower()
    assert "mema" not in text and "maxxi" not in text


def test_citation_cites_the_catalog_bundle_version():
    citation = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    versions = [
        line.split(":", 1)[1].strip()
        for line in citation.splitlines()
        if line.startswith("version:")
    ]
    assert versions == [load_catalog()["bundle_version"]]


def test_readme_shows_current_versions_and_bundle():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for module in ("core", "agents", "frames"):
        version = current_ontology(module)["version"]
        assert f"| **{module.capitalize()}** | {version} |" in readme
    bundle = load_catalog()["bundle_version"]
    assert f"@ontologies-v{bundle}" in readme
    assert f"version {bundle}." in readme


def test_frame_metamodel_and_runtime_projection():
    from rdflib import Namespace

    core = Namespace("https://ontology.isagog.com/core#")
    frames = Namespace("https://ontology.isagog.com/frames#")
    ex = Namespace("https://example.org/")
    graph = Graph()
    for module, version in [("core", "8.0"), ("frames", "6.0")]:
        graph.parse(ROOT / _release(module, version)["file"])

    assert (core.Concept, RDF.type, OWL.Class) in graph
    assert (core.Concept, RDFS.subClassOf, OWL.Class) in graph
    assert (core.Predicate, RDFS.subClassOf, core.Intangible) in graph
    for category, kind in [
        (core.Concept, OWL.Class),
        (core.Relation, OWL.ObjectProperty),
        (core.Attribute, OWL.DatatypeProperty),
    ]:
        assert set(graph.objects(category, RDFS.subClassOf)) == {core.Predicate, kind}
    assert (core.has_participant, RDF.type, core.Relation) in graph
    assert (core.name, RDF.type, core.Attribute) in graph
    assert not list(graph.triples((frames.Frame, OWL.equivalentClass, None)))
    assert not list(graph.triples((None, OWL.equivalentClass, frames.Frame)))
    parents = set(graph.objects(frames.Frame, RDFS.subClassOf))
    parents.remove(core.Concept)
    (restriction,) = parents
    assert (restriction, RDF.type, OWL.Restriction) in graph
    prop = graph.value(restriction, OWL.onProperty, any=False)
    value = graph.value(restriction, OWL.hasValue, any=False)
    assert (prop, value) == (RDFS.subClassOf, core.Occurrent)

    graph.add((ex.CommercialTransaction, RDF.type, frames.Frame))
    graph.add((ex.transaction, RDF.type, ex.CommercialTransaction))
    graph.add((ex.Other, RDF.type, core.Concept))
    graph.add((ex.Other, RDFS.subClassOf, core.Occurrent))
    # Materialise just the hasValue implication, then follow subclass paths.
    for frame in list(graph.subjects(RDF.type, frames.Frame)):
        graph.add((frame, prop, value))
    types = RDF.type / (RDFS.subClassOf * "*")
    assert core.Concept in graph.objects(ex.CommercialTransaction, types)
    assert core.Occurrent not in graph.objects(ex.CommercialTransaction, types)
    assert frames.Frame not in graph.objects(ex.Other, types)
    inferred = set(graph.objects(ex.transaction, types))
    assert core.Occurrent in inferred
    assert inferred.isdisjoint({frames.Frame, core.Concept})

    parents = set(graph.objects(frames.Role, RDFS.subClassOf))
    parents.remove(core.Relation)
    (restriction,) = parents
    assert (restriction, RDF.type, OWL.Restriction) in graph
    assert graph.value(restriction, OWL.onProperty, any=False) == RDFS.domain
    assert graph.value(restriction, OWL.hasValue, any=False) == core.Occurrent
    assert not list(graph.triples((frames.binds, None, None)))
    for role in graph.subjects(RDFS.subPropertyOf * "+", frames.core_role):
        assert (role, RDF.type, frames.Role) in graph
    for role in (frames.involved_occurrent, frames.manner, core.caused_by):
        assert (role, RDF.type, frames.Role) in graph
    previous = Graph().parse(ROOT / _release("frames", "5.3")["file"])
    assert set(previous.subject_objects(frames.entailment_profile)) == set(
        graph.subject_objects(frames.entailment_profile)
    )


def test_frame_and_role_projection_in_readme():
    from rdflib import Namespace

    doc = (ROOT / "README.md").read_text().split("## Migrating")[1].split("## Identifiers")[0]
    graph = Graph().parse(data=doc.split("```turtle")[1].split("```")[0], format="turtle")
    projection = graph.query(doc.split("```sparql")[1].split("```")[0])
    ex = Namespace("https://example.org/")
    core = Namespace("https://ontology.isagog.com/core#")
    assert set(projection) == {
        (ex.CommercialTransaction, RDF.type, OWL.Class),
        (ex.CommercialTransaction, RDFS.subClassOf, core.Occurrent),
        (ex.seller, RDF.type, OWL.ObjectProperty),
        (ex.seller, RDFS.domain, core.Occurrent),
    }
    graph += projection.graph
    assert set(graph.objects(ex.seller, RDFS.domain)) == {ex.CommercialTransaction, core.Occurrent}


def test_named_classes_and_properties_are_predicates():
    from rdflib import Namespace

    core = Namespace("https://ontology.isagog.com/core#")
    frames = Namespace("https://ontology.isagog.com/frames#")
    graph = Graph()
    for module, version in [("core", "8.0"), ("frames", "6.0"), ("agents", "4.2")]:
        graph.parse(ROOT / _release(module, version)["file"])

    types = RDF.type / (RDFS.subClassOf * "*")
    categories = {
        OWL.Class: core.Concept,
        OWL.ObjectProperty: core.Relation,
        OWL.DatatypeProperty: core.Attribute,
    }
    for kind, category in categories.items():
        terms = [
            term
            for term in graph.subjects(RDF.type, kind)
            if isinstance(term, URIRef) and str(term).startswith("https://ontology.isagog.com/")
        ]
        assert terms
        for term in terms:
            assert category in set(graph.objects(term, types)), term

    # The concept of concept is a concept; Frame and Role are not frames or roles.
    assert (core.Concept, RDF.type, core.Concept) in graph
    assert (frames.Frame, RDF.type, core.Concept) in graph
    assert (frames.Frame, RDF.type, frames.Frame) not in graph
    assert (frames.Role, RDF.type, frames.Role) not in graph

    # Annotation properties are the critical apparatus, not predicates.
    for term in graph.subjects(RDF.type, OWL.AnnotationProperty):
        assert core.Predicate not in set(graph.objects(term, types)), term
    assert (core.interpretant, RDFS.range, core.Predicate) in graph


def test_sources_of_frame_and_role_membership():
    from rdflib import Namespace

    frames = Namespace("https://ontology.isagog.com/frames#")
    ex = Namespace("https://example.org/")
    graph = Graph().parse(ROOT / _release("frames", "6.0")["file"])

    # Every declaration that can classify a term as a frame or a role.
    sources = {
        (prop, kind, cls)
        for kind in (RDFS.domain, RDFS.range)
        for cls in (frames.Frame, frames.Role)
        for prop in graph.subjects(kind, cls)
    }
    assert {prop for prop, _, _ in sources} == {
        frames.has_role,
        frames.evokes,
        frames.profiles,
        frames.specialises,
        frames.frame_relation,
        frames.precedes_in_scenario,
        frames.typical_purpose,
    }

    # The lexical layer alone classifies frames and roles.
    graph.add((ex.sell, frames.evokes, ex.CommercialTransaction))
    graph.add((ex.sell, frames.profiles, ex.seller))
    for prop, kind, cls in sources:
        pairs = list(graph.subject_objects(prop))
        for subject, obj in pairs:
            graph.add((subject if kind == RDFS.domain else obj, RDF.type, cls))
    assert (ex.CommercialTransaction, RDF.type, frames.Frame) in graph
    assert (ex.seller, RDF.type, frames.Role) in graph
