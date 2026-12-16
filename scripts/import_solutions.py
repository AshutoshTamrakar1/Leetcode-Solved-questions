#!/usr/bin/env python3
"""Import exported LeetCode solutions into difficulty folders and update README.md.

Usage:
    python scripts/import_solutions.py [path/to/leetcode_export.json]

If no path is passed, automatically checks:
  1. ./leetcode_export.json
  2. ~/Downloads/leetcode_export.json (latest matching file)
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
README_PATH = REPO_ROOT / "README.md"

LANG_EXTENSIONS: dict[str, str] = {
    "cpp": ".cpp",
    "c++": ".cpp",
    "java": ".java",
    "python": ".py",
    "python3": ".py",
    "pythondata": ".py",
    "c": ".c",
    "csharp": ".cs",
    "c#": ".cs",
    "javascript": ".js",
    "typescript": ".ts",
    "php": ".php",
    "swift": ".swift",
    "kotlin": ".kt",
    "dart": ".dart",
    "golang": ".go",
    "go": ".go",
    "ruby": ".rb",
    "scala": ".scala",
    "rust": ".rs",
    "racket": ".rkt",
    "erlang": ".erl",
    "elixir": ".ex",
    "mysql": ".sql",
    "mssql": ".sql",
    "oraclesql": ".sql",
    "postgresql": ".sql",
    "sql": ".sql",
    "bash": ".sh",
}

COMMENT_PREFIXES: dict[str, str] = {
    ".py": "#",
    ".rb": "#",
    ".sh": "#",
    ".ex": "#",
    ".sql": "--",
    ".rkt": ";",
    ".erl": "%",
}

DIFFICULTY_BADGES: dict[str, str] = {
    "Easy": "![easy](https://img.shields.io/badge/-Easy-green)",
    "Medium": "![medium](https://img.shields.io/badge/-Medium-yellow)",
    "Hard": "![hard](https://img.shields.io/badge/-Hard-red)",
}

SUB_URL_RE = re.compile(
    r"https?://leetcode\.com/(?:problems/[^/\s)]+/submissions|submissions/detail)/(\d+)[^)\s]*"
)
CODE_LINK_RE = re.compile(r"\[Code\]\(((?:Easy|Medium|Hard)/[^)\s]+)\)", re.IGNORECASE)
NAME_RE = re.compile(r"\[(\d+)\.\s*([^\]]+)\]\(([^)]+)\)")
DIFF_RE = re.compile(r"!\[(easy|medium|hard)\]", re.IGNORECASE)


def slugify(text: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug or "solution"


def normalize_difficulty(diff: str | None) -> str:
    if not diff:
        return "Easy"
    cap = diff.strip().capitalize()
    return cap if cap in ("Easy", "Medium", "Hard") else "Easy"


def resolve_lang(lang_field: dict | str | None) -> tuple[str, str, str]:
    """Return (lang_key, verbose_name, file_extension)."""
    if isinstance(lang_field, dict):
        key = str(lang_field.get("name") or "").strip().lower()
        verbose = str(lang_field.get("verboseName") or key or "Unknown").strip()
    elif isinstance(lang_field, str):
        key = lang_field.strip().lower()
        verbose = lang_field.strip() or "Unknown"
    else:
        key, verbose = "", "Unknown"
    ext = LANG_EXTENSIONS.get(key, ".txt")
    return key, verbose, ext


def format_solution_file(
    code: str,
    frontend_id: str,
    title: str,
    title_slug: str,
    difficulty: str,
    verbose_lang: str,
    ext: str,
    submission_url: str,
) -> str:
    prefix = COMMENT_PREFIXES.get(ext, "//")
    problem_url = f"https://leetcode.com/problems/{title_slug}/"
    header_lines = [
        f"{prefix} Problem: {frontend_id}. {title}",
        f"{prefix} Link: {problem_url}",
        f"{prefix} Difficulty: {difficulty}",
        f"{prefix} Language: {verbose_lang}",
        f"{prefix} Submission: {submission_url}",
    ]
    clean_code = code.replace("\r\n", "\n").rstrip() + "\n"
    return "\n".join(header_lines) + "\n\n" + clean_code


def scan_readme_state(readme_path: Path | None = None, repo_root: Path | None = None) -> dict:
    """Inspect README.md and return covered question IDs and rows still missing local solution files."""
    target_readme = readme_path or README_PATH
    target_root = repo_root or REPO_ROOT
    lines = target_readme.read_text(encoding="utf-8").splitlines()

    covered_front_ids: set[str] = set()
    covered_sub_ids: set[int] = set()
    missing_entries: list[dict] = []
    seen_missing_sub_ids: set[int] = set()

    for idx, line in enumerate(lines, 1):
        if "|" not in line or idx <= 7:
            continue
        parts = [p.strip() for p in line.split("|")]
        if len(parts) < 4:
            continue
        _, name_col, diff_col, solved_col = parts[0], parts[1], parts[2], parts[3]

        m_name = NAME_RE.search(name_col)
        m_diff = DIFF_RE.search(diff_col)
        m_sub = SUB_URL_RE.search(solved_col)
        m_code = CODE_LINK_RE.search(solved_col)

        if m_name:
            covered_front_ids.add(m_name.group(1).strip())
        if m_sub:
            sub_id = int(m_sub.group(1))
            covered_sub_ids.add(sub_id)
        else:
            continue

        has_local_file = False
        if m_code:
            code_rel = m_code.group(1).strip()
            if (target_root / code_rel).is_file():
                has_local_file = True

        if not has_local_file and sub_id not in seen_missing_sub_ids:
            seen_missing_sub_ids.add(sub_id)
            prob_url = m_name.group(3).strip() if m_name else ""
            m_slug = re.search(r"leetcode\.com/problems/([^/\s)]+)", prob_url)
            missing_entries.append(
                {
                    "submissionId": sub_id,
                    "frontendId": m_name.group(1).strip() if m_name else "",
                    "title": m_name.group(2).strip() if m_name else "",
                    "titleSlug": m_slug.group(1) if m_slug else "",
                    "difficulty": m_diff.group(1).capitalize() if m_diff else "Easy",
                }
            )

    return {
        "covered_front_ids": covered_front_ids,
        "covered_sub_ids": covered_sub_ids,
        "missing_entries": missing_entries,
    }


def apply_submissions_to_repo(
    submissions: list[dict],
    dry_run: bool = False,
    readme_path: Path | None = None,
    repo_root: Path | None = None,
) -> dict:
    """Write solution files into Easy/, Medium/, Hard/ and update/append rows in README.md."""
    target_readme = readme_path or README_PATH
    target_root = repo_root or REPO_ROOT

    by_sub_id: dict[int, dict] = {}
    by_front_id: dict[str, dict] = {}

    for item in submissions:
        code = item.get("code")
        if not code:
            continue
        sub_id = int(item["submissionId"])
        by_sub_id[sub_id] = item
        q = item.get("question") or {}
        front_id = str(q.get("questionFrontendId") or "").strip()
        if front_id:
            prev = by_front_id.get(front_id)
            if not prev or int(item.get("timestamp") or 0) >= int(prev.get("timestamp") or 0):
                by_front_id[front_id] = item

    readme_lines = target_readme.read_text(encoding="utf-8").splitlines()
    updated_lines: list[str] = []
    covered_front_ids: set[str] = set()
    covered_sub_ids: set[int] = set()
    files_to_write: dict[str, str] = {}
    max_row_number = 0
    rows_updated = 0

    for idx, line in enumerate(readme_lines, 1):
        if "|" not in line or idx <= 7:
            updated_lines.append(line)
            continue

        parts = [p.strip() for p in line.split("|")]
        if len(parts) < 4:
            updated_lines.append(line)
            continue

        row_col, name_col, diff_col, solved_col = parts[0], parts[1], parts[2], parts[3]
        if row_col.isdigit():
            max_row_number = max(max_row_number, int(row_col))

        m_name = NAME_RE.search(name_col)
        m_diff = DIFF_RE.search(diff_col)
        m_sub = SUB_URL_RE.search(solved_col)

        if not (m_name and m_sub):
            updated_lines.append(line)
            continue

        front_id = m_name.group(1).strip()
        readme_title = m_name.group(2).strip()
        prob_url = m_name.group(3).strip()
        sub_url = m_sub.group(0).strip()
        sub_id = int(m_sub.group(1))

        covered_front_ids.add(front_id)
        covered_sub_ids.add(sub_id)

        item = by_sub_id.get(sub_id) or by_front_id.get(front_id)
        if not item:
            updated_lines.append(line)
            continue

        q = item.get("question") or {}
        title = str(q.get("title") or readme_title).strip()
        m_slug = re.search(r"leetcode\.com/problems/([^/\s)]+)", prob_url)
        title_slug = str(
            q.get("titleSlug") or (m_slug.group(1) if m_slug else "") or slugify(title)
        ).strip()
        readme_diff = m_diff.group(1).capitalize() if m_diff else None
        difficulty = normalize_difficulty(q.get("difficulty") or readme_diff)
        _, verbose_lang, ext = resolve_lang(item.get("lang"))

        safe_front_id = re.sub(r"\s+", "-", str(q.get("questionFrontendId") or front_id).strip())
        rel_path = f"{difficulty}/{safe_front_id}-{title_slug}{ext}"

        chosen_sub_url = (
            sub_url
            if int(item["submissionId"]) == sub_id
            else f"https://leetcode.com/problems/{title_slug}/submissions/{int(item['submissionId'])}/"
        )

        file_content = format_solution_file(
            code=item["code"],
            frontend_id=safe_front_id,
            title=title,
            title_slug=title_slug,
            difficulty=difficulty,
            verbose_lang=verbose_lang,
            ext=ext,
            submission_url=chosen_sub_url,
        )
        files_to_write[rel_path] = file_content

        clean_prob_url = prob_url
        if "/submissions/" in clean_prob_url:
            clean_prob_url = f"https://leetcode.com/problems/{title_slug}/description/"

        clean_name_col = f"[{safe_front_id}. {readme_title}]({clean_prob_url})"
        badge_col = diff_col if m_diff else DIFFICULTY_BADGES[difficulty]
        new_solved_col = f"[Code]({rel_path}) · [Link]({chosen_sub_url})"

        new_line = f" {row_col} | {clean_name_col} | {badge_col} | {new_solved_col}"
        updated_lines.append(new_line)
        if new_line != line:
            rows_updated += 1

    rows_added = 0
    extra_items = [
        item
        for item in submissions
        if item.get("code")
        and int(item["submissionId"]) not in covered_sub_ids
        and str((item.get("question") or {}).get("questionFrontendId") or "").strip()
        not in covered_front_ids
        and (item.get("statusCode") in (None, 10))
    ]
    extra_items.sort(key=lambda x: int(x.get("timestamp") or 0))

    for item in extra_items:
        q = item.get("question") or {}
        front_id = str(q.get("questionFrontendId") or "").strip()
        title = str(q.get("title") or "").strip()
        if not (front_id and title):
            continue
        if front_id in covered_front_ids:
            continue
        covered_front_ids.add(front_id)

        title_slug = str(q.get("titleSlug") or slugify(title)).strip()
        difficulty = normalize_difficulty(q.get("difficulty"))
        _, verbose_lang, ext = resolve_lang(item.get("lang"))
        safe_front_id = re.sub(r"\s+", "-", front_id)
        sub_id = int(item["submissionId"])
        sub_url = f"https://leetcode.com/problems/{title_slug}/submissions/{sub_id}/"
        prob_url = f"https://leetcode.com/problems/{title_slug}/description/"
        rel_path = f"{difficulty}/{safe_front_id}-{title_slug}{ext}"

        files_to_write[rel_path] = format_solution_file(
            code=item["code"],
            frontend_id=safe_front_id,
            title=title,
            title_slug=title_slug,
            difficulty=difficulty,
            verbose_lang=verbose_lang,
            ext=ext,
            submission_url=sub_url,
        )

        max_row_number += 1
        rows_added += 1
        badge = DIFFICULTY_BADGES[difficulty]
        updated_lines.append(
            f" {max_row_number} | [{safe_front_id}. {title}]({prob_url}) | {badge} | [Code]({rel_path}) · [Link]({sub_url})"
        )

    if not dry_run and (files_to_write or rows_updated or rows_added):
        for rel_path, content in files_to_write.items():
            full_path = target_root / rel_path
            full_path.parent.mkdir(parents=True, exist_ok=True)
            full_path.write_text(content, encoding="utf-8")
        target_readme.write_text("\n".join(updated_lines) + "\n", encoding="utf-8")

    return {
        "files_written": len(files_to_write),
        "rows_updated": rows_updated,
        "rows_added": rows_added,
    }


def find_export_file(explicit_path: str | None) -> Path:
    if explicit_path:
        p = Path(explicit_path).expanduser().resolve()
        if not p.is_file():
            raise FileNotFoundError(f"Export file not found: {p}")
        return p

    local_candidate = REPO_ROOT / "leetcode_export.json"
    if local_candidate.is_file():
        return local_candidate

    downloads_dir = Path.home() / "Downloads"
    if downloads_dir.is_dir():
        matches = sorted(
            downloads_dir.glob("leetcode_export*.json"),
            key=lambda f: f.stat().st_mtime,
            reverse=True,
        )
        if matches:
            return matches[0]

    raise FileNotFoundError(
        "Could not find leetcode_export.json in the repo root or ~/Downloads. "
        "Run scripts/sync_leetcode.py, or run scripts/browser_export.js on https://leetcode.com first."
    )


def import_export(export_path: Path, dry_run: bool = False) -> dict:
    payload = json.loads(export_path.read_text(encoding="utf-8"))
    submissions = payload.get("submissions", payload if isinstance(payload, list) else [])
    stats = apply_submissions_to_repo(
        submissions,
        dry_run=dry_run,
        readme_path=README_PATH,
        repo_root=REPO_ROOT,
    )
    stats["export_path"] = str(export_path)
    return stats


def main() -> None:
    parser = argparse.ArgumentParser(description="Import exported LeetCode solutions into repo.")
    parser.add_argument("input", nargs="?", help="Path to leetcode_export.json")
    parser.add_argument("--dry-run", action="store_true", help="Preview changes without writing files")
    args = parser.parse_args()

    try:
        export_path = find_export_file(args.input)
    except FileNotFoundError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)

    stats = import_export(export_path, dry_run=args.dry_run)
    mode = "[DRY RUN] " if args.dry_run else ""
    print(
        f"{mode}Imported from {stats['export_path']}:\n"
        f"  - Solution files written: {stats['files_written']}\n"
        f"  - Existing README rows updated: {stats['rows_updated']}\n"
        f"  - New README rows added: {stats['rows_added']}"
    )


if __name__ == "__main__":
    main()
