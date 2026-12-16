#!/usr/bin/env python3
"""Generate scripts/browser_export.js from the submission IDs in README.md."""

from __future__ import annotations

import json
import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
README_PATH = REPO_ROOT / "README.md"
OUT_PATH = REPO_ROOT / "scripts" / "browser_export.js"

SUB_URL_RE = re.compile(
    r"https?://leetcode\.com/(?:problems/([^/\s)]+)/submissions|submissions/detail)/(\d+)"
)
NAME_RE = re.compile(r"\[(\d+)\.\s*([^\]]+)\]\((https?://leetcode\.com/problems/([^/\s)]+)[^)]*)\)")
DIFF_RE = re.compile(r"!\[(easy|medium|hard)\]", re.IGNORECASE)


def extract_entries_from_readme(readme_text: str) -> list[dict]:
    entries: list[dict] = []
    seen_ids: set[int] = set()

    for idx, line in enumerate(readme_text.splitlines(), 1):
        if "|" not in line or idx <= 7:
            continue
        parts = [p.strip() for p in line.split("|")]
        if len(parts) < 4:
            continue
        _, name_col, diff_col, solved_col = parts[0], parts[1], parts[2], parts[3]
        m_sub = SUB_URL_RE.search(solved_col)
        if not m_sub:
            continue
        sub_id = int(m_sub.group(2))
        if sub_id in seen_ids:
            continue
        seen_ids.add(sub_id)

        m_name = NAME_RE.search(name_col)
        m_diff = DIFF_RE.search(diff_col)
        slug = (m_name.group(4) if m_name else None) or m_sub.group(1) or ""
        entries.append(
            {
                "submissionId": sub_id,
                "frontendId": m_name.group(1) if m_name else "",
                "title": m_name.group(2).strip() if m_name else "",
                "titleSlug": slug,
                "difficulty": m_diff.group(1).capitalize() if m_diff else "Easy",
            }
        )
    return entries


