#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Verify (and optionally merge) routine bot health refreshes checked by catalog CI."""

import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import subprocess
import sys

import catalog


BRANCH = "automation/catalog-health"
ALLOWED_PATHS = {"data/health.json", catalog.CATALOG_INDEX, "README.md"}
REQUIRED_JOBS = {
    "Catalog / ubuntu-latest / Python 3.11",
    "Catalog / windows-latest / Python 3.13",
    "Documentation",
}


def command(*args, root=catalog.ROOT):
    try:
        return subprocess.run(
            args, cwd=root, check=True, capture_output=True, text=True, encoding="utf-8"
        ).stdout
    except UnicodeDecodeError as error:
        raise catalog.CatalogError(f"command output is not valid UTF-8: {error}") from error


def api(repository, path):
    try:
        return json.loads(command("gh", "api", f"repos/{repository}/{path}"))
    except (ValueError, RecursionError) as error:
        raise catalog.CatalogError(f"GitHub API response for {path} is not valid JSON: {error}") from error


def validate_run(run, jobs, repository):
    catalog.require(isinstance(run, dict), "CI run payload must be an object")
    head_repo = run.get("head_repository")
    head_sha = run.get("head_sha")
    catalog.require(
        isinstance(head_repo, dict)
        and head_repo.get("full_name") == repository
        and run.get("head_branch") == BRANCH
        and run.get("event") == "workflow_dispatch"
        and run.get("path") == ".github/workflows/checks.yml"
        and run.get("status") == "completed"
        and run.get("conclusion") == "success",
        "not a successful catalog run on the repository's health branch",
    )
    catalog.require(
        isinstance(head_sha, str) and catalog.COMMIT_SHA.fullmatch(head_sha) is not None,
        "invalid head SHA",
    )
    catalog.require(
        isinstance(jobs, list)
        and all(isinstance(job, dict) and isinstance(job.get("name"), str) for job in jobs),
        "CI jobs payload must be a list of job objects",
    )
    catalog.require(
        REQUIRED_JOBS <= {job["name"] for job in jobs}
        and all(job.get("status") == "completed" and job.get("conclusion") == "success" for job in jobs),
        "catalog CI jobs are missing, skipped, pending, or failed",
    )


def validate_pr(pr, sha, repository, default_branch):
    catalog.require(isinstance(pr, dict), "PR payload must be an object")
    user = pr.get("user")
    head = pr.get("head")
    base = pr.get("base")
    head_repo = head.get("repo") if isinstance(head, dict) else None
    base_repo = base.get("repo") if isinstance(base, dict) else None
    catalog.require(
        pr.get("state") == "open"
        and pr.get("draft") is False
        and isinstance(user, dict)
        and user.get("login") == "github-actions[bot]"
        and isinstance(head_repo, dict)
        and head_repo.get("full_name") == repository
        and isinstance(base_repo, dict)
        and base_repo.get("full_name") == repository
        and head.get("ref") == BRANCH
        and base.get("ref") == default_branch
        and head.get("sha") == sha,
        "PR is not the bot's open health refresh at the tested SHA",
    )


def validate_snapshot(snapshot, projects, today):
    catalog.require(isinstance(today, str), "today must be YYYY-MM-DD")
    catalog.require(isinstance(snapshot, dict) and set(snapshot) == {p["id"] for p in projects},
                    "snapshot must cover exactly the current catalog")
    issues = []
    for project in projects:
        pid = project["id"]
        record = snapshot[pid]
        catalog.validate_health_record(record)
        reasons = []
        if record["repository"] != project["repository"]:
            reasons.append(f'repository mismatch ({record["repository"]})')
        if record["status"] != "reachable":
            detail = record.get("detail") or "no detail"
            reasons.append(f'status={record["status"]} ({detail})')
        if record["checked_at"] != today:
            reasons.append(f'stale check date {record["checked_at"]} (expected {today})')
        if record["archived"] is not False:
            reasons.append(f'archived={record["archived"]}')
        if record["disabled"] is not False:
            reasons.append(f'disabled={record["disabled"]}')
        canonical = record["canonical_repository"]
        if canonical is None or canonical.casefold() != project["repository"].casefold():
            reasons.append(f"redirected to {canonical}")
        if reasons:
            issues.append(f'{pid}: {", ".join(reasons)}')
    catalog.require(not issues, "flagged or stale observations need manual review: " + "; ".join(issues))


