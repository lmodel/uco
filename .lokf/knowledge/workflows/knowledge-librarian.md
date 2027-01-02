---
type: Service
id: https://w3id.org/lmodel/uco/knowledge/workflows/knowledge-librarian
genre: reference
title: Knowledge Librarian (knowledge-librarian.yaml)
description: "The Knowledge Librarian workflow, `.github/workflows/knowledge-librarian.yaml`: a daily schedule gated to one weekday of the repository's own, and by hand, once `KNOWLEDGE_LIBRARIAN_ENABLED` is true, it runs an agent with the ktl-librarian skill pinned by `.lokf/pyproject.toml` in a read-only job, applies the agent's patch on a separate read-only runner, and opens a review pull request from a job that runs no agent."
resource: .github/workflows/knowledge-librarian.yaml
sources:
  - id: knowledge-librarian.yaml
    resource: .github/workflows/knowledge-librarian.yaml
    title: the header comment, the on key and the jobs
generated:
  by: process:ktl-librarian
  at: "2026-12-29T13:47:08Z"
status: draft
---

# Knowledge Librarian (knowledge-librarian.yaml)

`.github/workflows/knowledge-librarian.yaml` is the workflow named "Knowledge Librarian", a copy of the ktl-sidecar template. Its schedule fires daily at 05:17 UTC, one cron line per weekday, and `earlier`'s first step lets only the line for this repository's own day go ahead: `KNOWLEDGE_LIBRARIAN_DAY` when it names a weekday, else the repository's numeric ID modulo seven. A run a person starts goes ahead on any day. The workflow does nothing until the repository variable `KNOWLEDGE_LIBRARIAN_ENABLED` is `true`.[^knowledge-librarian.yaml]

Six jobs run in order. `earlier`, under a token that can only read pull requests, reads what became of the pull requests this workflow opened before: one still open stops a scheduled run before `refresh`, and one a person closed without merging is read into the record `refresh` does not propose again. `refresh`, in the `knowledge-librarian` Environment and under a read-only token with no git credential on disk, installs the ktl-librarian skill from the `ktl` package `.lokf/pyproject.toml` pins and `.lokf/uv.lock` holds by hash, runs the agent, and hands on the patch file it wrote as an artifact. `apply`, on a runner the agent never shared and still read-only, applies that file with the default branch's pen and toolkit, validates the result and hands `publish` the bundle change as a patch artifact. `publish` alone holds a token that can write code: it pushes the branch and opens the review pull request. `record` and `keep`, both read-only but for `keep`'s commit, write the run's record, which commit it ran on and which checks ran, and commit it to the `knowledge-run-records` branch under `.lokf/runs/`, outside any pull request.

[^knowledge-librarian.yaml]: .github/workflows/knowledge-librarian.yaml, the header comment, the on key and the jobs
