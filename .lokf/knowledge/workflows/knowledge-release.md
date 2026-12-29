---
type: Service
id: https://w3id.org/lmodel/uco/knowledge/workflows/knowledge-release
genre: reference
title: Knowledge Release (knowledge-release.yaml)
description: "The Knowledge Release workflow, `.github/workflows/knowledge-release.yaml`: dispatched with a release's tag, or started by a published release once `KNOWLEDGE_RELEASE_ENABLED` is true, it attaches the bundle zip and the domain schema as `schema-<tag>-uco.yaml`, each with its checksum, an evidence table where the sidecar's report script has that form, and the Copilot skills once `KNOWLEDGE_M365_ENABLED` is also true, when the bundle or the schema changed or `force` is set."
resource: .github/workflows/knowledge-release.yaml
sources:
  - id: knowledge-release.yaml
    resource: .github/workflows/knowledge-release.yaml
    title: the header comment, the on key and the jobs
generated:
  by: process:ktl-librarian
  at: "2026-12-29T13:47:08Z"
status: draft
---

# Knowledge Release (knowledge-release.yaml)

`.github/workflows/knowledge-release.yaml` is the workflow named "Knowledge Release", a copy of the ktl-sidecar template. It runs when dispatched by hand with a `tag`, and on each published release once the repository variable `KNOWLEDGE_RELEASE_ENABLED` is `true`.[^knowledge-release.yaml] Its `pack` job, under a read-only token, validates and packs the bundle zip and the schema copy as `schema-<tag>-uco.yaml`, each with its `.sha256`. It also packs an evidence table, `evidence-<tag>-<name>.tsv`, from `knowledge-report.sh evidence` where the sidecar's script has that form, and one Copilot skill zip per instructions file under `.lokf/m365/` once `KNOWLEDGE_M365_ENABLED` is also `true`. It skips a release whose bundle and schema match the last one, unless `force` is set. Its `attach` job alone can write: it attaches the assets and their build-provenance attestations to the release.

[^knowledge-release.yaml]: .github/workflows/knowledge-release.yaml, the header comment, the on key and the jobs
