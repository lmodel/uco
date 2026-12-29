---
type: Service
id: https://w3id.org/lmodel/uco/knowledge/workflows/codeql
genre: reference
title: CodeQL (codeql.yml)
description: "The CodeQL workflow, `.github/workflows/codeql.yml`: on a push to main, every pull request, a Wednesday 03:41 UTC schedule and by hand, its analyze job scans the repository's GitHub Actions, JavaScript/TypeScript and Python with CodeQL, with no build, and uploads each finding to the code scanning alerts."
resource: .github/workflows/codeql.yml
sources:
  - id: codeql.yml
    resource: .github/workflows/codeql.yml
    title: the header comment, the on key and the jobs
generated:
  by: process:ktl-librarian
  at: "2026-12-29T13:47:08Z"
status: draft
---

# CodeQL (codeql.yml)

`.github/workflows/codeql.yml` is the workflow named "CodeQL". It runs on a push to `main`, on every pull request, every Wednesday at 03:41 UTC and by hand.[^codeql.yml] Its one job, `analyze`, runs within 30 minutes for each of three languages in a matrix, `actions`, `javascript-typescript` and `python`, each read without building or running it. It holds `contents: read` and `security-events: write`, and uploads each finding to the code scanning alerts under a category named for its language.

[^codeql.yml]: .github/workflows/codeql.yml, the header comment, the on key and the jobs
