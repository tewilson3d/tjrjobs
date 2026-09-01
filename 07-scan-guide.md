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

Check company career pages and ATS boards directly every scan. Build the target list from
[04-companies-guide.md](04-companies-guide.md) tiers and from companies already in
[scan-state/seen-listings.md](scan-state/seen-listings.md).

**⭐ Company boards + ATS APIs first** (added 2026-08-22, after the EA sweep). The
2026-08-22 scan found **four live reqs including two US roles above the floor** by sweeping
one company board directly, while both web searches returned only stale aggregator hits and
**two outright phantoms** (a Netflix "Sr TA, Character & Animation Pipeline" that does not
exist on Netflix's board, and an Insomniac "TA Pipeline/Animation" whose Greenhouse board has
3 openings and no TA). **Search engines produce leads; boards and APIs produce truth.**

- `https://boards-api.greenhouse.io/v1/boards/<token>/jobs` — bypasses the 403/JS walls
- `https://api.ashbyhq.com/posting-api/job-board/<token>`
- Workday CXS: `https://<tenant>.wd1.myworkdayjobs.com/wday/cxs/<tenant>/<site>/job/<path>`
- `https://jobs.ea.com/en_US/careers/SearchJobs/<query>` — EA's own board, fetchable, **20 TA
  reqs at last sweep**, publishes US state pay bands
- ⚠️ Verified-dead Greenhouse tokens: `insomniacgames`, `playstation`, `sonyinteractive`,
  `possibilityspace`, `studiowildcard`. Working: `insomniac`

**LinkedIn** (added as an explicit source 2026-08-22 — it had only ever appeared in Key
Findings, so scans never searched it proactively):

- https://www.linkedin.com/jobs/ — **job pages DO fetch** for verification. Highest-yield
  channel so far has been Te supplying URLs directly, which means the scan was leaving the
  search half unused
- ⛔ **Discovery surface only, never an application surface** — never drive Easy Apply
  ([CLAUDE.md](CLAUDE.md) § Hard Rules)
- ⚠️ Logged-out view is a **weak liveness signal**; confirm on the company board before
  building a packet

**Games-industry job boards** (higher yield than general search for this discipline):

- https://hitmarker.net/jobs — search "technical artist", filter Remote
- https://www.workwithindies.com/ — strong remote filter
- https://tech-artists.org/ — the discipline's own community board
- https://www.artstation.com/jobs — filter Technical Art
- https://remoteok.com/ and https://weworkremotely.com/ — remote-native
- Amir Satvat's games job resources — community-maintained, widely used post-layoffs
- https://www.gamesjobsdirect.com/ — global game-development positions
- https://gracklehq.com/ — game-industry job discovery
- https://remotegamejobs.com/ — remote game-industry openings

**Thailand-track sources** (added 2026-08-10 from the Hermes vault research; the Thailand
track runs on separate market terms — see [03-jobs-guide.md](03-jobs-guide.md)):

- https://th.jobsdb.com/ — **the highest-yield Thai source so far.** Fetchable; see the
  technique note in Key Findings
- https://www.workventure.com/en — Thailand job search + company reviews (IT, engineering,
  design, advertising, media)
- https://www.getlinks.com/jobs — Asian tech roles; the stronger specialist option, covers
  Unity and technical work
- https://www.jobthai.com/en — broad Thai-local, Bangkok filtering
- https://www.jobtopgun.com/en — Thailand IT, design, advertising, media
- https://www.tga.in.th/ — Thai Game Software Industry Association **member directory** —
  use it to find studios that aren't advertising
- https://tacga.or.th/ — Thai Animation and Computer Graphics Association (⚠️ had a
  certificate issue when checked 2026-08-02 — verify links carefully)
- https://bangkok.siggraph.org/ — Bangkok ACM SIGGRAPH chapter; CG/animation/VFX network
- https://www.cea.or.th/en and https://www.depa.or.th/ — Thai creative-content and digital
  economy agencies; programs, showcases, ecosystem announcements
- https://www.truedigitalpark.com/en/activity/event-hilight and
  https://www.facebook.com/BIDCThailand/ — Bangkok tech and digital-content events

*Association member and event-exhibitor directories are the point of that second half:
they surface companies that never post to a board.*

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

**Filter rules** (aligned with standing decisions, 2026-08-03):
- **Remote strongly preferred**; hybrid/on-site with relocation support is reportable,
  not auto-discarded (relocation softened 2026-07-30)
- Below a stated $150k base → report but flag as below-floor (US track); **Thailand
  local track runs on separate market terms** and ignores the floor
- Flag AI/generative pipeline mentions as **high priority** — the differentiator match
- Under **apply-to-everything**, findings above the hard constraints get packets, not
  fit-gating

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

> 🔴 **NEVER truncate this file to edit it (learned the hard way 2026-08-31).**
> A script opened `scan-state/seen-listings.md` with mode `'w'`, which truncates on open,
> then hit a Unicode encode error before writing. The file went to **0 bytes** and git held
> only the empty template, so most of a month's dedup state was unrecoverable.
>
> **The safe pattern for any state file:**
> 1. Read the whole file into memory first
> 2. Transform in memory; assert your anchor was found *before* touching disk
> 3. Write to a **temp path**, encoding with `errors='replace'` so a stray surrogate
>    cannot abort the write
> 4. Verify the temp file is non-empty and **not smaller than the original**
> 5. Only then replace the original
>
> Appending (`'a'`) is safe and is usually all Step 5 needs. Truncating is never necessary
> for an append-only log.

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
- **2026-08-03:** Search-engine-indexed postings for this discipline are uniformly stale
  — every "live" result found via search was 2–6 months old and already closed. Search
  engines locate *companies that hire TAs*, not *open reqs*.
