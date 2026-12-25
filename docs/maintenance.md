# Review dates and repository health

The catalog tracks two separate kinds of dates:

- **Documentation reviewed.** `last_reviewed` in a project record. A human read
  the cited upstream sources on that date. It is not a runtime test.
- **Repository checked.** Dated GitHub metadata observations in
  [`data/health.json`](../data/health.json). These never update `last_reviewed`.

`last_push` is GitHub's repository-level `pushed_at`, which advances on any
branch or tag push including unmerged bot branches. `last_default_branch_commit`
tracks the latest commit on the upstream default branch. The README category
table displays `last_default_branch_commit` (falling back to `last_push`),
prints both dates in category notes when they differ, and flags `Not checked
yet`, `Unavailable`, `Check failed`, `Archived`, `Disabled`, or `Redirected`
without repeating healthy boilerplate. [`data/catalog.json`](../data/catalog.json)
embeds each matching `health` object plus computed `health_flags`.

Neither timestamp establishes human documentation review, active maintenance,
security, quality, or compatibility, and inactivity does not prove abandonment.
`archived` and `disabled` are GitHub flags, not catalog removal decisions.

## Snapshot format

`data/health.json` is keyed by catalog project ID. Unknown or misspelled fields
fail validation.

| Field | Meaning |
| --- | --- |
| `repository` | Requested catalog URL. `catalog.py` rejects unknown or removed IDs and URL mismatches; missing entries stay allowed until refreshed, and `health.py` prunes stale keys. |
| `checked_at` | Latest check-attempt date, `YYYY-MM-DD` in UTC. |
| `status` | `reachable`, `unavailable`, or `check-failed`. |
| `detail` | Short failure explanation, or `null` after success. |
| `last_successful_check` | Date the retained public metadata was fetched, or `null` if never observed. |
| `canonical_repository` | GitHub's reported URL, or `null` before a successful check. A changed URL flags a redirect for review. |
| `archived` | GitHub's archived flag, or `null` before a successful check. |
| `disabled` | GitHub's disabled flag, or `null` before a successful check. |
| `last_push` | GitHub's `pushed_at` UTC timestamp, or `null` if absent or never observed. |
| `last_default_branch_commit` | Latest commit UTC timestamp on `default_branch`, or `null` if unavailable, empty, disabled, or never observed. |

- `reachable`: the API returned valid public metadata. Not an install or runtime
  test.
- `unavailable`: HTTP 404, 410, or 451, or a repository reported private. Does
  not prove deletion.
- `check-failed`: authentication, rate-limit, server, network, TLS, or
  malformed-response failures.

Failed or unavailable checks preserve prior successful public metadata and its
date, labeled as retained in the README. Private metadata is never copied into
the snapshot, even if a local token can read it. Entries without an observation
show "not checked yet."

## Local refresh

Run a refresh only when network access is authorized. It reads public GitHub
REST API metadata, not upstream source code or setup commands:

```sh
python3 scripts/health.py
python3 scripts/catalog.py render
python3 scripts/catalog.py verify
```

`--summary-file <path>` writes a Markdown summary of status counts, flagged
entries, newly observed or removed IDs, and informational >90-day quiet
projects. Use `python3 scripts/catalog.py status` for offline hygiene triage,
`python3 scripts/audit.py` for offline or live compliance checks, and
`python3 scripts/catalog.py remove <id>... --reason "..."` to delete an entry
along with its `data/health.json` key, `Removed` fragment, and rendered outputs.

Requires Python 3.11+ and the standard library only. `GH_TOKEN` or
`GITHUB_TOKEN` supplies an optional token for rate limits; never commit
credentials. Requests stay on `api.github.com` including redirects, and TLS
verification stays on. Configure a trusted CA bundle via `SSL_CERT_FILE` rather
than disabling certificate verification.

The collector updates `checked_at` even on failures and exits 0 after writing
a valid snapshot; inspect status counts and the diff. Invalid catalog/snapshot
data or a failed write stops the refresh, and the snapshot is replaced
atomically. Removed or repointed URLs do not inherit unrelated observations, and
`health.py` prunes stale keys.

