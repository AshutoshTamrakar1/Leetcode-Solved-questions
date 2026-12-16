# Multi-Device LeetCode Sync Setup

This repository automatically syncs your Accepted LeetCode solutions into `Easy/`, `Medium/`, and `Hard/` folders and updates the root [`README.md`](../README.md) table with both `[Code](...)` and `[Link](...)` — **from the cloud via GitHub Actions**, so it works across **all devices** (laptops, college/work computers, tablets, phones) with zero browser extensions.

---

## One-Time Cloud Setup (GitHub Actions)

### 1. Copy Your 2 LeetCode Cookies (Once, from any browser)
1. Sign in to [leetcode.com](https://leetcode.com).
2. Press `F12` (Developer Tools) -> **Application** tab (or **Storage** in Firefox) -> **Cookies** -> `https://leetcode.com`.
3. Copy the values of:
   - `LEETCODE_SESSION`
   - `csrftoken`

### 2. Add Them to GitHub Repository Secrets
1. Open your GitHub repository -> **Settings** -> **Secrets and variables** -> **Actions**.
2. Click **New repository secret** and add:
   - Name: `LEETCODE_SESSION` -> Value: *(paste `LEETCODE_SESSION`)*
   - Name: `LEETCODE_CSRF_TOKEN` -> Value: *(paste `csrftoken`)*
3. In **Settings** -> **Actions** -> **General** -> **Workflow permissions**, ensure **Read and write permissions** is selected and click **Save**.

### 3. Push & Run!
Once this workflow is pushed to GitHub:
- **Automatic Weekly Sync**: Runs once a week every **Sunday at 19:00 UTC** (**Monday 12:30 AM IST**). Solve questions on *any* device during the week and GitHub will automatically pull the new Accepted solutions, create the files in `Easy/`, `Medium/`, or `Hard/`, and append them to `README.md`.
- **Sync Anytime from Any Device**: Open your repo on GitHub (even on your phone) -> **Actions** -> **Sync LeetCode Solutions** -> **Run workflow**.
  - On the very **first run**, it will automatically backfill all **293 existing problems** in `README.md` plus any newer problems solved on your account!

> **Note:** When LeetCode eventually expires your login session (usually after several weeks/months), just refresh `LEETCODE_SESSION` and `LEETCODE_CSRF_TOKEN` in GitHub Secrets.

---

## Optional Local / Fallback Ways to Sync

- **From any terminal with Python 3** (no `pip install` needed):
  Create a `.env` file in the repo root (gitignored):
  ```ini
  LEETCODE_SESSION=your_leetcode_session_value
  LEETCODE_CSRF_TOKEN=your_csrftoken_value
  ```
  Then run:
  ```powershell
  python scripts/sync_leetcode.py
  ```

- **From any desktop browser console (no cookies/secrets needed)**:
  Paste [`scripts/browser_export.js`](browser_export.js) into the DevTools Console on `https://leetcode.com` to download `leetcode_export.json`, then run:
  ```powershell
  python scripts/import_solutions.py
  ```
