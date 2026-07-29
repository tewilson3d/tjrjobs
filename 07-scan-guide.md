# Scan Guide — Scheduled Job Scan Procedure

## Objective
Run periodic job scans, deduplicate against previously seen listings, flag new ones, and deliver results to your preferred channel.

## Output Channel

Choose where scan results go:
- **Discord:** Channel ID `[YOUR_DISCORD_CHANNEL_ID]`
- **Slack:** Channel/webhook URL `[YOUR_SLACK_WEBHOOK]`
- **File:** Append to a local file (e.g., `scan-results.md`)
- **Stdout:** Print to terminal (default)

*Configure your preferred output method. If using Discord or Slack, set up the integration separately.*

## Scan Procedure

### Step 1 — Load seen URLs
Read [scan-state/seen-listings.md](scan-state/seen-listings.md). Any URL in that file is
NOT new. Dedupe on canonical URL — strip `?gh_src=`, `?utm_source=`, `&ref=` before comparing.

### Step 2 — Search for listings

**Primary method: Direct career page checks** (more reliable than search engines)

Check these career pages directly every scan. Replace with your target companies:

- [COMPANY 1 CAREERS URL — e.g., "https://boards.greenhouse.io/companyname"]
- [COMPANY 2 CAREERS URL]
- [COMPANY 3 CAREERS URL]
- [COMPANY 4 CAREERS URL]
- [COMPANY 5 CAREERS URL]
- [ADD MORE — pull from your 04-companies-guide.md Tier 1 and Tier 2 lists]

**Games-industry job boards** (higher yield than general search for this discipline):

- https://hitmarker.net/jobs — search "technical artist", filter Remote
- https://www.workwithindies.com/ — strong remote filter
- https://tech-artists.org/ — the discipline's own community board
- https://www.artstation.com/jobs — filter Technical Art
- https://remoteok.com/ and https://weworkremotely.com/ — remote-native
- Amir Satvat's games job resources — community-maintained, widely used post-layoffs

**Secondary: Web search** (rotate, focus on last 7 days):

- `technical art director remote`
- `principal technical artist remote`
- `lead technical artist remote rigging`
- `technical artist AI pipeline jobs`
- `character TD remote games`
- `rigging technical artist remote`
- `pipeline technical artist remote Maya Python`
- `technical artist Unreal remote`
- `AI content pipeline technical artist`
- `tools engineer games remote Python`

**Filter rules for this search:**
- **Remote is mandatory** — discard hybrid/on-site immediately, regardless of fit
- Discard anything with a stated base below $150k
- Flag anything mentioning AI/generative pipelines as **high priority** — that's the
  differentiator match

### Step 3 — Verify every listing
**NEVER report a listing without loading the actual page to confirm it's live.**
- If 404 / "job has been removed" → discard
- If JS-rendered / login wall → include URL with note "verify manually"
- If confirmed live → include normally

### Step 4 — Deduplicate and flag
- Compare each verified URL against the `seen-listings` memory
- URLs NOT in seen-listings → mark as NEW
- URLs already in seen-listings → omit from report

### Step 5 — Update seen-listings
Append all newly found URLs to the table in
[scan-state/seen-listings.md](scan-state/seen-listings.md), and add a row to its Scan Log.

### Step 6 — Output results

**Format:**
```
Job Scan — [date]

NEW
**[Job Title]** — [Company]
Location: [Location] | Comp: [Salary if listed] | Link: [URL]
[One-line description of why it fits your profile]

---
[repeat for each new listing]

[If no new listings:]
Job scan complete — no new listings found this run.
Previously seen listings still active: [count] on file.
```

## Key Findings

Track patterns from your scans here:
- [e.g., "Search engine X doesn't index [JOB BOARD] well — use direct career page checks instead"]
- [e.g., "Most [ROLE TYPE] roles are IC-level below my comp target"]
- [e.g., "High-fit roles previously seen: [LIST]"]

## Scan Frequency

Recommended: Every 4-8 hours for an active search. Adjust based on your search intensity.

If using an automation tool (cron, OpenClaw, etc.), configure the schedule there — this guide defines the procedure, not the scheduling mechanism.

## How to Automate (Optional)

If you want to run scans automatically:
1. **Claude Code + cron:** Set up a cron job that invokes Claude Code with this guide as context
2. **OpenClaw / custom agent:** Configure an agent turn that runs on a schedule
3. **Manual:** Just ask Claude Code to "run a job scan" whenever you want one

The scan procedure above is designed to work the same way whether triggered manually or automatically.