## Weekly workflow

[`health.yml`](../.github/workflows/health.yml) runs on Mondays at 07:43 UTC or
by manual dispatch on the default branch. It uses pinned actions, generates a PR
summary with `scripts/health.py --summary-file`, and proposes only
`data/health.json`, `data/catalog.json`, and generated `README.md` on
`automation/catalog-health`. It never removes entries or edits `last_reviewed`.

The bot uses `GITHUB_TOKEN` with `contents`, `pull-requests`, and `actions`
write permissions. Repository settings must let Actions open pull requests.
Because `GITHUB_TOKEN` PRs do not trigger `pull_request` workflows
automatically, `health.yml` dispatches `checks.yml` against
`automation/catalog-health` whenever an open health PR exists, including
same-day reruns after transient CI failures. The weekly full upstream-link scan
remains separate.

### Health safety gate for routine refreshes

The default-branch workflow waits for the exact CI run ID returned by the
dispatch API instead of relying on `workflow_run` events, which GitHub
suppresses for bot-triggered activity, then runs
`scripts/merge_health.py --verify-only`. The gate passes only when all of these
hold:

- The PR belongs to `github-actions[bot]`, targets the default branch, and uses
  `automation/catalog-health` in this repository, not a fork.
- `Catalog / ubuntu-latest / Python 3.11`,
  `Catalog / windows-latest / Python 3.13`, and `Documentation` passed on the
  exact PR head commit, and every job in the dispatched run succeeded.
  `Upstream links` is advisory on `automation/catalog-health` so third-party
  timeouts do not block routine snapshots.
- The head includes the current default branch and changes only
  `data/health.json`, `data/catalog.json`, and `README.md` as `100644` regular
  files, with `data/health.json` changed. Both `README.md` and
  `data/catalog.json` must match regeneration from the trusted default-branch
  code, catalog, and manual README sections.
- The snapshot covers every catalog entry with a successful check dated today in
  UTC, with no archived, disabled, or redirected repositories.

The gate reads candidate files as data; it never checks out or runs code
from the bot branch. It re-checks the head against the tested commit and leaves
a verified PR ready for one-click manual merge when all checks pass. Flagged
snapshots, unexpected diffs, or failed CI fail the workflow so they stand out
for review. `scripts/merge_health.py` without `--verify-only` retains the merge
step if a GitHub App is ever configured. Project submissions stay manual.

### Token and ruleset decision

- **Decision.** Keep `.github/workflows/health.yml` on the built-in
  `GITHUB_TOKEN` running `scripts/merge_health.py --verify-only`, and keep
  `required_approving_review_count` at `0` in the `Protect main` ruleset rather
  than running a custom GitHub App.
- **Trade-offs.** `Protect main` requires PR-attached status checks and
  `require_extra_approval_for_unattributed_changes`, which `GITHUB_TOKEN` cannot
  satisfy on pull requests it opened, and `github-actions[bot]` cannot join
  ruleset `bypass_actors`. Running `--verify-only` avoids GitHub App
  registration and private-key rotation while keeping scheduled runs green for
  routine snapshots (one manual click to merge). Maintainers enforce human
  review manually on project, script, workflow, and documentation PRs, while
  `Protect main` blocks direct pushes, force-pushes, branch deletion,
  unresolved review threads, and failing status checks.
- **Condition to revisit.** Revisit adding a repository-scoped GitHub App in
  `bypass_actors`, removing `--verify-only`, and raising
  `required_approving_review_count` to `1` if unattended merging or a second
  maintainer with merge permissions is needed.

Review flagged repositories and failed checks before accepting a snapshot.
Corrections and removals require a separate PR with commit-pinned evidence and
a `changelog.d/<slug>.json` fragment (see
[changelog fragments](catalog-format.md#changelog-fragments)). Routine
health-only PRs omit changelog fragments so the merge gate stays scoped to
`data/health.json`, `data/catalog.json`, and `README.md`.
