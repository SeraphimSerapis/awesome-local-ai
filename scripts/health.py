#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Refresh public GitHub repository observations without reviewing or running projects."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timezone
import json
import os
from pathlib import Path
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

import catalog


class GitHubRedirects(HTTPRedirectHandler):
    def redirect_request(self, request, response, code, message, headers, new_url):
        target = urlsplit(new_url)
        if target.scheme != "https" or target.netloc != "api.github.com":
            raise URLError("refused a redirect outside the GitHub API")
        return super().redirect_request(request, response, code, message, headers, new_url)


def _reject_json_constant(value):
    raise catalog.CatalogError(f"GitHub response contains non-standard JSON constant: {value}")


def github_api_with_headers(path, expected_type=dict):
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "awesome-local-ai-health",
    }
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = "Bearer " + token
    request = Request("https://api.github.com/" + path, headers=headers)
    with build_opener(GitHubRedirects()).open(request, timeout=20) as response:
        payload = response.read(1_000_001)
        raw_headers = getattr(response, "headers", None)
        response_headers = (
            {key.lower(): value for key, value in raw_headers.items()}
            if raw_headers is not None
            else {}
        )
    catalog.require(len(payload) <= 1_000_000, "GitHub response exceeds the size limit")
    try:
        data = json.loads(
            payload,
            object_pairs_hook=catalog.unique_keys,
            parse_constant=_reject_json_constant,
        )
    except (ValueError, RecursionError) as error:
        raise catalog.CatalogError(f"GitHub response is not valid JSON: {error}") from error
    type_label = "an array" if expected_type is list else "an object"
    catalog.require(isinstance(data, expected_type), f"GitHub response must be {type_label}")
    return data, response_headers


def github_api(path, expected_type=dict):
    data, _ = github_api_with_headers(path, expected_type=expected_type)
    return data


def github_metadata(repository):
    owner, repo = catalog.github_repo_parts(repository)
    return github_api(f"repos/{owner}/{repo}")


def normalize_github_timestamp(value, field):
    catalog.require(isinstance(value, str) and bool(value), f"{field} is missing")
    try:
        parsed = datetime.fromisoformat(value)
    except ValueError as error:
        raise catalog.CatalogError(f"{field} must be an ISO-8601 timestamp") from error
    catalog.require(parsed.tzinfo is not None, f"{field} must include a timezone")
    try:
        utc = parsed.astimezone(timezone.utc)
    except (ValueError, OverflowError) as error:
        raise catalog.CatalogError(f"{field} timestamp is out of range") from error
    return f"{utc.year:04d}-{utc.month:02d}-{utc.day:02d}T{utc.hour:02d}:{utc.minute:02d}:{utc.second:02d}Z"


def github_branch_commit(repository, default_branch):
    catalog.require(
        isinstance(default_branch, str) and bool(default_branch.strip()),
        "GitHub default_branch must be a non-empty string",
    )
    owner, repo = catalog.github_repo_parts(repository)
    ref = quote(default_branch, safe="")
    try:
        # Query the commits list endpoint with per_page=1 so large head-commit diffs never exceed 1 MB.
        commits = github_api(f"repos/{owner}/{repo}/commits?sha={ref}&per_page=1", expected_type=list)
    except HTTPError as error:
        if error.code == 409:
            error.close()
            return None
        raise
    if not commits:
        return None
    entry = commits[0]
    catalog.require(isinstance(entry, dict), "GitHub commit list entry must be an object")
    commit = entry.get("commit")
    catalog.require(isinstance(commit, dict), "GitHub commit response is missing commit metadata")
    committer = commit.get("committer")
    author = commit.get("author")
    raw_date = (
        (committer.get("date") if isinstance(committer, dict) else None)
        or (author.get("date") if isinstance(author, dict) else None)
    )
    return normalize_github_timestamp(raw_date, "GitHub default-branch commit timestamp")


