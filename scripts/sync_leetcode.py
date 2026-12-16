#!/usr/bin/env python3
"""Cloud & CLI LeetCode Sync Engine (zero third-party dependencies).

Designed to run automatically inside GitHub Actions (across all devices, no browser
extensions needed) or locally from any terminal.

What it does on every run:
  1. Verifies authentication via LEETCODE_SESSION (+ optional LEETCODE_CSRF_TOKEN).
  2. Backfills any existing rows in README.md that do not yet have a local [Code](...) file.
  3. Discovers all newly solved ("AC") problems on your LeetCode account (solved from
     any device: laptop, college/work PC, tablet, or phone), downloads their latest
     Accepted submission code into Easy/, Medium/, or Hard/, and appends new rows to README.md.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from import_solutions import REPO_ROOT, README_PATH, apply_submissions_to_repo, scan_readme_state

GRAPHQL_URL = "https://leetcode.com/graphql/"

GLOBAL_DATA_QUERY = """
query globalData {
  userStatus {
    username
    isSignedIn
  }
}
"""

RECENT_AC_QUERY = """
query recentAcSubmissions($username: String!, $limit: Int!) {
  recentAcSubmissionList(username: $username, limit: $limit) {
    id
    title
    titleSlug
    timestamp
  }
}
"""

SOLVED_QUESTIONS_QUERY = """
query problemsetQuestionList($categorySlug: String, $limit: Int, $skip: Int, $filters: QuestionListFilterInput) {
  problemsetQuestionList: questionList(
    categorySlug: $categorySlug
    limit: $limit
    skip: $skip
    filters: $filters
  ) {
    total: totalNum
    questions: data {
      questionFrontendId
      title
      titleSlug
      difficulty
    }
  }
}
"""

QUESTION_SUBMISSIONS_QUERY = """
query Submissions($offset: Int!, $limit: Int!, $lastKey: String, $questionSlug: String!) {
  submissionList(offset: $offset, limit: $limit, lastKey: $lastKey, questionSlug: $questionSlug) {
    lastKey
    hasNext
    submissions {
      id
      statusDisplay
      timestamp
    }
  }
}
"""

SUBMISSION_DETAILS_FIELDS = """
    code
    timestamp
    statusCode
    runtime
    memory
    lang {
      name
      verboseName
    }
    question {
      questionId
      questionFrontendId
      title
      titleSlug
      difficulty
    }
