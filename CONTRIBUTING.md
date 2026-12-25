# Contributing

Submit a project, update an entry, or report a broken link with a pull request.
Self-submissions are welcome. There are no star thresholds, release badges, or
paid listings.

## What belongs here

Every entry must help people run, use, evaluate, or maintain AI on their own
hardware, whether a personal computer or a self-hosted cluster. Skills and MCP
servers belong when they support that workflow; running a local process alone
does not make a cloud service a local AI tool.

Every new submission must meet seven acceptance criteria:

1. **Working open-source code in the canonical repository.** The linked GitHub
   repository must contain working source code for the listed capability.
   Closed-source issue stubs, zero-code SaaS connector manifests, and truncated
   one-way private export drops do not qualify.
2. **Direct local-AI execution or local-runtime integration.** `local` entries
   must run model inference, multimodal processing, or local AI cluster and
   systems workloads in their own code rather than serving non-AI HTTP apps or
   defaulting to scripted mock replies. `local-client`, `skills`, and `mcp`
   entries must implement and document a dedicated workflow against local model
   servers, local weights, or local AI hardware in their own repository,
   including reproducible setup such as key-free endpoints and browser CORS
   configuration where needed. Cloud-first chat frontends with a token
   `localhost` or Ollama preset, scripted mock defaults, generic prompt packs,
   cloud-vendor CLI wrappers, external-CLI task wrappers, and cloud-only service
   connectors do not qualify.
3. **Runnable distribution without mandatory cloud sign-in.** Projects must
   provide human-reproducible setup steps and ship a tagged release, published
   package, or source build on a stable toolchain. Version `0.0.0` stubs,
   simulator mockups, unreleased compiler prerequisites, and setups that
   delegate installation to a coding agent do not qualify. Official builds for
   `local` and `local-client` tools must work against a local model endpoint
   without mandatory cloud sign-in or license-server activation calls.
4. **Fourteen-day public commit history.** New submissions need at least 14 days
   of public commit history across multiple UTC days before submission. Same-day
   or single-weekend code drops do not qualify.
5. **Top-level OSI-approved license and clean provenance.** Repositories must
   carry a top-level OSI-approved `LICENSE`, `LICENCE`, or `COPYING` file
   covering all first-party code directories, with clean dataset and weight
   provenance. `license.spdx` must be a non-deprecated OSI-approved SPDX
   identifier or `AND`/`OR`/`WITH` expression, never `null`, subdirectory-only,
   or a non-OSI source-available license such as FSL, BUSL, or SSPL. Optional
   third-party weights with non-commercial terms must be opt-in and disclosed in
   `limitations`. Projects whose sole required default model is restricted to
   non-commercial research use, or that re-host restricted third-party weights
   without clear redistribution rights, do not qualify.
6. **Companion-repo consolidation, tested tags, and shared taxonomy IDs.**
   Single-author or single-board micro-utilities and host scripts belong in one
   entry unless each repository ships independent releases, CI, and external
   adoption. Record `platforms` and `hardware` tags only for physically tested
   targets, and add a taxonomy ID only when at least two qualifying entries
   share it.
7. **Commit-pinned raw evidence and safe benchmark defaults.** GitHub file
   evidence and `license.url` must use lowercase 40-hex commit-pinned
   `raw.githubusercontent.com` URLs without query strings, fragments, or path
   traversal. `sources` must include at least one canonical repository-pinned
   raw file and must not duplicate `license.url`. Back core claims with
   repository-pinned files rather than ephemeral external pages, and sandbox
   code-running benchmarks or gate host execution behind an explicit opt-in
   flag.

State preview caveats, model restrictions, telemetry, update checks, network
exposure, permissions, and third-party weight limits in a nonempty `limitations`
array. Listings are not endorsements, security audits, or runtime
certifications.

### What a good submission looks like

Keep the PR diff scoped to the new or updated project record, one
`changelog.d/<slug>.json` fragment, and regenerated `README.md` and
`data/catalog.json` outputs. Leave untested `platforms` and `hardware` arrays
empty rather than guessing, and disclose ownership or affiliation in the PR
body.

Reference records:
[`data/projects/ax-engine-sglang.json`](data/projects/ax-engine-sglang.json)
(`local` inference),
[`data/projects/knovum.json`](data/projects/knovum.json) (`local` application),
and [`data/projects/cocoindex-code.json`](data/projects/cocoindex-code.json)
(`local-client` MCP server).

## Add or update an entry

1. Copy [`examples/project.json`](examples/project.json) to
   `data/projects/<project-id>.json`, or edit an existing record.
2. Fill in a lowercase hyphenated ID, the canonical repository URL, and existing
   IDs from [`data/taxonomy.json`](data/taxonomy.json) unless at least two
   qualifying entries share a new ID. See
   [`docs/catalog-format.md`](docs/catalog-format.md) for field constraints.
3. Read the cited upstream docs, add lowercase 40-hex commit-pinned
   `raw.githubusercontent.com` sources with notes explaining what each supports,
   avoid duplicating `license.url` in `sources`, and set `last_reviewed` to the
   actual UTC review date.
