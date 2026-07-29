# Seen Listings — Scan Deduplication State

Machine-maintained state file for the scan procedure in [07-scan-guide.md](../07-scan-guide.md).
The scan guide's Step 1 and Step 5 read and write this file.

**Do not edit by hand** except to remove a stale entry you want re-surfaced.

## How it's used

- **Step 1 (Load):** Read every URL in the table below. Any URL here is NOT new.
- **Step 5 (Update):** Append every newly-verified URL found this run.

Dedupe on the **canonical URL** — strip query params like `?gh_src=`, `?utm_source=`,
`&ref=` before comparing. The same job posted to two boards is still one job; when you
spot a duplicate, keep the company's own career page URL as canonical.

## Seen

| First Seen | Company | Role | URL | Last Verified | Status |
|---|---|---|---|---|---|
| *(empty — populated by first scan)* | | | | | |

**Status values:** `live` (confirmed open) · `dead` (404 / removed) · `applied` · `unverifiable` (JS-rendered or login wall)

## Confirmed Dead — Do Not Re-Check

Once a listing is confirmed dead, move it here so scans stop spending time on it.

| Company | Role | URL | Died |
|---|---|---|---|
| *(none yet)* | | | |

## Scan Log

One line per scan run, so you can see cadence and yield over time.

| Date | Sources Checked | New Found | Notes |
|---|---|---|---|
| *(none yet)* | | | |