"""


def load_dotenv_if_present(env_path: Path) -> None:
    if not env_path.is_file():
        return
    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, val = line.split("=", 1)
        key = key.strip()
        val = val.strip().strip("'\"")
        if key and key not in os.environ:
            os.environ[key] = val


def clean_cookie_value(raw: str, cookie_name: str) -> str:
    val = raw.strip().strip("'\"")
    prefix = f"{cookie_name}="
    if val.startswith(prefix):
        val = val[len(prefix) :].strip()
    if ";" in val:
        val = val.split(";", 1)[0].strip()
    return val


class LeetCodeSyncError(RuntimeError):
    """Raised when LeetCode authentication or API communication fails."""


class LeetCodeClient:
    # LeetCode enforces ~60 submissionDetails calls per 60s window; 1.15s (~52/min) stays safely under it.
    def __init__(self, session_cookie: str, csrf_token: str = "", request_delay: float = 1.15) -> None:
        self.session_cookie = clean_cookie_value(session_cookie, "LEETCODE_SESSION")
        self.csrf_token = clean_cookie_value(csrf_token, "csrftoken")
        self.request_delay = request_delay

    def _build_headers(self, accept: str = "application/json", is_json_post: bool = True) -> dict[str, str]:
        cookie_parts = [f"LEETCODE_SESSION={self.session_cookie}"]
        if self.csrf_token:
            cookie_parts.append(f"csrftoken={self.csrf_token}")

        headers = {
            "Accept": accept,
            "Origin": "https://leetcode.com",
            "Referer": "https://leetcode.com/",
            "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
            "Cookie": "; ".join(cookie_parts),
        }
        if is_json_post:
            headers["Content-Type"] = "application/json"
        if self.csrf_token:
            headers["x-csrftoken"] = self.csrf_token
        return headers

    def graphql(
        self,
        operation_name: str,
        query: str,
        variables: dict | None = None,
        retries: int = 4,
        delay_after: float | None = None,
    ) -> dict:
        payload = json.dumps(
            {
                "operationName": operation_name,
                "query": query,
                "variables": variables or {},
            }
        ).encode("utf-8")

        sleep_s = self.request_delay if delay_after is None else delay_after

        for attempt in range(1, retries + 1):
            req = urllib.request.Request(
                GRAPHQL_URL,
                data=payload,
                headers=self._build_headers(),
                method="POST",
            )
            try:
                with urllib.request.urlopen(req, timeout=30) as resp:
                    raw_body = resp.read().decode("utf-8", errors="replace")
                    if not self.csrf_token:
                        for sc in resp.headers.get_all("Set-Cookie") or []:
                            if "csrftoken=" in sc:
                                part = sc.split("csrftoken=", 1)[1].split(";", 1)[0].strip()
                                if part:
                                    self.csrf_token = part
                    data = json.loads(raw_body)

                errors = data.get("errors")
                if errors:
                    err_msg = "; ".join(str(e.get("message") or e) for e in errors)
                    is_rate_limit = any(
                        kw in err_msg.lower()
                        for kw in ("rate", "limit", "throttl", "too many", "slow down")
                    )
                    if is_rate_limit and attempt < retries:
                        cooldown = 20.0 * attempt
                        print(
                            f"  [rate-limit {attempt}/{retries}] {operation_name}: '{err_msg}'. "
                            f"Cooling down {cooldown:.0f}s...",
                            file=sys.stderr,
                        )
                        time.sleep(cooldown)
                        continue

                if sleep_s > 0:
                    time.sleep(sleep_s)
                return data
            except urllib.error.HTTPError as exc:
                body_preview = ""
                try:
                    body_preview = exc.read().decode("utf-8", errors="replace")[:300]
                except Exception:
                    pass

                if exc.code in (429, 500, 502, 503, 504) and attempt < retries:
                    wait_s = (20.0 * attempt) if exc.code == 429 else (3.0 * attempt)
                    print(
                        f"  [retry {attempt}/{retries}] HTTP {exc.code} on {operation_name}, waiting {wait_s:.0f}s...",
                        file=sys.stderr,
                    )
                    time.sleep(wait_s)
                    continue

                if exc.code == 403:
                    if "Just a moment" in body_preview or exc.headers.get("cf-mitigated"):
                        raise LeetCodeSyncError(
                            "LeetCode's Cloudflare protection returned HTTP 403 to this runner IP. "
                            "Re-run the workflow later, or run `python scripts/sync_leetcode.py` locally."
                        ) from exc
                    raise LeetCodeSyncError(
                        "HTTP 403 Forbidden from LeetCode. Check that both LEETCODE_SESSION and "
                        "LEETCODE_CSRF_TOKEN secrets are fresh and copied from https://leetcode.com."
                    ) from exc

                raise LeetCodeSyncError(
                    f"LeetCode HTTP {exc.code} during {operation_name}: {body_preview}"
                ) from exc
            except urllib.error.URLError as exc:
                if attempt < retries:
                    time.sleep(3.0 * attempt)
                    continue
                raise LeetCodeSyncError(f"Network error contacting LeetCode: {exc}") from exc

        raise LeetCodeSyncError(f"Failed {operation_name} after {retries} attempts.")

    def rest_get_json(self, url: str) -> dict | None:
        req = urllib.request.Request(
            url,
            headers=self._build_headers(is_json_post=False),
            method="GET",
        )
        try:
            with urllib.request.urlopen(req, timeout=25) as resp:
                raw = resp.read().decode("utf-8", errors="replace")
            if self.request_delay > 0:
                time.sleep(self.request_delay)
            return json.loads(raw)
        except Exception as exc:
            print(f"    [REST fallback warning] GET {url} failed: {exc}", file=sys.stderr)
            return None

    def rest_fetch_from_submission_page(self, submission_id: int) -> tuple[str, str] | None:
        """Fallback parser for https://leetcode.com/submissions/detail/<id>/ (supports >32-bit IDs)."""
        url = f"https://leetcode.com/submissions/detail/{int(submission_id)}/"
        req = urllib.request.Request(
            url,
            headers=self._build_headers(accept="text/html,application/xhtml+xml", is_json_post=False),
            method="GET",
        )
        try:
            with urllib.request.urlopen(req, timeout=25) as resp:
                html = resp.read().decode("utf-8", errors="replace")
            if self.request_delay > 0:
                time.sleep(self.request_delay)

            m_code = re.search(r"submissionCode\s*:\s*'((?:\\.|[^'\\])*)'", html)
            if not m_code:
                return None
            raw_escaped = m_code.group(1)
            # Decode \uXXXX and standard JS string escapes safely via JSON string parsing
            json_safe = '"' + raw_escaped.replace('"', '\\"').replace("\\'", "'") + '"'
            code = json.loads(json_safe)
            m_lang = re.search(r"getLangDisplay\s*:\s*'([^']+)'", html) or re.search(
                r"'lang'\s*:\s*'([^']+)'", html
            )
            lang = m_lang.group(1) if m_lang else ""
            return code, lang
        except Exception as exc:
            print(f"    [Page fallback warning] GET {url} failed: {exc}", file=sys.stderr)
            return None

    def rest_fetch_from_question_submissions(
        self, title_slug: str, target_submission_id: int | None = None
    ) -> dict | None:
        """Fetch Accepted submission code via /api/submissions/<slug>/ (64-bit ID safe)."""
        if not title_slug:
            return None
        safe_slug = urllib.parse.quote(title_slug.strip("/"))
        offset = 0
        limit = 20
        lastkey = ""

        for _ in range(3):
            qs = f"offset={offset}&limit={limit}"
            if lastkey:
                qs += f"&lastkey={urllib.parse.quote(lastkey)}"
            url = f"https://leetcode.com/api/submissions/{safe_slug}/?{qs}"
            data = self.rest_get_json(url)
            if not isinstance(data, dict):
                return None
            dump = data.get("submissions_dump")
            if not isinstance(dump, list) or not dump:
                return None

            best_accepted: dict | None = None
            for sub in dump:
                sid = int(sub.get("id") or 0)
                code = sub.get("code")
                status = str(sub.get("status_display") or "").strip().lower()
                if not code:
                    continue
                if target_submission_id and sid == int(target_submission_id):
                    return sub
                if status == "accepted" and best_accepted is None:
                    best_accepted = sub

            if best_accepted is not None and not target_submission_id:
                return best_accepted
            if not data.get("has_next"):
                return best_accepted
            lastkey = str(data.get("last_key") or "")
            offset += limit

        return None

    def verify_login(self) -> str:
        res = self.graphql("globalData", GLOBAL_DATA_QUERY, {}, delay_after=0.3)
        status = (res.get("data") or {}).get("userStatus") or {}
        if not status.get("isSignedIn") or not status.get("username"):
            raise LeetCodeSyncError(
                "Not signed in to LeetCode (LEETCODE_SESSION cookie is missing or expired). "
                "Please copy a fresh LEETCODE_SESSION and csrftoken from your browser cookies "
                "and update your GitHub Repository Secrets."
            )
        return str(status["username"])

    def fetch_recent_accepted(self, username: str, limit: int = 20) -> list[dict]:
        res = self.graphql(
            "recentAcSubmissions",
            RECENT_AC_QUERY,
            {"username": username, "limit": limit},
            delay_after=0.4,
        )
        items = (res.get("data") or {}).get("recentAcSubmissionList")
        return items if isinstance(items, list) else []

    def fetch_all_solved_questions(self) -> list[dict]:
        all_questions: list[dict] = []
        skip = 0
        page_size = 100

        while True:
            page = None
            total = 0
            for attempt in range(1, 4):
                res = self.graphql(
                    "problemsetQuestionList",
                    SOLVED_QUESTIONS_QUERY,
                    {
                        "categorySlug": "",
                        "skip": skip,
                        "limit": page_size,
                        "filters": {"status": "AC"},
                    },
                    delay_after=0.5,
                )
                q_list = (res.get("data") or {}).get("problemsetQuestionList")
                if isinstance(q_list, dict) and isinstance(q_list.get("questions"), list):
                    total = int(q_list.get("total") or 0)
                    page = q_list["questions"]
                    break
                err_info = res.get("errors") or "empty response"
                if attempt < 3:
                    wait_s = 20.0 * attempt
                    print(
                        f"  [problemset retry {attempt}/3] ({err_info}), cooling down {wait_s:.0f}s...",
                        file=sys.stderr,
                    )
                    time.sleep(wait_s)

            if not page:
                break
            all_questions.extend(page)
            skip += len(page)
            if skip >= total:
                break

        return all_questions

    def find_latest_accepted_submission_id(self, title_slug: str) -> int | None:
        last_key = None
        offset = 0
        limit = 20

        for _ in range(5):
            res = self.graphql(
                "Submissions",
                QUESTION_SUBMISSIONS_QUERY,
                {
                    "offset": offset,
                    "limit": limit,
                    "lastKey": last_key,
                    "questionSlug": title_slug,
                },
                delay_after=0.5,
            )
            sub_list = (res.get("data") or {}).get("submissionList") or {}
            submissions = sub_list.get("submissions")
            if not isinstance(submissions, list) or not submissions:
                return None

            for sub in submissions:
                if str(sub.get("statusDisplay") or "").strip().lower() == "accepted" and sub.get("id"):
                    return int(sub["id"])

            if not sub_list.get("hasNext"):
                break
            last_key = sub_list.get("lastKey")
            offset += limit

        return None

    def _query_submission_details_once(self, submission_id: int, as_string_literal: bool = False) -> dict:
        arg_literal = f'"{int(submission_id)}"' if as_string_literal else str(int(submission_id))
        query = f"""
        query submissionDetails {{
          submissionDetails(submissionId: {arg_literal}) {{
            {SUBMISSION_DETAILS_FIELDS}
          }}
        }}
        """
        return self.graphql("submissionDetails", query, {})

    def fetch_submission_details(self, submission_id: int, fallback_meta: dict | None = None) -> dict | None:
        meta = fallback_meta or {}
        sid = int(submission_id)
        use_string_arg = False
        graphql_32bit_overflow = False

        # Up to 3 attempts with automatic 60s-window cooldown if LeetCode soft-rate-limits submissionDetails
        for attempt in range(1, 4):
            res = self._query_submission_details_once(sid, as_string_literal=use_string_arg)
            details = (res.get("data") or {}).get("submissionDetails")

            if isinstance(details, dict) and details.get("code"):
                q = details.get("question") or {}
                return {
                    "submissionId": sid,
                    "code": details["code"],
                    "timestamp": int(details.get("timestamp") or 0),
                    "statusCode": int(details.get("statusCode") or 10),
                    "runtime": details.get("runtime"),
                    "memory": details.get("memory"),
                    "lang": details.get("lang"),
                    "question": {
                        "questionId": q.get("questionId") or "",
                        "questionFrontendId": str(
                            q.get("questionFrontendId") or meta.get("frontendId") or ""
                        ).strip(),
                        "title": str(q.get("title") or meta.get("title") or "").strip(),
                        "titleSlug": str(q.get("titleSlug") or meta.get("titleSlug") or "").strip(),
                        "difficulty": str(q.get("difficulty") or meta.get("difficulty") or "Easy").strip(),
                    },
                }

            errors = res.get("errors") or []
            err_text = "; ".join(str(e.get("message") or e) for e in errors)

            # Check for 32-bit GraphQL Int overflow on 2026+ submission IDs (> 2,147,483,647)
            if any(
                kw in err_text.lower()
                for kw in ("32-bit", "cannot represent", "expected type", "int cannot")
            ):
                if not use_string_arg:
                    use_string_arg = True
                    continue
                graphql_32bit_overflow = True
                break

            if attempt < 3:
                cooldown = 20.0 * attempt
                reason = err_text or "submissionDetails returned null (likely 60-req/min rate limit)"
                print(
                    f"    [cooldown {attempt}/2] #{sid}: {reason}. Waiting {cooldown:.0f}s before retry...",
                    file=sys.stderr,
                )
                time.sleep(cooldown)

        # Fallback 1: REST /api/submissions/<slug>/ (supports 64-bit IDs > 2,147,483,647 and missing/old IDs)
        slug = str(meta.get("titleSlug") or "").strip()
        if slug:
            rest_sub = self.rest_fetch_from_question_submissions(slug, target_submission_id=sid)
            if rest_sub and rest_sub.get("code"):
                matched_sid = int(rest_sub.get("id") or sid)
                lang_key = str(rest_sub.get("lang") or "").strip()
                lang_verbose = str(rest_sub.get("lang_name") or lang_key or "Unknown").strip()
                print(f"    [Recovered via REST /api/submissions/{slug}/ -> #{matched_sid}]")
                return {
                    "submissionId": matched_sid,
                    "code": rest_sub["code"],
                    "timestamp": int(rest_sub.get("timestamp") or 0),
                    "statusCode": 10,
                    "runtime": rest_sub.get("runtime"),
                    "memory": rest_sub.get("memory"),
                    "lang": {"name": lang_key, "verboseName": lang_verbose},
                    "question": {
                        "questionId": "",
                        "questionFrontendId": str(meta.get("frontendId") or "").strip(),
                        "title": str(rest_sub.get("title") or meta.get("title") or "").strip(),
                        "titleSlug": slug,
                        "difficulty": str(meta.get("difficulty") or "Easy").strip(),
                    },
                }

        # Fallback 2: Direct submission detail HTML page (when ID > 32-bit or slug unknown)
        if graphql_32bit_overflow or sid > 2147483647:
            page_res = self.rest_fetch_from_submission_page(sid)
            if page_res:
                code, lang_key = page_res
                print(f"    [Recovered via /submissions/detail/{sid}/]")
                return {
                    "submissionId": sid,
                    "code": code,
                    "timestamp": 0,
                    "statusCode": 10,
                    "runtime": None,
                    "memory": None,
                    "lang": {"name": lang_key, "verboseName": lang_key or "Unknown"},
                    "question": {
                        "questionId": "",
                        "questionFrontendId": str(meta.get("frontendId") or "").strip(),
                        "title": str(meta.get("title") or "").strip(),
                        "titleSlug": slug,
                        "difficulty": str(meta.get("difficulty") or "Easy").strip(),
                    },
                }

        return None


