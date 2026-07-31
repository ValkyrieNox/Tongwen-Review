from __future__ import annotations

import argparse
import json
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any


DEFAULT_REPO = "leanprover-community/mathlib4"
DEFAULT_PRS = [9857, 10140, 10141, 10147, 10158, 10218, 10256, 10377, 10379, 10390]
USER_AGENT = "Mozilla/5.0"


def fetch_text(url: str) -> str:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/vnd.github+json"})
    last_error: Exception | None = None
    for attempt in range(5):
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                return response.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as exc:
            last_error = exc
            if exc.code not in {429, 500, 502, 503, 504} or attempt == 4:
                raise
        except urllib.error.URLError as exc:
            last_error = exc
            if attempt == 4:
                raise
        time.sleep(1.5 * (attempt + 1))
    if last_error is not None:
        raise last_error
    raise RuntimeError(f"Failed to fetch {url}")


def fetch_json(url: str) -> Any:
    return json.loads(fetch_text(url))


def fetch_all_pages(url: str) -> list[dict[str, Any]]:
    page = 1
    records: list[dict[str, Any]] = []
    while True:
        payload = fetch_json(f"{url}{'&' if '?' in url else '?'}per_page=100&page={page}")
        if not payload:
            break
        if not isinstance(payload, list):
            raise RuntimeError(f"Unexpected non-list payload from {url}: {payload}")
        records.extend(payload)
        if len(payload) < 100:
            break
        page += 1
    return records


def normalize_comment(item: dict[str, Any], kind: str) -> dict[str, Any] | None:
    user = item.get("user") or {}
    if user.get("type") == "Bot":
        return None
    body = (item.get("body") or "").strip()
    if not body:
        return None
    return {
        "kind": kind,
        "id": item.get("id"),
        "user_login": user.get("login"),
        "body": body,
        "path": item.get("path"),
        "line": item.get("line"),
        "side": item.get("side"),
        "diff_hunk": item.get("diff_hunk"),
        "created_at": item.get("created_at"),
        "html_url": item.get("html_url"),
    }


def normalize_local_comment(item: dict[str, Any], kind: str) -> dict[str, Any] | None:
    author = item.get("author") or {}
    body = (item.get("body") or "").strip()
    if not body:
        return None
    return {
        "kind": kind,
        "id": item.get("databaseId") or item.get("id"),
        "user_login": author.get("login"),
        "body": body,
        "path": item.get("path"),
        "line": item.get("line") or item.get("originalLine"),
        "side": item.get("diffSide"),
        "diff_hunk": item.get("diffHunk"),
        "created_at": item.get("createdAt"),
        "html_url": item.get("url"),
    }


def extract_local_comments(pr_payload: dict[str, Any]) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    review_comments: list[dict[str, Any]] = []
    seen_review_ids: set[int | str] = set()
    for thread in pr_payload.get("reviewThreadsEnriched", []):
        for comment in thread.get("commentsFlat", []):
            normalized = normalize_local_comment(comment, "review")
            if normalized is None:
                continue
            comment_id = normalized["id"]
            if comment_id in seen_review_ids:
                continue
            seen_review_ids.add(comment_id)
            review_comments.append(normalized)

    issue_comments = [
        normalized
        for normalized in (
            normalize_local_comment(comment, "issue")
            for comment in (pr_payload.get("comments", {}) or {}).get("nodes", [])
        )
        if normalized is not None
    ]
    review_bodies = [
        normalized
        for normalized in (
            normalize_local_comment(review, "review_body")
            for review in (pr_payload.get("reviews", {}) or {}).get("nodes", [])
        )
        if normalized is not None
    ]
    return review_comments, issue_comments, review_bodies


