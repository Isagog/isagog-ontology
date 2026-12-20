# Contributing

## Working with the ontologies

The authoritative Turtle sources live in `ontologies/`. The catalog
(`catalog.json`) records release identities, source paths, imports and
checksums. Archived sources, including historical `frame` versions, are under
`ontologies/legacy/`; the active frames ontology uses `ontologies/frames/`.

Published ontology versions are immutable. Prepare a new version for any
change to a released Turtle document, then add it to the catalog with its
checksum. Preserve existing download URLs when moving source files;
`archive_path` records an explicit historical export path.

A license change requires a separate review of rights and release scope.
Keep the declared license consistent across Turtle metadata, notices, the
catalog and package metadata. A new release or identifier does not revoke
permissions already granted for earlier material.

## Checks

```sh
uv sync --locked
uv run pytest
uv run ruff check python tests
uv build
```

The tests check every catalog entry against its Turtle document (checksum,
ontology and version IRIs, imports, license) and the invariants of past
migrations.

## Publication

The Turtle documents are served at their IRIs on https://ontology.isagog.com,
which is built from this repository's releases.

The Python package includes the source Turtle files and the catalog. Its
version is independent of ontology version numbers. To publish a release,
tag the verified commit with `ontologies-v<bundle-version>`; the tag must
match the package and catalog versions. In the same commit, update
`version` and `date-released` in `CITATION.cff`, and the versions and
release tag in the README; the tests check both. The release workflow
publishes the wheel and sdist.
