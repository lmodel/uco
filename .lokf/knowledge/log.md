# Change Log

## 2026-12-29

* **Added**: CodeQL (codeql.yml), from `.github/workflows/codeql.yml`. The knowledge sources map counted nine workflow files; `.github/workflows/` now holds eleven, and this is one of the two it left uncounted.
* **Added**: Scorecard (scorecard.yml), from `.github/workflows/scorecard.yml`. The other of the two workflow files the knowledge sources map's old count of nine left out.
* **Changed**: Generated artefacts now names `project/rdf/` and `project/linkml/`, from `just gen-rdf` and `just gen-merged-schema`; `project.justfile` added them (CHANGELOG [0.4.0], 2026-11-07), and `gen-project` still does not write them.
* **Changed**: the source map now counts eleven files in `.github/workflows/` and eleven `workflows/` concepts, `codeql.yml` and `scorecard.yml` among them, and lists `project.justfile` among generated artefacts' sources.
* **Changed**: Knowledge Registrar's schedule is 06:17 UTC, not 06:00, and its pull-request trigger also watches its own workflow file.
* **Changed**: Knowledge Release also packs an evidence table when the sidecar's report script supports it, and packs the Copilot skills only once `KNOWLEDGE_M365_ENABLED` is true, which the body did not say.
* **Changed**: the uco-copy job's permissions now include `actions: read`, beside `contents: read` and `issues: write`.
* **Changed**: README.md no longer has an Influences section or any mention of lmodel/spdx or lmodel/slsa as influences, so that claim is dropped; nothing in the repository now states what replaced it.
* **Rewrite**: Knowledge Librarian's schedule is daily at 05:17 UTC gated to one weekday, not weekly at 05:00; the skill is pinned by `.lokf/pyproject.toml`, not a `TRUST_LADDER_SKILLS_REF` variable; and the workflow has six jobs, `earlier`, `refresh`, `apply`, `publish`, `record` and `keep`, not three.
* **Rewrite**: SECURITY.md's table of surfaces now names eight rows, including `scorecard.yml`/`codeql.yml` and `knowledge-librarian.yaml`, which the body left out, and now says `knowledge-release.yaml` attaches two assets, not three: it names no Microsoft 365 Copilot skill zip. Dependabot now has five entries, three `uv` ecosystems and one `npm` one, not two of each. The body now cites each named workflow as a typed relation.
* **Changed**: Cut a release now names `semantic-release.yml` as a typed relation; its own body already said that workflow carries out the playbook's last step.
* **Changed**: Update the upstream pins now names Upstream watch as a typed relation; its own body already said to read the issue that workflow opened.
* **Changed**: Documentation site now names Knowledge website as a typed relation; its own body already said that workflow builds and publishes it.
* **Changed**: Semantic release now names Knowledge Release as a typed relation; its own body already said the release job dispatches it.
* **Changed**: License and attribution now names the UCO and lmodel/collections concepts as typed relations; its own body already gave each one's licence position.

## 2026-11-15

* **Changed**: sources and text follow the move of `.github/release` to `.release`.
* **Changed**: The concepts that state the project's Python floor or its test matrix say 3.11, since the project no longer supports Python 3.10.
* **Changed**: The knowledge website workflow and the documentation site describe the Hugo build that replaced the Astro one.
* **Changed**: The concepts that cite the knowledge website describe the Hugo site that replaced the Astro one, set by `website/site.toml`.

## 2026-11-06

* **Changed**: `lokf.yaml` and `uco.yaml` moved into `.lokf/schema/`, where KTL v0.62.0 keeps a sidecar's schema files, and the concepts that name them follow.

## 2026-11-01

* **Prose**: reworded 6 concept bodies in plain English. No fact, link, number or frontmatter changed.

## 2026-10-31