def write_case(output_root: Path, pr_number: int, title: str, state: str, html_url: str | None, diff_text: str, review_comments: list[dict[str, Any]], issue_comments: list[dict[str, Any]], extra_comments: list[dict[str, Any]] | None = None, extra_summary: dict[str, Any] | None = None) -> dict[str, Any]:
    case_root = output_root / f"pr_{pr_number}"
    case_root.mkdir(parents=True, exist_ok=True)
    (case_root / "diff.patch").write_text(diff_text, encoding="utf-8")
    comments = review_comments + issue_comments + (extra_comments or [])
    comments.sort(key=lambda item: (item["created_at"] or "", item["id"] or 0))
    payload = {
        "pr_number": pr_number,
        "title": title,
        "state": state,
        "html_url": html_url,
        "review_comments": review_comments,
        "issue_comments": issue_comments,
        "extra_comments": extra_comments or [],
        "all_comments": comments,
    }
    if extra_summary:
        payload["sample_summary"] = extra_summary
    (case_root / "human_comments.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return {
        "pr_number": pr_number,
        "title": title,
        "comment_count": len(comments),
        "review_comment_count": len(review_comments),
        "issue_comment_count": len(issue_comments),
        "extra_comment_count": len(extra_comments or []),
        **(extra_summary or {}),
    }


def fetch_case(repo: str, pr_number: int, output_root: Path) -> dict[str, Any]:
    patch_url = f"https://patch-diff.githubusercontent.com/raw/{repo}/pull/{pr_number}.patch"
    diff_text = fetch_text(patch_url)
    pr_meta = fetch_json(f"https://api.github.com/repos/{repo}/pulls/{pr_number}")
    review_comments = [
        item
        for item in (
            normalize_comment(comment, "review")
            for comment in fetch_all_pages(f"https://api.github.com/repos/{repo}/pulls/{pr_number}/comments")
        )
        if item is not None
    ]
    issue_comments = [
        item
        for item in (
            normalize_comment(comment, "issue")
            for comment in fetch_all_pages(f"https://api.github.com/repos/{repo}/issues/{pr_number}/comments")
        )
        if item is not None
    ]
    return write_case(
        output_root=output_root,
        pr_number=pr_number,
        title=pr_meta.get("title"),
        state=pr_meta.get("state"),
        html_url=pr_meta.get("html_url"),
        diff_text=diff_text,
        review_comments=review_comments,
        issue_comments=issue_comments,
    )


def load_sample_entries(path: Path) -> list[dict[str, Any]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(payload, list):
        return payload
    if isinstance(payload, dict) and isinstance(payload.get("sampled"), list):
        return payload["sampled"]
    raise RuntimeError(f"Unsupported sample JSON shape: {path}")


def build_case_from_local_sample(sample: dict[str, Any], output_root: Path) -> dict[str, Any]:
    json_path = Path(sample["json_path"])
    diff_path = Path(sample["diff_path"])
    pr_payload = json.loads(json_path.read_text(encoding="utf-8"))
    diff_text = diff_path.read_text(encoding="utf-8")
    review_comments, issue_comments, review_bodies = extract_local_comments(pr_payload)
    return write_case(
        output_root=output_root,
        pr_number=int(pr_payload["number"]),
        title=pr_payload.get("title", ""),
        state=pr_payload.get("state", ""),
        html_url=pr_payload.get("url"),
        diff_text=diff_text,
        review_comments=review_comments,
        issue_comments=issue_comments,
        extra_comments=review_bodies,
        extra_summary={
            "historical_thread_count": sample.get("historical_thread_count"),
            "json_path": str(json_path),
            "diff_path": str(diff_path),
        },
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Fetch or materialize historical PR diffs and human comments for evaluation.")
    parser.add_argument("--repo", default=DEFAULT_REPO)
    parser.add_argument(
        "--prs",
        nargs="*",
        type=int,
        default=DEFAULT_PRS,
        help="PR numbers to fetch from GitHub when --sample-json is not used.",
    )
    parser.add_argument(
        "--sample-json",
        default=None,
        help="Optional local sampled PR manifest with json_path and diff_path entries.",
    )
    parser.add_argument(
        "--output-root",
        default=str(Path(__file__).resolve().parent / "cases"),
        help="Directory to store evaluation cases.",
    )
    args = parser.parse_args()

    output_root = Path(args.output_root)
    output_root.mkdir(parents=True, exist_ok=True)

    if args.sample_json:
        entries = load_sample_entries(Path(args.sample_json))
        summary = [build_case_from_local_sample(entry, output_root) for entry in entries]
    else:
        summary = [fetch_case(args.repo, pr_number, output_root) for pr_number in args.prs]

    (output_root / "index.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"ok": True, "case_count": len(summary), "output_root": str(output_root)}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