- **Fetch-blocked sources** (403/JS — need manual browser checks or a scraping tool):
  epicgames.com careers, jobs.ashbyhq.com (Genies, Second Dinner), gamejobs.co,
  probablymonsters.com root. **LinkedIn job pages DO fetch** (Netflix verified that way).
- **2026-08-10 — the JS-only wall is mostly not a wall. Four ATS backends now verified,
  and every one of them returns the full JD plus a liveness flag:**

  | ATS | Endpoint pattern | Gives you |
  |---|---|---|
  | **Greenhouse** | `boards-api.greenhouse.io/v1/boards/<org>/jobs` | full JD, live/dead |
  | **Ashby** | `api.ashbyhq.com/posting-api/job-board/<org>` | full JD, live/dead |
  | **Workday** | `<tenant>.wd1.myworkdayjobs.com/wday/cxs/<tenant>/<site>/job/<path>` | full JD, `postedOn`, req ID, all locations |
  | **Lever (EU)** | `api.eu.lever.co/v0/postings/<org>/<id>` — **note `api.eu`**, the `api.lever.co` form 404s for EU tenants | full JD, comp band, `workplaceType` |
  | **JobsDB / SEEK** | the plain `th.jobsdb.com/job/<id>` HTML **already contains the whole job payload** in an embedded `"content2"` field, alongside `isExpired`, `listedAt`, `expiresAt`, salary, and advertiser. A `POST` to `th.jobsdb.com/graphql` with a `jobDetails` query works too. | full JD + **an authoritative expiry flag** |

  Take the Workday path from the human URL verbatim. **Do not conclude a page is
  unverifiable until the ATS behind it has been tried.**
- **Liveness decays fast on Thai listings.** JobsDB postings carry a hard 30-day
  `expiresAt`. Of 14 leads Hermes marked "Active" on 2026-08-02, **three had expired by
  2026-08-10.** Re-verify any Thai lead older than about a week before building a packet,
  and record the expiry date in the packet notes.
- **2026-08-25 — three "sources" were lying, and one field is meaningless.** Found while
  sweeping six source families in parallel. Each of these silently corrupted earlier scans:

  | Source | The lie | What to do instead |
  |---|---|---|
  | **hitmarker.net** | **Search params are silently ignored.** Every query returns the same ~6 featured jobs. Scans that "searched Hitmarker" were reading a static list. | Browser-check it manually, or drop it |
  | **workwithindies.com** | The **homepage listed 6 tech-art/rigging/tools roles and all 6 were closed.** Only `/careers/<slug>` detail pages tell the truth | Never trust its index; open every detail page |
  | **tech-artists.org** | Threads **auto-close after ~90 days**, so "topic closed" is a forum setting, not a dead req | Read the req, ignore the thread state |
  | **LinkedIn** | The `f_WT=2` remote filter is **currently unreliable** (LinkedIn is displaying "we're working to bring back all filters"), and one logged-out job ID **resolved to a completely unrelated posting** (a Swiss care-assistant job under a games req ID) | Treat every LinkedIn hit as a lead; confirm the title on the company board |
  | **explore.jobs.netflix.net** | `work_location_option` reads **`onsite` on every single position**, including ones located `USA - Remote`. The field carries no information | Read the **`location`** field only |

- **Netflix's Eightfold API is open and is the right endpoint** (verified 2026-08-25):
  `https://explore.jobs.netflix.net/api/apply/v2/jobs?domain=netflix.com&query=<q>&start=0&num=50`
  returns a `positions[]` array with `id`, `name`, `location`, and a `count` of total matches.
  ⚠️ Some reqs return an **empty `job_description`** — that is not a dead posting; the req's
  presence in `positions[]` is the liveness signal.
- **Blizzard is not verifiable yet, and "no results" there is a false read.**
  careers.blizzard.com returns an **un-rendered JS template** with literal
  `${pageStateData.searchKeyword}` in the body — a shell, not an empty result set. Their
  Eightfold API answers `"Tenant not identified"` and Workday `activision` returns 422. Per
  the Zeromatter rule, **do not call a Blizzard req dead from these responses.**
- **Highest-yield verified channels so far:** LinkedIn job URLs supplied directly (Te or
  Hermes), studio career pages on plain HTML (Monk, Wargaming, workwithindies), and
  Hermes's JobsDB sweeps for the Thailand track.
- Canada-resident-only contracts (Blackbird et al.) recur — filter early.
- Remote US TA comp seen this scan: hourly $41–58 (Visual Concepts) and CAD $85–115k
  (Jobgether) — the sub-floor tier is where most listings sit; the $150k+ tier moves
  through referrals and direct studio boards, not aggregators.

## Scan Frequency

Recommended: Every 4-8 hours for an active search. Adjust based on your search intensity.

If using an automation tool (cron, OpenClaw, etc.), configure the schedule there — this guide defines the procedure, not the scheduling mechanism.

## How to Automate (Optional)

If you want to run scans automatically:
1. **Claude Code + cron:** Set up a cron job that invokes Claude Code with this guide as context
2. **OpenClaw / custom agent:** Configure an agent turn that runs on a schedule
3. **Manual:** Just ask Claude Code to "run a job scan" whenever you want one

The scan procedure above is designed to work the same way whether triggered manually or automatically.
