# Project submission or update

## Project or change

What does this help someone do with local AI? State whether it runs local model
workloads directly (`local`) or integrates with local model servers, weights, or
hardware (`local-client`, `mcp`, `skills`).

## Evidence and limitations

Link to commit-pinned upstream documentation supporting the description,
platforms, hardware, compatibility, and license. Note preview status, model or
memory limits, telemetry, update checks, third-party weight licenses, host
execution, and OS permissions.

## Affiliation

Do you maintain, work on, or have a commercial connection to this project?
Self-submissions are welcome; disclose the connection here.

## Checklist

- [ ] Read [CONTRIBUTING.md](../CONTRIBUTING.md#what-belongs-here) and confirmed Criteria 1 to 7.
- [ ] Canonical public GitHub repository with working open-source code, direct local-AI workflow, runnable setup without mandatory cloud sign-in, and 14+ days of commit history across multiple UTC days (Criteria 1 to 4).
- [ ] Top-level OSI-approved `LICENSE`, `LICENCE`, or `COPYING` file with valid SPDX ID or expression, clean weight provenance, and commit-pinned `license.url` (Criterion 5).
- [ ] Physically tested `platforms` and `hardware` tags, consolidated companion repos, and shared taxonomy IDs (Criterion 6).
- [ ] Commit-pinned `raw.githubusercontent.com` `sources` (without duplicating `license.url`), sandboxed or opt-in host execution for benchmarks, and honest `limitations` (Criterion 7).
- [ ] Set `last_reviewed` to the actual UTC review date after reading the cited sources.
- [ ] Added a `changelog.d/<slug>.json` fragment and left `CHANGELOG.md` untouched (skip for health-only refreshes).
- [ ] Ran `python3 scripts/catalog.py render` and `python3 scripts/catalog.py verify`, or noted why not.
- [ ] Agreed to the [contributor licensing terms](../CONTRIBUTING.md#contributor-licensing).
