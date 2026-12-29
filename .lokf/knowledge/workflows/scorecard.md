---
type: Service
id: https://w3id.org/lmodel/uco/knowledge/workflows/scorecard
genre: reference
title: Scorecard (scorecard.yml)
description: "The Scorecard workflow, `.github/workflows/scorecard.yml`: on a push to main, a Tuesday 05:17 UTC schedule and by hand, its analysis job runs the OpenSSF Scorecard and publishes the result the README's badge shows, and uploads each finding to the code scanning alerts too."
resource: .github/workflows/scorecard.yml
sources:
  - id: scorecard.yml
    resource: .github/workflows/scorecard.yml
    title: the header comment, the on key and the jobs
generated:
  by: process:ktl-librarian
  at: "2026-12-29T13:47:08Z"
status: draft
---

# Scorecard (scorecard.yml)

`.github/workflows/scorecard.yml` is the workflow named "Scorecard". It runs on a push to `main`, every Tuesday at 05:17 UTC and by hand, and a hand-run dispatch goes ahead only from the default branch.[^scorecard.yml] Its one job, `analysis`, runs within 15 minutes on a GitHub-hosted runner with `security-events: write` and `id-token: write` and no other permission, running no step but checkout, harden-runner and the Scorecard and upload actions, since Scorecard's API accepts a published result only from a run built that way. It publishes the result the README's badge shows, and uploads each finding to the code scanning alerts too.

[^scorecard.yml]: .github/workflows/scorecard.yml, the header comment, the on key and the jobs