def run_sync(
    session_cookie: str,
    csrf_token: str = "",
    dry_run: bool = False,
    max_fetch: int = 0,
    request_delay: float = 1.15,
    readme_path: Path | None = None,
    repo_root: Path | None = None,
) -> dict:
    client = LeetCodeClient(
        session_cookie=session_cookie,
        csrf_token=csrf_token,
        request_delay=request_delay,
    )
    username = client.verify_login()
    print(f"Authenticated with LeetCode as: {username}")

    state = scan_readme_state(readme_path=readme_path, repo_root=repo_root)
    covered_front_ids: set[str] = set(state["covered_front_ids"])
    missing_entries: list[dict] = state["missing_entries"]

    print(
        f"README status: {len(covered_front_ids)} distinct problems listed, "
        f"{len(missing_entries)} rows missing local solution files."
    )

    fetched_submissions: list[dict] = []
    fetch_count = 0

    # Phase 1: Backfill any README rows that don't have local solution files yet
    for idx, entry in enumerate(missing_entries, 1):
        if max_fetch > 0 and fetch_count >= max_fetch:
            print(f"Reached --max-fetch={max_fetch}; stopping early.")
            break
        sub_id = int(entry["submissionId"])
        label = f"{entry['frontendId']}. {entry['title']}".strip(". ")
        print(f"  [Backfill {idx}/{len(missing_entries)}] Fetching #{sub_id} ({label})...")
        details = client.fetch_submission_details(sub_id, fallback_meta=entry)
        fetch_count += 1
        if details:
            fetched_submissions.append(details)
        else:
            print(f"    Warning: Could not fetch code for submission {sub_id} ({label})", file=sys.stderr)

    # Phase 2: Discover newly solved ("AC") problems from any device that aren't in README.md yet
    if max_fetch <= 0 or fetch_count < max_fetch:
        recent_by_slug: dict[str, int] = {}
        for item in client.fetch_recent_accepted(username, limit=20):
            slug = str(item.get("titleSlug") or "").strip()
            if slug and slug not in recent_by_slug and item.get("id"):
                recent_by_slug[slug] = int(item["id"])

        all_solved = client.fetch_all_solved_questions()
        new_questions = [
            q
            for q in all_solved
            if str(q.get("questionFrontendId") or "").strip()
            and str(q.get("questionFrontendId") or "").strip() not in covered_front_ids
        ]

        print(f"Account status: {len(all_solved)} total solved on LeetCode, {len(new_questions)} new to add to repo.")

        for idx, q in enumerate(new_questions, 1):
            if max_fetch > 0 and fetch_count >= max_fetch:
                print(f"Reached --max-fetch={max_fetch}; stopping early.")
                break
            front_id = str(q.get("questionFrontendId") or "").strip()
            title = str(q.get("title") or "").strip()
            slug = str(q.get("titleSlug") or "").strip()
            diff = str(q.get("difficulty") or "Easy").strip()

            sub_id = recent_by_slug.get(slug) or client.find_latest_accepted_submission_id(slug)
            if not sub_id:
                # Also try REST /api/submissions/<slug>/ directly in case submissionList returned 64-bit ID issues
                rest_sub = client.rest_fetch_from_question_submissions(slug)
                if rest_sub and rest_sub.get("code"):
                    lang_key = str(rest_sub.get("lang") or "").strip()
                    lang_verbose = str(rest_sub.get("lang_name") or lang_key or "Unknown").strip()
                    fetched_submissions.append(
                        {
                            "submissionId": int(rest_sub.get("id") or 0),
                            "code": rest_sub["code"],
                            "timestamp": int(rest_sub.get("timestamp") or 0),
                            "statusCode": 10,
                            "runtime": rest_sub.get("runtime"),
                            "memory": rest_sub.get("memory"),
                            "lang": {"name": lang_key, "verboseName": lang_verbose},
                            "question": {
                                "questionId": "",
                                "questionFrontendId": front_id,
                                "title": title,
                                "titleSlug": slug,
                                "difficulty": diff,
                            },
                        }
                    )
                    covered_front_ids.add(front_id)
                    fetch_count += 1
                    continue

                print(f"    Warning: No Accepted submission found for {front_id}. {title}", file=sys.stderr)
                continue

            print(f"  [New {idx}/{len(new_questions)}] Fetching {front_id}. {title} (submission #{sub_id})...")
            details = client.fetch_submission_details(
                sub_id,
                fallback_meta={
                    "frontendId": front_id,
                    "title": title,
                    "titleSlug": slug,
                    "difficulty": diff,
                },
            )
            fetch_count += 1
            if details:
                fetched_submissions.append(details)
                covered_front_ids.add(front_id)

    if not fetched_submissions:
        print("Everything is already synced and up to date!")
        return {"files_written": 0, "rows_updated": 0, "rows_added": 0}

    stats = apply_submissions_to_repo(
        fetched_submissions,
        dry_run=dry_run,
        readme_path=readme_path,
        repo_root=repo_root,
    )
    mode = "[DRY RUN] " if dry_run else ""
    print(
        f"{mode}Sync summary:\n"
        f"  - Solution files written: {stats['files_written']}\n"
        f"  - Existing README rows updated: {stats['rows_updated']}\n"
        f"  - New README rows added: {stats['rows_added']}"
    )
    return stats