def validate_content(root, sha, today):
    base = command("git", "rev-parse", "HEAD", root=root).strip()
    command("git", "merge-base", "--is-ancestor", base, sha, root=root)
    changed = set(command("git", "diff", "--name-only", "--no-renames", base, sha, root=root).splitlines())
    catalog.require(
        "data/health.json" in changed and changed <= ALLOWED_PATHS,
        "changes extend beyond the health snapshot, generated catalog index, and generated README",
    )
    ls_tree = command("git", "ls-tree", sha, "--", *sorted(ALLOWED_PATHS), root=root)
    entries = {}
    for line in ls_tree.splitlines():
        if "\t" in line:
            meta, path = line.split("\t", 1)
            entries[path] = meta
    for path in sorted(ALLOWED_PATHS):
        catalog.require(
            entries.get(path, "").startswith("100644 blob "),
            f"{path} must be a regular non-executable file",
        )
    snapshot_text = command("git", "show", f"{sha}:data/health.json", root=root)
    try:
        snapshot = json.loads(snapshot_text, object_pairs_hook=catalog.unique_keys)
    except (ValueError, RecursionError) as error:
        raise catalog.CatalogError(f"data/health.json is not valid JSON: {error}") from error
    taxonomy, projects = catalog.load_catalog(root)
    validate_snapshot(snapshot, projects, today)
    # Render with trusted code and catalog data; never check out or execute the bot branch.
    expected_readme = catalog.render_readme(root, taxonomy, projects, health=snapshot)
    expected_index = catalog.render_catalog_json(root, taxonomy, projects, health=snapshot)
    actual_readme = command("git", "show", f"{sha}:README.md", root=root)
    catalog.require(actual_readme == expected_readme, "README differs from trusted regeneration")
    actual_index = command("git", "show", f"{sha}:{catalog.CATALOG_INDEX}", root=root)
    catalog.require(actual_index == expected_index, "data/catalog.json differs from trusted regeneration")
    return base


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--verify-only",
        action="store_true",
        help="Run the full safety gate without merging the pull request",
    )
    args = parser.parse_args(argv)
    try:
        event = catalog.read_json(Path(os.environ["GITHUB_EVENT_PATH"]))
        repository = os.environ["GITHUB_REPOSITORY"]
        run_id = os.environ["HEALTH_CI_RUN_ID"]
        catalog.require(re.fullmatch(r"[1-9][0-9]*", run_id) is not None, "invalid CI run ID")
        run = api(repository, f"actions/runs/{run_id}")
        catalog.require(isinstance(run, dict) and type(run.get("id")) is int, "invalid CI run payload")
        jobs = api(repository, f'actions/runs/{run["id"]}/jobs?filter=latest&per_page=100')
        catalog.require(
            isinstance(jobs, dict)
            and isinstance(jobs.get("jobs"), list)
            and type(jobs.get("total_count")) is int
            and jobs["total_count"] == len(jobs["jobs"]),
            "CI job list is incomplete",
        )
        validate_run(run, jobs["jobs"], repository)
        default_branch = event["repository"]["default_branch"]
        owner = repository.split("/")[0]
        prs = api(repository, f"pulls?state=open&base={default_branch}&head={owner}:{BRANCH}")
        catalog.require(len(prs) == 1, "expected one open health PR")
        pr = prs[0]
        sha = run["head_sha"]
        validate_pr(pr, sha, repository, default_branch)
        command("git", "fetch", "--no-tags", "origin", sha)
        today = datetime.now(timezone.utc).date().isoformat()
        base = validate_content(catalog.ROOT, sha, today)
        current_base = api(repository, f"git/ref/heads/{default_branch}")["object"]["sha"]
        catalog.require(current_base == base, "default branch advanced; refresh and rerun CI")
        validate_pr(api(repository, f'pulls/{pr["number"]}'), sha, repository, default_branch)
        if args.verify_only:
            print(f'Routine health PR #{pr["number"]} at {sha} passed the safety gate and is ready for manual merge.')
            return 0
        command("gh", "pr", "merge", str(pr["number"]), "--repo", repository,
                "--merge", "--match-head-commit", sha)
        print(f'Merged routine health PR #{pr["number"]} at {sha}.')
    except subprocess.CalledProcessError as error:
        detail = (error.stderr or error.stdout or "").strip()[:500]
        suffix = f": {detail}" if detail else ""
        print(f"Health PR left for manual review: {error}{suffix}", file=sys.stderr)
        return 1
    except (catalog.CatalogError, OSError, ValueError, KeyError, TypeError) as error:
        print(f"Health PR left for manual review: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