JS_TEMPLATE = """// LeetCode Bulk Solution Exporter for Leetcode-Solved-questions
// Usage:
//   1. Open https://leetcode.com in your browser (make sure you are logged in).
//   2. Open DevTools (F12 or Ctrl+Shift+I) -> Console tab.
//   3. Paste this entire file into the Console and press Enter.
//   4. Wait ~25 seconds for `leetcode_export.json` to automatically download,
//      then run: python scripts/import_solutions.py

(async () => {
  if (!location.hostname.endsWith('leetcode.com')) {
    alert('Please run this script on https://leetcode.com while logged in.');
    return;
  }

  const ENTRIES = __ENTRIES_JSON__;

  function getCsrfToken() {
    const match = document.cookie.match(/(?:^|;\\s*)csrftoken=([^;]+)/);
    return match ? decodeURIComponent(match[1]) : '';
  }

  async function graphqlRequest(operationName, query, variables, retries = 3) {
    for (let attempt = 1; attempt <= retries; attempt++) {
      const res = await fetch('/graphql/', {
        method: 'POST',
        credentials: 'same-origin',
        headers: {
          'Content-Type': 'application/json',
          'x-csrftoken': getCsrfToken(),
        },
        body: JSON.stringify({ operationName, query, variables }),
      });

      if (res.status === 429 || res.status >= 500) {
        const waitMs = 1200 * attempt;
        console.warn(`[LeetCode Export] HTTP ${res.status}, retrying in ${waitMs}ms...`);
        await new Promise((r) => setTimeout(r, waitMs));
        continue;
      }

      if (!res.ok) {
        throw new Error(`HTTP ${res.status}: ${res.statusText}`);
      }
      return await res.json();
    }
    throw new Error(`Failed ${operationName} after ${retries} attempts`);
  }

  // Build floating progress UI on the page
  const existingBox = document.getElementById('lc-export-overlay');
  if (existingBox) existingBox.remove();

  const overlay = document.createElement('div');
  overlay.id = 'lc-export-overlay';
  Object.assign(overlay.style, {
    position: 'fixed',
    right: '20px',
    bottom: '20px',
    zIndex: '2147483647',
    width: '340px',
    padding: '16px',
    borderRadius: '12px',
    background: '#1e1e2e',
    color: '#cdd6f4',
    fontFamily: 'system-ui, -apple-system, sans-serif',
    fontSize: '13px',
    boxShadow: '0 10px 30px rgba(0,0,0,0.45)',
    border: '1px solid #45475a',
  });

  const titleEl = document.createElement('div');
  titleEl.style.fontWeight = '700';
  titleEl.style.marginBottom = '8px';
  titleEl.style.fontSize = '14px';
  titleEl.textContent = 'Exporting LeetCode Solutions...';

  const statusEl = document.createElement('div');
  statusEl.style.marginBottom = '10px';
  statusEl.style.color = '#a6adc8';
  statusEl.textContent = 'Checking login status...';

  const progressEl = document.createElement('progress');
  progressEl.max = ENTRIES.length;
  progressEl.value = 0;
  progressEl.style.width = '100%';
  progressEl.style.height = '10px';

  overlay.append(titleEl, statusEl, progressEl);
  document.body.appendChild(overlay);

  // 1. Verify signed-in state
  const authData = await graphqlRequest(
    'globalData',
    `query globalData { userStatus { username isSignedIn } }`,
    {}
  );
  const userStatus = authData?.data?.userStatus;
  if (!userStatus?.isSignedIn) {
    titleEl.textContent = 'Not Logged In';
    statusEl.textContent = 'Please sign in to LeetCode first, then run this script again.';
    statusEl.style.color = '#f38ba8';
    return;
  }

  console.log(`[LeetCode Export] Signed in as ${userStatus.username}`);

  // Also check recent 20 accepted submissions in case any new problems were solved recently
  const seenSubIds = new Set(ENTRIES.map((e) => Number(e.submissionId)));
  const seenFrontIds = new Set(ENTRIES.map((e) => String(e.frontendId)).filter(Boolean));

  try {
    const recentRes = await graphqlRequest(
      'recentAcSubmissions',
      `query recentAcSubmissions($username: String!, $limit: Int!) {
        recentAcSubmissionList(username: $username, limit: $limit) {
          id
          title
          titleSlug
          timestamp
        }
      }`,
      { username: userStatus.username, limit: 20 }
    );
    const recentList = recentRes?.data?.recentAcSubmissionList || [];
    for (const item of recentList) {
      const sid = Number(item.id);
      if (sid && !seenSubIds.has(sid)) {
        seenSubIds.add(sid);
        ENTRIES.push({
          submissionId: sid,
          frontendId: '',
          title: item.title || '',
          titleSlug: item.titleSlug || '',
          difficulty: '',
          isRecentExtra: true,
        });
      }
    }
  } catch (err) {
    console.warn('[LeetCode Export] Could not fetch recentAcSubmissionList:', err);
  }

  progressEl.max = ENTRIES.length;

  const SUBMISSION_QUERY = `
    query submissionDetails($submissionId: Int!) {
      submissionDetails(submissionId: $submissionId) {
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
      }
    }
  `;

  const results = [];
  const failures = [];
  let completed = 0;

  const CONCURRENCY = 3;
  let cursor = 0;

  async function worker() {
    while (cursor < ENTRIES.length) {
      const idx = cursor++;
      const entry = ENTRIES[idx];
      try {
        const resp = await graphqlRequest('submissionDetails', SUBMISSION_QUERY, {
          submissionId: Number(entry.submissionId),
        });
        const details = resp?.data?.submissionDetails;
        if (details && details.code) {
          const q = details.question || {};
          const frontId = String(q.questionFrontendId || entry.frontendId || '');
          // Skip recent extra if that problem is already covered by README entries
          if (entry.isRecentExtra && frontId && seenFrontIds.has(frontId)) {
            // Already have the user's linked README submission for this question
          } else {
            if (frontId) seenFrontIds.add(frontId);
            results.push({
              submissionId: Number(entry.submissionId),
              code: details.code,
              timestamp: details.timestamp,
              statusCode: details.statusCode,
              runtime: details.runtime,
              memory: details.memory,
              lang: details.lang,
              question: {
                questionId: q.questionId || '',
                questionFrontendId: frontId,
                title: q.title || entry.title || '',
                titleSlug: q.titleSlug || entry.titleSlug || '',
                difficulty: q.difficulty || entry.difficulty || 'Easy',
              },
            });
          }
        } else {
          failures.push({ submissionId: entry.submissionId, title: entry.title, error: resp?.errors || 'No code returned' });
        }
      } catch (err) {
        failures.push({ submissionId: entry.submissionId, title: entry.title, error: String(err) });
      } finally {
        completed++;
        progressEl.value = completed;
        statusEl.textContent = `[${completed}/${ENTRIES.length}] ${entry.frontendId ? entry.frontendId + '. ' : ''}${entry.title}`;
        await new Promise((r) => setTimeout(r, 150));
      }
    }
  }

  await Promise.all(Array.from({ length: CONCURRENCY }, () => worker()));

  const payload = {
    exportedAt: new Date().toISOString(),
    username: userStatus.username,
    totalExported: results.length,
    totalFailed: failures.length,
    submissions: results,
    failures,
  };

  const blob = new Blob([JSON.stringify(payload, null, 2)], { type: 'application/json' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = 'leetcode_export.json';
  document.body.appendChild(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 5000);

  titleEl.textContent = 'Export Complete!';
  statusEl.style.color = '#a6e3a1';
  statusEl.textContent = `Downloaded leetcode_export.json (${results.length} solutions${failures.length ? `, ${failures.length} failed` : ''}). Run: python scripts/import_solutions.py`;
  console.log('[LeetCode Export] Finished:', payload);
})();
"""


def main() -> None:
    readme_text = README_PATH.read_text(encoding="utf-8")
    entries = extract_entries_from_readme(readme_text)
    js_code = JS_TEMPLATE.replace("__ENTRIES_JSON__", json.dumps(entries, indent=2))
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(js_code, encoding="utf-8")
    print(f"Generated {OUT_PATH} with {len(entries)} unique submission IDs.")


if __name__ == "__main__":
    main()