def observe(repository, previous, today, fetch=github_metadata, fetch_commit=None):
    if fetch_commit is None and fetch is github_metadata:
        fetch_commit = github_branch_commit
    record = {
        "repository": repository, "checked_at": today, "status": "check-failed",
        "detail": None, "last_successful_check": None, "canonical_repository": None,
        "archived": None, "disabled": None, "last_push": None,
        "last_default_branch_commit": None,
    }
    if isinstance(previous, dict) and previous.get("repository") == repository:
        record.update(previous)
        record.setdefault("last_default_branch_commit", None)
        record.update(checked_at=today, status="check-failed", detail=None)
    repo_fetched = False
    try:
        metadata = fetch(repository)
        catalog.require(isinstance(metadata, dict), "GitHub response must be an object")
        if metadata.get("private") is True:
            record.update(status="unavailable", detail="Repository is private; public access is unavailable.")
        else:
            catalog.require(metadata.get("private") is False, "GitHub public visibility is missing")
            repo_fetched = True
            default_branch = metadata.get("default_branch")
            catalog.require(
                default_branch is None or (isinstance(default_branch, str) and bool(default_branch.strip())),
                "GitHub default_branch must be a non-empty string or null",
            )
            default_commit = None
            if (
                fetch_commit is not None
                and metadata.get("disabled") is False
                and metadata.get("pushed_at") is not None
                and default_branch is not None
            ):
                default_commit = fetch_commit(repository, default_branch)
                if default_commit is not None:
                    default_commit = normalize_github_timestamp(
                        default_commit, "GitHub default-branch commit timestamp"
                    )
            successful = dict(
                record,
                status="reachable",
                detail=None,
                last_successful_check=today,
                canonical_repository=metadata["html_url"],
                archived=metadata["archived"],
                disabled=metadata["disabled"],
                last_push=metadata["pushed_at"],
                last_default_branch_commit=default_commit,
            )
            catalog.validate_health_record(successful)
            record = successful
    except HTTPError as error:
        try:
            if not repo_fetched and error.code in {404, 410, 451}:
                record.update(status="unavailable", detail=f"HTTP {error.code}; repository may be missing, private, or restricted.")
            else:
                record["detail"] = f"HTTP {error.code}; check failed, not evidence that the project is gone."
        finally:
            error.close()
    except (URLError, OSError, ValueError, KeyError, TypeError, OverflowError, RecursionError) as error:
        record["detail"] = f"Check failed with {type(error).__name__}; retry later."
    catalog.validate_health_record(record)
    return record


def load_previous_health_with_removed(root, projects):
    path = root / "data/health.json"
    if not path.exists():
        return {}, []
    observations = catalog.read_json(path)
    catalog.require(isinstance(observations, dict), "health must be an object keyed by project ID")
    repositories = {project["id"]: project["repository"] for project in projects}
    current = {}
    removed = []
    for identifier, raw in observations.items():
        catalog.require(catalog.SLUG.fullmatch(identifier) is not None, "invalid health project ID")
        catalog.require(isinstance(raw, dict), f"health.{identifier}: health observation has missing or unexpected fields")
        record = dict({"last_default_branch_commit": None}, **raw)
        try:
            catalog.validate_health_record(record)
        except catalog.CatalogError as error:
            raise catalog.CatalogError(f"health.{identifier}: {error}") from error
        if record["repository"] == repositories.get(identifier):
            current[identifier] = record
        else:
            removed.append(identifier)
    return current, sorted(removed)


def load_previous_health(root, projects):
    current, _ = load_previous_health_with_removed(root, projects)
    return current


def refresh(projects, previous, today, fetch=github_metadata, fetch_commit=None, *, max_workers=4):
    catalog.require(type(max_workers) is int and max_workers >= 1, "max_workers must be a positive integer")
    if len(projects) <= 1 or max_workers == 1:
        return {
            project["id"]: observe(project["repository"], previous.get(project["id"]), today, fetch, fetch_commit)
            for project in projects
        }
    with ThreadPoolExecutor(max_workers=min(max_workers, len(projects))) as executor:
        futures = {
            project["id"]: executor.submit(
                observe,
                project["repository"],
                previous.get(project["id"]),
                today,
                fetch,
                fetch_commit,
            )
            for project in projects
        }
        return {project["id"]: futures[project["id"]].result() for project in projects}


def observation_flags(project, record, today):
    reasons = []
    if record["status"] != "reachable":
        detail = record.get("detail") or "no detail"
        reasons.append(f'{record["status"]} ({detail})')
    if record["archived"] is True:
        reasons.append("archived")
    if record["disabled"] is True:
        reasons.append("disabled")
    canonical = record.get("canonical_repository")
    if canonical and canonical.casefold() != project["repository"].casefold():
        reasons.append(f"redirected to {canonical}")
    if record["checked_at"] != today:
        reasons.append(f'stale check date {record["checked_at"]}')
    return reasons


def _escape_table_cell(value):
    return str(value).replace("|", "\\|")


