# Catalog format

Each project is a JSON object in `data/projects/<id>.json`. The validator in
[`scripts/catalog.py`](../scripts/catalog.py) enforces this schema and renders
both `README.md` and [`data/catalog.json`](../data/catalog.json). Start from
[`examples/project.json`](../examples/project.json) and pick controlled
vocabulary IDs from [`data/taxonomy.json`](../data/taxonomy.json).

## Fields

All 14 fields are required. Unknown fields, stray non-`.json` files, and
subdirectories inside `data/projects/` fail validation.

| Field | Meaning |
| --- | --- |
| `id` | Unique lowercase hyphenated slug matching the filename. |
| `name` | Upstream project name, at most 80 characters. Include a repository alias when it helps discovery. |
| `repository` | Canonical `https://github.com/owner/repo` URL without case-insensitive `.git`, path traversal, trailing slash, query, or fragment. |
| `description` | Original factual single-sentence summary, 15 to 180 characters, ending with `.` (not `..`), without bare URLs, Markdown links, images, or leading list markers. |
| `category` | One primary category ID from `data/taxonomy.json`. |
| `use_cases` | Nonempty array of task IDs from `data/taxonomy.json`. |
| `platforms` | Physically tested OS IDs. Must be nonempty when `hardware` is nonempty. Explain split client/server roles in `limitations`. |
| `hardware` | Physically tested hardware IDs. `dgx-spark` requires `linux`; `apple-silicon` requires a compatible OS such as `macos` or `linux` and cannot pair with `windows`-only. Tags do not replace exact device or memory requirements. |
| `local_mode` | `local` or `local-client`; see [local modes](#local-modes). |
| `compatibility` | Short plain-text statements for documented protocols, engines, or harness integrations, backed by `sources`. |
| `limitations` | Nonempty array of caveats that change suitability, including preview status, model limits, telemetry, update checks, host execution, permissions, and weight terms. |
| `license` | Object with `spdx` and `url`. `spdx` must be a non-deprecated OSI-approved SPDX identifier or `AND`/`OR`/`WITH` expression (with SPDX exceptions and optional parentheses), never `null`. `url` must be a lowercase 40-hex commit-pinned `raw.githubusercontent.com` URL pointing to a top-level `LICENSE`, `LICENCE`, or `COPYING` file in the canonical repository. |
| `sources` | Nonempty array of `{url, note}` objects. Use lowercase 40-hex commit-pinned `raw.githubusercontent.com` URLs for GitHub files (no `/blob/`, `/tree/`, `/raw/`, query, or fragment; `github.com` is allowed only for `/commit/<40-hex>`). Include at least one canonical repository-pinned raw source, never duplicate `license.url`, and state what each source supports. |
| `last_reviewed` | UTC `YYYY-MM-DD` date a human reviewed the cited sources. Not a runtime test or automated check date. |

Additional validation rules:

- Strings must be single-line text without surrounding whitespace. Arrays cannot
  contain duplicates.
- Names and repository URLs are unique without regard to case.
- Documentation links must use public HTTPS hosts or global IP addresses without
  embedded credentials, custom ports, dotless hostnames, or private, loopback,
  link-local, multicast, unspecified, or reserved IP literals.
- Dates cannot be in the future in UTC.
- Empty `platforms`, `hardware`, or `compatibility` arrays mean **not
  recorded**, not universal support or absence of requirements.
- Keep activity dates and health statuses out of project records; they live in
  `data/health.json` (see [maintenance](maintenance.md)). `catalog.py` rejects
  orphaned IDs or mismatched `repository` URLs in `data/health.json`, while
  missing entries stay allowed until refreshed.

See [What belongs here](../CONTRIBUTING.md#what-belongs-here) for inclusion
policy, companion-repo consolidation, and the shared taxonomy rule. Pull
request CI enforces new taxonomy IDs (at least two qualifying entries) with
`python3 scripts/catalog.py check --base-ref <40-hex-sha>`.

## Local modes

- `local`: the main AI workload runs on user-controlled hardware in the
  repository's own code. Downloads, setup, updates, or telemetry may still use
  the network; record meaningful exceptions in `limitations`.
- `local-client`: a client, agent, benchmark tool, MCP server, or skill with a
  documented workflow against local model servers, local weights, or local AI
  hardware in its own repository. Hosted providers may be optional.

Neither mode guarantees offline operation. See
[acceptance criterion 2](../CONTRIBUTING.md#what-belongs-here) for exclusions.

## Inclusion, evidence, and licensing

Submission policy, including the 14-day commit history requirement, runnable
setup, clean weight provenance, sandboxing for code-running benchmarks, and
companion-repo consolidation, is defined in
[CONTRIBUTING.md](../CONTRIBUTING.md#what-belongs-here).

Schema-level checks and review rules:

- `license.spdx` validates against the vendored non-deprecated OSI-approved
  SPDX license and exception lists in [`scripts/spdx_osi.py`](../scripts/spdx_osi.py).
  Placeholder strings such as `Unknown`, `Proprietary`, and `NOASSERTION`, and
  non-OSI source-available licenses such as FSL, BUSL, or SSPL, fail validation.
- An advertised OpenAI-compatible API does not prove a specific agent's tool
  calling, structured output, reasoning controls, or streaming work. Record
  named harness integrations only when upstream documents them.
- When updating an entry, refresh commit-pinned evidence links and
  `last_reviewed` together. Pinned URLs preserve what supported a claim; they
  do not prove current compatibility or grant rights to upstream code or models.

## Generated catalog index (`data/catalog.json`)

`python3 scripts/catalog.py render` generates
[`data/catalog.json`](../data/catalog.json) alongside the README catalog
block, and `python3 scripts/catalog.py check` verifies both match source data.
Do not edit `data/catalog.json` by hand.

The index combines `data/taxonomy.json`, all `data/projects/*.json` records
sorted by `id`, resolved human-readable labels, and matching `data/health.json`
observations in one deterministic JSON file. It omits mutable counters and
generation timestamps so parallel pull requests stay 3-way mergeable.

| Top-level field | Meaning |
| --- | --- |
| `schema_version` | Integer format version, currently `1`. |
| `generated_by` | Generator command identifier (`scripts/catalog.py render`). |
| `sources_of_truth` | Relative paths to `data/taxonomy.json`, `data/projects`, and `data/health.json`. |
| `semantics` | Reminders that empty arrays mean `not_recorded`, `health` is separate from `last_reviewed`, and entries are untrusted reference material. |
| `taxonomy` | Full copy of `data/taxonomy.json`. |
| `projects` | Array of project objects sorted by `id`. |

Each object in `projects` carries all 14 canonical project fields plus:

- `record_path`: relative path to `data/projects/<id>.json`.
- `labels`: resolved taxonomy labels for `category`, `local_mode`, `use_cases`,
  `platforms`, and `hardware`.
- `health`: `null` if unchecked, or the matching `data/health.json` observation
  without the redundant `repository` key.
- `health_flags`: `[]` for healthy checked entries, or an ordered subset of
  `unchecked`, `unavailable`, `check-failed`, `archived`, `disabled`, and
  `redirected`.

## Changelog fragments

Each catalog change adds a JSON object in `changelog.d/<slug>.json` instead of
editing [`CHANGELOG.md`](../CHANGELOG.md) on a pull request branch. The
filename stem must be a lowercase hyphenated slug of at most 80 characters.

| Field | Meaning |
| --- | --- |
| `section` | `Added`, `Updated`, or `Removed`. |
| `entry` | Single-line Markdown note, at most 600 characters, without a leading bullet, ordered list marker, or heading. Starts with `[Project](https://...)` or plain prose. |

Fragment files reject duplicate JSON keys, unknown fields, surrounding
whitespace, control characters, raw HTML, and bare URLs. Every Markdown link in
`entry` must use a public HTTPS URL without credentials or a custom port.
`catalog.py validate` and `catalog.py check` validate fragments,
`CHANGELOG.md` structure, and `examples/project.json`; `catalog.py links`
includes fragment URLs.

Maintainers compile fragments into [`CHANGELOG.md`](../CHANGELOG.md) with:

- `python3 scripts/catalog.py changelog --by-commit-date` to bucket each
  fragment into its Monday-starting UTC week from its Git add commit date.
- `python3 scripts/catalog.py changelog` for the current UTC week.
- `python3 scripts/catalog.py changelog --week YYYY-MM-DD` for a specific
  Monday in UTC.

Pass `--dry-run` to preview without writing. The command writes subsections in
`Added`, `Updated`, `Removed` order, omits empty subsections, preserves existing
bullets in a target week, sorts new bullets without regard to case, and deletes
consumed `.json` fragment files.