def main() -> None:
    parser = argparse.ArgumentParser(description="Sync solved LeetCode submissions to local files and README.md.")
    parser.add_argument("--dry-run", action="store_true", help="Preview sync without modifying files")
    parser.add_argument(
        "--max-fetch",
        type=int,
        default=0,
        help="Optional cap on how many submissions to fetch in a single run (0 = no limit)",
    )
    parser.add_argument(
        "--delay",
        type=float,
        default=1.15,
        help="Seconds to wait between LeetCode API calls (default 1.15s to stay under 60 req/min)",
    )
    args = parser.parse_args()

    load_dotenv_if_present(REPO_ROOT / ".env")
    session = os.environ.get("LEETCODE_SESSION", "").strip()
    csrf = os.environ.get("LEETCODE_CSRF_TOKEN", "") or os.environ.get("CSRFTOKEN", "")

    if not session:
        print(
            "Error: LEETCODE_SESSION environment variable is not set.\n"
            "  - In GitHub Actions: add LEETCODE_SESSION (and LEETCODE_CSRF_TOKEN) under\n"
            "    Settings -> Secrets and variables -> Actions.\n"
            "  - Locally: add LEETCODE_SESSION=... to a .env file in the repo root.",
            file=sys.stderr,
        )
        sys.exit(1)

    try:
        run_sync(
            session_cookie=session,
            csrf_token=csrf,
            dry_run=args.dry_run,
            max_fetch=args.max_fetch,
            request_delay=args.delay,
            readme_path=README_PATH,
            repo_root=REPO_ROOT,
        )
    except LeetCodeSyncError as exc:
        print(f"Sync Error: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