4. Add a fragment at `changelog.d/<slug>.json` and leave
   [`CHANGELOG.md`](CHANGELOG.md) untouched on pull request branches:

   ```json
   {
     "section": "Added",
     "entry": "[Example Project](https://github.com/example/project), short summary of what it does locally."
   }
   ```

   Describe catalog changes rather than upstream releases, and explain removals.
   Maintainers compile fragments into [`CHANGELOG.md`](CHANGELOG.md) with
   `python3 scripts/catalog.py changelog --by-commit-date` (or
   `--week YYYY-MM-DD`, with `--dry-run` to preview). Use
   `python3 scripts/catalog.py remove <id>... --reason "..."` to delete an entry
   while pruning `data/health.json`, writing a `Removed` fragment, and
   re-rendering outputs. See
   [changelog fragment rules](docs/catalog-format.md#changelog-fragments).
5. Run these checks with Python 3.11 or newer (standard library only):

   ```sh
   python3 scripts/catalog.py render
   python3 scripts/catalog.py verify
   ```

   `catalog.py render` updates `README.md` and `data/catalog.json`.
   `catalog.py verify` runs `catalog.py check`, unit tests, and available local
   linters (`markdownlint-cli2`, `typos`, `lychee`). Pass `--strict` to fail if
   an optional tool is missing, or `--skip-external` to run Python checks only.
   `make verify` runs the same command.
6. Open a PR with the record, fragment, regenerated `README.md`, and
   `data/catalog.json`. Use the PR template to explain the use case, evidence,
   limitations, and affiliation.

Do not edit `data/catalog.json` or the README block between
`<!-- catalog:start -->` and `<!-- catalog:end -->` by hand. If you cannot run
the commands, open the PR anyway and say so; a maintainer can generate and
verify the outputs before merge.

## Checks and review

CI runs catalog validation, including `catalog.py check --base-ref <base-sha>`
on pull requests to enforce the shared taxonomy rule, unit tests, Markdown
linting, spelling, and offline link checks. Local equivalents:

```sh
npx --yes markdownlint-cli2@0.18.1
typos
lychee --offline --include-fragments './**/*.md'
```

Use `python3 scripts/catalog.py status` for an offline hygiene report and
`python3 scripts/audit.py --base-ref <base-sha>` for live GitHub PR triage
(14-day commit history, root `LICENSE`/`NOTICE`, release tags, pinned SHA
drift, staleness, and companion-repo signals). Pass `--offline` to skip GitHub
API calls.

Typos and Lychee versions are pinned in
[the workflow](.github/workflows/checks.yml); match those versions locally when
reproducing CI. Add a technical term to `.typos.toml` only when it is correct;
never ignore an entire document to silence a typo.

On pull requests, `Upstream links` runs an advisory check on remote links from
changed project records, changed changelog fragments, and changed manual
documentation sections, skipping unchanged generated catalog blocks and no-op
runs. Timeouts, authentication gates, and rate limits can make working links
look broken, so reviewers inspect the report. Push, weekly, and manual runs on
`main` check the whole catalog and documentation, and broken links fail those
runs. Fix a moved link or note the investigation instead of deleting a useful
entry after one timeout.

Remote checks use [`.lychee.toml`](.lychee.toml). Pinned GitHub blob URLs
remap to the same commit and path on `raw.githubusercontent.com` without query
strings or line fragments, and `github.com` repository and commit links
authenticate with the workflow's read-only token so missing targets and server
errors still fail full scans on `main`.

Passing CI does not prove factual accuracy. Reviewers check:

- Does the project meet all seven acceptance criteria and serve a distinct use case?
- Do repository-pinned upstream files support the description and compatibility?
- Are model, hardware, maturity, privacy, host-execution, and licensing limits visible?
- Are the diff and generated outputs limited to the intended entry?

Maintainers make the final inclusion decision using the same bar for their own
projects. CI never installs submitted projects.

An active `Protect main` ruleset requires pull requests, resolved review
threads, and passing `Catalog / ubuntu-latest / Python 3.11`,
`Catalog / windows-latest / Python 3.13`, and `Documentation` checks before
merge, while keeping `Upstream links` advisory on pull requests. Because
`health.yml` uses `GITHUB_TOKEN` to open and verify routine refreshes,
required approving reviews stay at zero and maintainers enforce human review
manually; see the
[token and ruleset decision](docs/maintenance.md#token-and-ruleset-decision).

## Review dates and repository observations

Set `last_reviewed` only after reading the cited upstream sources. Automated
observations live in `data/health.json`. Contributors adding a new entry do not
edit `data/health.json`; removing an entry or changing its `repository` URL
requires removing the stale key (handled automatically by `catalog.py remove`)
because validation rejects orphaned or mismatched keys.

Routine weekly health PRs update `data/health.json`, `data/catalog.json`, and
`README.md` without changelog fragments and are verified for manual merge under
the
[health safety gate](docs/maintenance.md#health-safety-gate-for-routine-refreshes).
Flagged snapshots stay open for review. See
[maintenance](docs/maintenance.md) for snapshot fields, local refresh commands,
and workflow permissions.

## Contributor licensing

Original catalog and documentation contributions are dedicated under
[CC0-1.0](LICENSE). Contributions to `scripts/` and `.github/workflows/` use
the [MIT license](scripts/LICENSE). There is no contributor license agreement.
Write short original summaries and link to evidence instead of copying upstream
docs. Upstream software and model licenses do not change when listed here.