* **Changed**: Element names now cites lmodel/collections' module for CO's names.
* **Added**: lmodel/collections module, from `src/uco/schema/collections/collections.yaml` and `tests/test_collections_import.py`.
* **Changed**: the Collections Ontology concept now says the schema imports lmodel/collections' module, and gives CO's licence position as NOTICE states it.
* **Changed**: UCO LinkML schema now names fifteen modules and lmodel/collections' module in place of `uco_co`, with the converter's new counts.
* **Changed**: Element names now gives lmodel/collections' names for CO's terms, `co_index` among them.
* **Changed**: Scope and influences now says the schema imports lmodel/collections for CO's terms.
* **Changed**: License and attribution now names the lmodel/collections module and CO's licence position, as NOTICE gives them.
* **Changed**: Test data and tests now names `tests/test_collections_import.py` and the check against lmodel/collections' copy.
* **Changed**: The UCO converter now writes fifteen modules and reads lmodel/collections' module for CO's terms.
* **Changed**: Generated artefacts now counts 427 Java classes, with lmodel/collections' classes.
* **Changed**: the source map now names the vendored lmodel/collections module and its test.
* **Changed**: the test data holds 19 counter-examples, with a lower bound and a union of datatypes added.
* **Changed**: the security policy names the three assets a release carries, as SECURITY.md now does.
* **Prose**: reworded 10 concept bodies in plain English. No fact, link, number or frontmatter changed.
* **Changed**: The Unified Cyber Ontology (UCO), its footnote's address in angle brackets, as Markdown linters ask.
* **Added**: Knowledge sources map, the librarian's scrape map, from the repository's tree.
* **Added**: UCO LinkML schema, from `src/uco/schema/uco.yaml`.
* **Added**: The UCO 1.5.0 copy, from `src/uco/schema/upstream`.
* **Added**: Generated artefacts, from `project`.
* **Added**: Test data and tests, from `tests`.
* **Added**: The UCO converter (uco_to_linkml.py), from `scripts/uco_to_linkml.py`.
* **Added**: The examples writer (uco_examples.py), from `scripts/uco_examples.py`.
* **Added**: The upstream watch script (check_upstream_release.py), from `scripts/check_upstream_release.py`.
* **Added**: The Unified Cyber Ontology (UCO), from <https://github.com/ucoProject/UCO/releases/tag/1.5.0>.
* **Added**: The Collections Ontology (CO), from <https://github.com/collections-ontology/collections-ontology>.
* **Added**: Scope, influences and mappings, from `README.md`.
* **Added**: Element names and the shared namespace, from `src/uco/schema/uco.yaml`.
* **Added**: The schema's form and UCO's JSON-LD, from `docs/about.md`.
* **Added**: UcoThing, from `src/uco/schema/uco_core.yaml`.
* **Added**: UcoObject, from `src/uco/schema/uco_core.yaml`.
* **Added**: Facet, from `src/uco/schema/uco_core.yaml`.
* **Added**: ObservableObject, from `src/uco/schema/uco_observable.yaml`.
* **Added**: Open vocabulary, from `src/uco/schema/uco_vocabulary.yaml`.
* **Added**: Regenerate and test after a change, from `CONTRIBUTING.md`.
* **Added**: Cut a release, from `CONTRIBUTING.md`.
* **Added**: Update the upstream pins, from `scripts/check_upstream_release.py`.
* **Added**: Validate data against the schema, from `docs/index.md`.
* **Added**: Security policy, from `SECURITY.md`.
* **Added**: AI covenant, from `AI_COVENANT.md`.
* **Added**: License and attribution, from `NOTICE`.
* **Added**: Documentation site, from `website`.
* **Added**: Build and test (main.yaml), from `.github/workflows/main.yaml`.
* **Added**: Lint & docs (lint-and-docs.yaml), from `.github/workflows/lint-and-docs.yaml`.
* **Added**: Semantic release (semantic-release.yml), from `.github/workflows/semantic-release.yml`.
* **Added**: Upstream watch (upstream-watch.yaml), from `.github/workflows/upstream-watch.yaml`.
* **Added**: Knowledge Librarian (knowledge-librarian.yaml), from `.github/workflows/knowledge-librarian.yaml`.
* **Added**: Knowledge Registrar (knowledge-registrar.yaml), from `.github/workflows/knowledge-registrar.yaml`.
* **Added**: Knowledge Release (knowledge-release.yaml), from `.github/workflows/knowledge-release.yaml`.
* **Added**: Knowledge sync (knowledge-sync.yaml), from `.github/workflows/knowledge-sync.yaml`.
* **Added**: Knowledge website (knowledge-website.yaml), from `.github/workflows/knowledge-website.yaml`.
* **Removal**: Example Service A, the sidecar's placeholder, now that real concepts stand in its place.
* **Removal**: Example Service B, the sidecar's placeholder, now that real concepts stand in its place.
* **Question**: Security policy, whether the ruleset on main that SECURITY.md names is in force; the repository did not exist yet to read it from.
* **Initialization**: Scaffolded the LOKF bundle for uco with placeholder
  services. Real concepts to follow.
