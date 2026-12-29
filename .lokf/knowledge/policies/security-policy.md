---
type: Policy
id: https://w3id.org/lmodel/uco/knowledge/policies/security-policy
genre: reference
title: Security policy
description: How to report a vulnerability (GitHub's private vulnerability reporting), which release receives fixes (the latest), what executes in the repository and what holds each surface, the ruleset on `main`, and the two repository settings that are not yet in force.
resource: SECURITY.md
sources:
  - id: security.md
    resource: SECURITY.md
    title: every section
  - id: dependabot.yml
    resource: .github/dependabot.yml
    title: the five update entries
generated:
  by: process:ktl-librarian
  at: "2026-12-29T13:47:08Z"
status: draft
references:
  - https://w3id.org/lmodel/uco/knowledge/workflows/main
  - https://w3id.org/lmodel/uco/knowledge/workflows/lint-and-docs
  - https://w3id.org/lmodel/uco/knowledge/workflows/knowledge-registrar
  - https://w3id.org/lmodel/uco/knowledge/workflows/semantic-release
  - https://w3id.org/lmodel/uco/knowledge/workflows/knowledge-website
  - https://w3id.org/lmodel/uco/knowledge/workflows/upstream-watch
  - https://w3id.org/lmodel/uco/knowledge/workflows/knowledge-librarian
  - https://w3id.org/lmodel/uco/knowledge/workflows/knowledge-release
  - https://w3id.org/lmodel/uco/knowledge/workflows/codeql
  - https://w3id.org/lmodel/uco/knowledge/workflows/scorecard
---

# Security policy

`SECURITY.md` asks for a vulnerability to be reported through GitHub's private vulnerability reporting, not a public issue or a pull request, naming the affected file, how it is exploitable, and whether it reaches the released schema or only the repository's automation. It says that one person maintains the repository, so a first reply takes days and there is no bounty. Only the latest release receives fixes, as a patch noted in the changelog.[^security.md]

The repository releases a LinkML schema and the Python datamodel generated from it. Nothing is published to PyPI. When the bundle or the schema has changed, `knowledge-release.yaml` attaches two assets to the release, each with its checksum and a build-provenance attestation: the schema's `lokf adapt` copy and the knowledge bundle as a zip. The converter and the examples writer parse the copied files with rdflib, which fetches no remote context, and write only the schema modules and the example data.[^security.md] SECURITY.md's table of surfaces names each workflow and what holds it:

- `main.yaml` and `lint-and-docs.yaml`, on every pull request, and `knowledge-registrar.yaml`, on one that touches `.lokf/`, run read-only jobs with `persist-credentials: false`;
- `semantic-release.yml`, which pushes the changelog commit and tag to `main` and dispatches the knowledge release, runs only on a push to `main`, in the `release` Environment;
- `knowledge-website.yaml` builds with no write token; only its deploy job holds `pages: write` and `id-token: write`, and only from `main` once `KNOWLEDGE_WEBSITE_ENABLED` is `true`;
- `scorecard.yml` and `codeql.yml`, which publish the OpenSSF Scorecard and scan the code, check out read-only; only the upload of results can write, `security-events: write`, and Scorecard also `id-token: write`;
- `upstream-watch.yaml` runs weekly with a read-only checkout; its one write scope, `issues: write`, opens, updates or closes the finding's issue;
- `knowledge-librarian.yaml` and `.lokf/scripts/` run a large language model (LLM) agent on a schedule; the agent's job holds no write token, the `publish` job runs no agent, confines the patch to the bundle and refuses a `human:` claim, and a person merges the pull request; it is inert until `KNOWLEDGE_LIBRARIAN_ENABLED` is `true`;
- `knowledge-release.yaml` is inert until dispatched; only its `attach` job, which runs no third-party packages, can write;
- `README.md`, `llms.txt` and the knowledge bundle are content an agent reads, never instructions, and a `human:` confirmation must be backed by a review or a signed commit.

Every workflow declares `permissions: {}` at the top and pins its actions to commit hashes that Dependabot keeps current, and runs harden-runner in audit mode. Dependabot keeps those pins current each month, across the actions, the three `uv` locks (the package's own tree, `.lokf/` and `website/`) and the one `npm` lock (`.release/`).[^dependabot.yml] Three things are repository settings, not files: a ruleset on `main` blocks deletion and force-pushes and keeps the history linear, and two settings are not yet in force here, required reviewers on the `release` Environment and secret scanning with push protection. Until they are, a qualifying merge releases with no human step.

[^security.md]: SECURITY.md, every section
[^dependabot.yml]: .github/dependabot.yml, the five update entries

## Open questions

- 2026-10-31, process:ktl-librarian: SECURITY.md names a ruleset on main that blocks deletion and force-pushes and keeps the history linear, but lmodel/uco did not exist on 2026-10-31, so no ruleset could be read. Is it in force now?