def render_summary(projects, previous, observations, today, removed_ids=(), quiet_days=90):
    catalog.require(isinstance(today, str), "today must be YYYY-MM-DD")
    try:
        today_date = date.fromisoformat(today)
    except ValueError as error:
        raise catalog.CatalogError("today must be YYYY-MM-DD") from error
    catalog.require(today_date.isoformat() == today, "today must be YYYY-MM-DD")
    catalog.require(isinstance(previous, dict), "previous must be an object")
    catalog.require(isinstance(observations, dict), "observations must be an object")
    catalog.require(type(quiet_days) is int and quiet_days >= 0, "quiet_days must be a non-negative integer")
    counts = {
        status: sum(isinstance(record, dict) and record.get("status") == status for record in observations.values())
        for status in ["reachable", "unavailable", "check-failed"]
    }
    ordered_projects = sorted(projects, key=lambda item: item["id"])
    flagged = []
    quiet = []
    for project in ordered_projects:
        pid = project["id"]
        catalog.require(pid in observations and isinstance(observations[pid], dict), f"missing health observation for {pid}")
        record = observations[pid]
        reasons = observation_flags(project, record, today)
        if reasons:
            flagged.append((pid, record["status"], "; ".join(reasons)))
        commit_ts = record.get("last_default_branch_commit")
        if commit_ts is not None:
            catalog.health_timestamp(commit_ts, f"health.{pid}.last_default_branch_commit")
            commit_date = date.fromisoformat(commit_ts[:10])
            age_days = (today_date - commit_date).days
            if age_days > quiet_days:
                quiet.append((age_days, pid, commit_date.isoformat()))
    quiet.sort(key=lambda item: (-item[0], item[1]))
    newly_observed = sorted(pid for pid in observations if pid not in previous)
    removed = sorted(removed_ids)

    def format_id_list(ids):
        if not ids:
            return "0"
        formatted = ", ".join(f"`{item}`" for item in ids)
        return f"{len(ids)} ({formatted})"

    lines = [
        "Refresh public GitHub repository observations, the generated catalog index, and the generated README.",
        "",
        f"## Snapshot summary ({today})",
        "",
        f'- Checked: {len(observations)} repositories ({counts["reachable"]} reachable, {counts["unavailable"]} unavailable, {counts["check-failed"]} check-failed)',
        f"- Flagged for manual review: {len(flagged)}",
        f"- Newly observed: {format_id_list(newly_observed)}",
        f"- Removed from snapshot: {format_id_list(removed)}",
    ]

    if flagged:
        lines.extend([
            "",
            "### Flagged entries requiring manual review",
            "",
            "| Project | Status | Reasons |",
            "| --- | --- | --- |",
        ])
        for pid, status, reasons in flagged:
            lines.append(
                f"| `{_escape_table_cell(pid)}` | {_escape_table_cell(status)} | {_escape_table_cell(reasons)} |"
            )

    if quiet:
        lines.extend([
            "",
            f"### Quiet repositories (more than {quiet_days} days since last default-branch commit)",
            "",
            "Informational only: inactivity does not establish abandonment and does not fail the health safety gate.",
            "",
            "| Project | Last default-branch commit | Days since commit |",
            "| --- | --- | --- |",
        ])
        for age_days, pid, commit_iso in quiet:
            lines.append(f"| `{_escape_table_cell(pid)}` | {commit_iso} | {age_days} |")

    lines.extend([
        "",
        "## Notes",
        "",
        "- Review unavailable, archived, disabled, or redirected repositories.",
        "- Failed checks retain prior observations; they do not establish that a project is gone.",
        "- Documentation-review dates and curated project records are unchanged.",
        "- No upstream code was installed or run, and no entries were removed.",
        "- Routine refreshes update only `data/health.json`, `data/catalog.json`, and `README.md`, and are verified by the health safety gate and required catalog and documentation CI jobs for manual merge.",
        "- Flagged observations or other changes stay open for manual review.",
    ])
    return "\n".join(lines) + "\n"


def write_snapshot(path, observations):
    catalog.write_text_atomic(path, json.dumps(observations, indent=2, sort_keys=True) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--summary-file",
        help="Write a Markdown summary of the refresh suitable for a pull request body",
    )
    parser.add_argument(
        "--quiet-days",
        type=int,
        default=90,
        help="Informational threshold in days since last default-branch commit (default: 90)",
    )
    args = parser.parse_args()
    if args.quiet_days < 0:
        print("Error: --quiet-days must be non-negative", file=sys.stderr)
        return 1
    try:
        _, projects = catalog.load_catalog(catalog.ROOT)
        previous, removed = load_previous_health_with_removed(catalog.ROOT, projects)
        today = datetime.now(timezone.utc).date().isoformat()
        observations = refresh(projects, previous, today)
        write_snapshot(catalog.ROOT / "data/health.json", observations)
        if args.summary_file:
            summary = render_summary(
                projects,
                previous,
                observations,
                today,
                removed_ids=removed,
                quiet_days=args.quiet_days,
            )
            catalog.write_text_atomic(Path(args.summary_file), summary)
        counts = {status: sum(record["status"] == status for record in observations.values())
                  for status in ["reachable", "unavailable", "check-failed"]}
        print(f"Checked {len(observations)} repositories: {counts}")
    except (catalog.CatalogError, OSError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
