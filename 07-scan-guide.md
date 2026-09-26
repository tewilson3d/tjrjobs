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

> 🔴🔴 **SEND A BROWSER USER-AGENT ON EVERY ATS PROBE. Learned 2026-09-11 and it is the most
> expensive lesson in this file.**
> **Ashby's API silently returns 403 when no `User-Agent` header is present.** No error text,
> no redirect, just a refusal that looks exactly like a dead board. It cost a full scan pass
> and made **38 live boards read as dead.** A "dead token" list built without a UA header is
> worthless.
> ```
> curl -s -A "Mozilla/5.0 (Windows NT 10.0; Win64; x64)" <endpoint>
> ```
> The same applies to `gamesjobsdirect.com` (403 to WebFetch, 200 to a direct request with a
> UA) and to `careers.blizzard.com`. **Before recording any token as dead, re-probe it with a
> UA.**

- `https://boards-api.greenhouse.io/v1/boards/<token>/jobs` — bypasses the 403/JS walls
- `https://api.ashbyhq.com/posting-api/job-board/<token>` — add `?includeCompensation=true`
  to get published bands in the payload; **requires a User-Agent header, see the warning above**
- Workday CXS: `https://<tenant>.wd1.myworkdayjobs.com/wday/cxs/<tenant>/<site>/job/<path>`
- `https://jobs.ea.com/en_US/careers/SearchJobs/<query>` — EA's own board, fetchable, **20 TA
  reqs at last sweep**, publishes US state pay bands
- ⚠️ Verified-dead Greenhouse tokens: `insomniacgames`, `playstation`, `sonyinteractive`,
  `possibilityspace`, `studiowildcard`. Working: `insomniac`

**⭐ Token map, built 2026-09-11 from 1,452 probes across Greenhouse, Ashby and both Lever
hosts.** 61 boards resolved live. Guessing a studio's token from its name fails more often
than it works, and a 404 has repeatedly been misread as "no openings" — it usually means
**the token is wrong**, not that the board is empty.

**Tokens that were wrong in earlier scans, with the real one:**

| Guessed | Actually live |
|---|---|
| `behaviour`, `behaviourinteractive` | **`bhvr`** — Lever |
| `larianstudios` | **`larian`** — Lever |
| `netease` | **`neteasegames`** — Greenhouse |
| `wizardsofthecoast` | **`hasbro`** — Greenhouse (the WotC and Archetype reqs live here) |
| `take2` (Ashby: corporate only) | **`2k`** — Greenhouse, where every TA req actually is |
| `tripledot` | **`tripledotstudios`** — ⚠️ on the **EU** host, `job-boards.eu.greenhouse.io` |
| `arenanet`, `ncsoft` (Greenhouse: 404) | **`arenanet`** — **Ashby** |
| `riot` (404) | **`riotgames`** — Greenhouse, **154 jobs** (found 2026-09-18) |

⚠️ **Two hosts, not one.** `frontier` and `tripledotstudios` answer only on the EU hosts
(`jobs.eu.lever.co`, `job-boards.eu.greenhouse.io`). Try both before calling a token dead.

**Confirmed-working tokens — use this as the standing sweep list:** `2k`, `bhvr`, `hasbro`,
`neteasegames`, `tripledotstudios`, `larian`, `rockstargames`, `roblox`, `krafton`,
`naughtydog`, `nintendo`, `supercell`, `worldlabs`, `bethesda`, `tangogameworks`, `arkane`,
`paradox`, `frontier` (Lever EU), `jamcity`, `blackbirdinteractive`, `kabam`,
`avalanchestudios`, `skydance`, `voodoo`, `moonactive`, `thatgamecompany`, `bulletfarm`,
`secondDinner`, `gardens`, `bungie`, `firaxis`, `firesprite`, `housemarque`, `haven`,
`laika`, `digitalextremes`, `remedy`, `gearbox`, `unknownworlds`, `discord`, `bandainamco`,
`gravity`, `raven`, `undeadlabsllc`, `arenanet` (Ashby), `insomniac`, `teamlfg`,
`epicgames`, `scopely`, `figure`, `stabilityai`, `hedra`, `pika`, `runway`, `synthesia`,
`physicalintelligence`, `icon`, `midjourney`, `lightspeed`, plus the PlayStation family
`sonyinteractiveentertainmentglobal`, `siei`, `pdi`, `havenenglish`, and (added 2026-09-18)
**`riotgames`** (Greenhouse, 154 jobs) and **`paralleldomain`** (Lever).

✅ **Re-confirmed 2026-09-18: 62 of these boards answered live, returning 2,080 jobs.** Probing
every token against all five endpoints (Greenhouse US + EU, Ashby, Lever US + EU) and keeping
whatever answers is cheaper than remembering which ATS each studio uses, and it catches
migrations for free. ⚠️ Two tokens answer on **more than one** system (`gravity` on both
Greenhouse and Ashby), so key results by `(ats, token)`, not by token alone.

**404 on all three ATS as of 2026-09-11 — do not retry without a new lead:**
`embark-studios`, `sharkmob`, `frost-giant`, `dreamhaven`, `probablymonsters`,
`singularity6`, `striking-distance`, `cloudimperiumgames`, `funcom`, `rare`, `splashdamage`,
`rocksteady`, `supermassive`, `jagex`, `respawn`, `ea`, `electronicarts`, `activision`,
`blizzard`, `zenimax`, `ubisoft`, `cdprojektred`, `sega`, `capcom`, `squareenix`,
`obsidian`, `inxile`, `nexon`, `pearlabyss`, `phoenixlabs`, `proletariat`, `mediamolecule`,
`firewalkstudios`, `wildlight`, `creativeassembly`, `sumodigital`, `thqnordic`,
`starbreeze`, `saberinteractive`, `keywordsstudios`, `weta`, `dneg`, `framestore`,
`digitaldomain`, `pixar`, `dreamworksanimation`, `ilm`, `unity`, `niantic`, `amazongames`,
`netflix`, `inworld`, `scenario`, `leonardoai`, `lumalabs`, `deepmotion`, `wonderdynamics`,
`moveai`, `ziva`.

*Several of those have real boards on other systems — EA on `jobs.ea.com`, Unity and Sony on
Workday, Netflix on Eightfold, Riot on their own site. **A 404 here means "not on this ATS,"
never "not hiring."***

**LinkedIn** (added as an explicit source 2026-08-22 — it had only ever appeared in Key
Findings, so scans never searched it proactively):

- https://www.linkedin.com/jobs/ — **job pages DO fetch** for verification. Highest-yield
  channel so far has been Te supplying URLs directly, which means the scan was leaving the
  search half unused
- ⛔ **Discovery surface only, never an application surface** — never drive Easy Apply
  ([CLAUDE.md](CLAUDE.md) § Hard Rules)
- ⚠️ Logged-out view is a **weak liveness signal**; confirm on the company board before
  building a packet

**Games-industry job boards.** ⚠️ **Re-audited 2026-09-11 and most of this list does not
work.** Ranked by what actually returned live reqs:

| Source | Status 2026-09-11 | How to use it |
|---|---|---|
| ⭐ **https://remotegamejobs.com/** | ✅ **Best board source.** Index renders; detail pages state live vs expired explicitly | Use its **own index and category pages only.** 🔴 Its *search-engine-indexed* URLs are badly stale: a PlayStation Studios Lead TA that looked ideal was **~5 years expired**, and VOID Interactive and CI Games Lead TA reqs were dead too |
| **https://www.gamesjobsdirect.com/** | ✅ Works, **but only with a browser User-Agent via direct HTTP** — WebFetch gets 403 on every path | No working search endpoint; category pages cap around 10 jobs each |
| **https://remoteok.com/** | ⚠️ Works **via `/api` only** (HTML 403s). General remote board, not a games one | Low value here: 100 most recent jobs held **zero** technical-art or games-art roles |
| **https://tech-artists.org/** | ⚠️ Partial, low volume. 🔴 **The Discourse JSON API returns 0 topics** — `/c/jobs/9.json` and `/latest.json?category=9` do not work | Read the category page in a browser. Threads auto-close after ~90 days, so "closed" is a forum setting, **not** a dead req |
| 🔴 **https://www.workwithindies.com/** | 🔴 **Effectively unusable, and worse than the 2026-08-25 record.** **11 of 11** detail pages opened read *"This position has been closed."* `/careers` is JS-only, and the sitemap is an archive of dead listings with unreliable `lastmod` ordering | **Live discovery here is unavailable.** Do not spend scan time on it |
| 🔴 **https://hitmarker.net/jobs** | 🔴 **Lies, confirmed twice.** `?search=` is silently ignored; every query returns the same ~6 featured jobs | **Recommend dropping it from the scan entirely** |
| 🔴 **https://gracklehq.com/** | 🔴 **Lies — new finding 2026-09-11.** `?q=` ignored; returns an identical generic 30-job feed for "technical artist" and "rigging" alike, containing no TA roles. Then 503s | Drop it, alongside hitmarker |
| **https://www.artstation.com/jobs** | 🔴 **Blocked.** 403 to WebFetch and direct; `api/v2/jobs/search.json` returns 500 | Needs a browser session from Te |
| **https://weworkremotely.com/** | 🔴 **Blocked.** 403 on every path, both methods | Needs a browser |
| **Amir Satvat's resources** | 🔴 **Not reachable** — gated behind LinkedIn posts and Sheets/Notion links | Needs Te to open manually |

🔴 **The pattern is now unambiguous: aggregator search boxes lie, and aggregator indexes go
stale.** Three of the nine silently ignore their own search parameters. **Company boards and
ATS APIs remain the only sources that have never produced a phantom.**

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

**Filter rules** (remote requirement updated 2026-09-26; criteria SSOT: `03-jobs-guide.md`):
- **Fully remote required, including Thailand-local searches.** Do not recommend or build
  new packets for roles requiring regular office/hybrid attendance, unless Te explicitly
  requests a specific exception. Record a location hold in the tracker/seen log instead.
  **Approved exception: Amazon FAR 10450289** (Te, 2026-09-26); on-site accepted for this requisition. Keep eligible to pursue. Other Amazon roles still follow the remote requirement.
  **Additional approved exception: Virtuos Lead Technical Artist 1955 / LinkedIn 4401924388**, Ho Chi Minh City (Te, 2026-09-26). Employer-confirmed on-site; keep eligible to pursue. Other Virtuos roles still follow the remote requirement.
- If remote status is unstated, label **remote unconfirmed** and hold for employer
  clarification before packet generation. Do not infer remote from missing office language.
- Verify each remote role's allowed countries/states, residence and work-authorization
  requirements, time-zone overlap and mandatory attendance. Remote is not automatically
  work-from-anywhere. Earlier relocation willingness does not waive the remote requirement.
- Below a stated $150k base → report but flag as below-floor (US track); **Thailand
  local track runs on separate market terms** and ignores the floor
- Flag AI/generative pipeline mentions as **high priority** — the differentiator match
- Under **apply-to-everything**, findings above the hard constraints get packets, not
  fit-gating

### Step 3 — Verify every listing

**Work-arrangement extraction:** inspect employer custom fields as well as description text. Ubisoft SmartRecruiters stores `Work flexibility: Office-based` in `customField`, outside `jobAd.sections`; omitting it caused eight office-based roles to be mislabeled remote-unconfirmed on September 26. Save and check this field before remote classification or packet generation.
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

- **2026-09-26: SmartRecruiters detail API 200 does not prove an active opening.** CD PROJEKT RED REF1484E and Endava REF1437H still return full API descriptions, while their public application pages explicitly say expired. Cross-check the current employer postings list and public page. Ubisoft's board (`https://api.smartrecruiters.com/v1/companies/Ubisoft2/postings?q=technical&limit=100`) yielded new rigging/pipeline roles. Dedup `refNumber`: Newcastle Senior Rigger / Senior Technical Animator share REF31213U, and Annecy French / English Animation Director share REF31643E. Paginate when `totalFound` exceeds returned records.

Track patterns from your scans here:
- 🔴 **2026-09-18 — write BOTH state files, every scan.** Three finds this run
  (Rockstar Carlsbad, 2K NBA rigger, Seismic Squirrel) resurfaced as "new" because the
  2026-09-11 scan recorded them **only in `03-jobs-guide.md`**, in its *Below floor but
  verified live* paragraph, and never in `scan-state/seen-listings.md`. **Step 5 is not
  optional for below-floor or off-lane finds** — those are exactly the ones a later scan
  will re-surface and re-verify at full cost. The tracker is the narrative; the dedup file
  is the state.
- 🔴 **2026-09-18 — dedup on the requisition ID, never the title or the posted date.**
  Blizzard's *"Technical Artist, Pipeline | StarCraft"*, posted 2026-09-16, is **req
  R027921** — the "Senior TA I, Pipeline, **Unannounced Game**" logged 2026-09-11, whose
  `datePublished` is still 2026-02-10. The game was revealed and the index re-dated the
  posting. That is the **third** identity shift on record: Tencent R105688 under two
  LinkedIn IDs, and the 2K NBA rigger seat under both `7930922003` and `7978391003`.
  - ✅ **Confirmed the same day on the 2K case, and it gives the general rule: on Greenhouse,
    pull `requisition_id` from the API and dedup on that.** The board job ID in the URL is a
    per-posting number, not the requisition. `2k/7978391003` and `visualconcepts/7964938003`
    both return requisition **`R_118611`** with the same 2026-08-26 first-published date, so
    they are **one seat on two boards**, while the older `7930922003` / `7930598003` pair now
    returns nothing at all. 🔴 **The public job page never prints `requisition_id`** — only
    `boards-api.greenhouse.io/v1/boards/<token>/jobs/<id>` does, so a scan that reads only
    rendered pages cannot catch this class of duplicate. Where a company runs both a
    parent-label board and a studio board (2K/Visual Concepts, and check others), expect
    double-posting by default and **apply once.**
- 🔴 **2026-09-18 — EA's search results do not carry location; only the req body does.**
  Four fresh req IDs (`216152` Sr Technical Artist, `216149`/`216148` Tools Engineer,
  `216153` Pipeline Engineer) read as a US tech-art cluster and are **every one of them EA
  SPORTS FC Mobile Shanghai.** Fetch the body before reporting any EA title. Note also that
  `jobs.ea.com/en_US/careers/JobDetail/<id>` needs the **full slug**
  (`/216152-Sr-Technical-Artist/216152`); the bare-ID form returns a shell.
- ✅ **2026-09-18 — Rockstar IS readable, and the "needs a browser" note is retired for it.**
  The careers site is still a SystemJS micro-frontend with no JSON endpoint, but the
  Greenhouse board at token **`rockstargames`** serves full JDs **and published bands**.
  ⚠️ **Microsoft / Xbox first-party remains genuinely unreadable** (TLS cert mismatch).
- 🔴 **2026-09-18 — Greenhouse returns `content` HTML-ESCAPED.** If a JD-capture script
  strips tags *before* unescaping, the strip matches nothing and the final `unescape`
  **resurrects raw HTML into the saved file**. **Unescape first, then convert.** The same
  escaping hides published bands from a naive regex: Rockstar's `$105,000 — $140,000` lives
  in separate `<span>`s inside a `div.pay-range`, split by an `&mdash;`, so a
  `\$[\d,]+\s*-\s*\$[\d,]+` pattern finds **nothing on a req that does publish a band.**
  Search the `pay-range` block, not the prose.
- **2026-09-18 — remotegamejobs' working shape is `/jobs/<slug>-remote-job`**, discovered
  from its **category** pages (`/remote-game-art-and-animation-jobs`,
  `/remote-game-it-jobs`, `/remote-game-jobs/<tag>`). The index links are the reliable half,
  as recorded 2026-09-11. Detail pages state live status and usually carry comp. It produced
  3 of that scan's rows, the best board yield again.
- 🔴 **2026-09-18 — gamesjobsdirect degraded further:** category paths now **404 even with a
  browser User-Agent**, where 2026-09-11 recorded 403-to-WebFetch but 200-to-direct.
- 🔴 **2026-09-18 — jobthai and jobtopgun silently ignore their search keyword.** **jobthai**
  returned 20 listings for "technical artist", every one unrelated (Sales Engineer, IT
  Operations, CNC Engineer): **zero real matches.** **jobtopgun** claimed **1,202 results** and
  showed BIM, automotive training and promotional design: **zero real matches.** That is now
  **five** confirmed keyword-ignoring sources — hitmarker, gracklehq, workwithindies, jobthai,
  jobtopgun. **Assume a Thai job board ignores its search box until proven otherwise; verify by
  checking whether the returned titles contain the query at all.**
- 🔴 **2026-09-18 — a phantom killed in one scan is resurrected by the next web search.** The
  10 rotating queries returned only aggregators (Indeed, ZipRecruiter, Glassdoor, BuiltIn,
  startup.jobs, ingamejob) and **re-surfaced the Netflix "Senior TA, Character and Animation
  Pipeline" that the 2026-09-11 scan already proved absent from Netflix's board.** Search's one
  real contribution was as a **company pointer** (it named Parallel Domain, which converted into
  a verified req, and PeopleFun, which resolved to no findable ATS token). **Treat every search
  result as a company name to look up, never as a req.**
- ✅ **2026-09-18 — `riotgames` is the Riot Greenhouse token** (`riot` 404s), 154 jobs. Earlier
  sweeps read Riot only through its rendered careers page, whose `/job/<id>` links do not appear
  in the HTML. **Riot has now shown zero US technical-art reqs in two consecutive scans.**
- 🔴 **2026-09-18 — tech-artists.org and remoteok have produced nothing in two consecutive
  scans.** tech-artists.org's Discourse API returns **0 topics on all four path forms**, and
  remoteok's `/api` carries **zero** technical-art, games, 3D or pipeline roles in its full feed.
  **Both are candidates for dropping from the scan.**
- 🔴 **2026-09-18 — Netflix has zero US technical-art reqs.** All four Technical Directors
  (Core Assets, PaFX Houdini, Lighting, Pre-Production) are **Vancouver**; supervisors are
  **Sydney**. 37 hits for "technical artist", 74 for "pipeline", 22 for "rigging", none
  usable. The US-located reqs are Visual Development, Story, and CG Experimental Artist.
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
  ✅ **Fix found 2026-09-11 — the empty description has a per-job endpoint:**
  `https://explore.jobs.netflix.net/api/apply/v2/jobs/<id>?domain=netflix.com` returns the
  **full JD** even when the list payload's `job_description` is `""`.
  🔴 **`num=50` is ignored — the list returns 10 per page.** Page with `start=` or you will
  read the first 10 as the whole result set.
  ⚠️ **No comp field exists in either payload.** Verified 2026-09-11 on JR40381: neither the
  API nor the rendered careers page publishes a band. **If a scan reports a Netflix salary
  range, it is unverified** — one did on 2026-09-11 and the number was not on the page.
- ~~**Blizzard is not verifiable yet**~~ → ✅ **SOLVED 2026-09-11. Blizzard is verifiable.**
  The old failure stands as a warning: careers.blizzard.com returns an **un-rendered JS
  template** with literal `${pageStateData.searchKeyword}` to a plain GET, which is a shell,
  not an empty result set. **Three working routes now:**
  - `POST https://careers.blizzard.com/widgets` (Phenom People) returns full job JSON with a
    `totalHits` count
  - Job pages at `careers.blizzard.com/global/en/job/<reqId>/<slug>` render a real JD **and a
    pay band**
  - The real ATS is **Workday tenant `xboxgaming`**, sites `Blizzard_External_Careers`,
    `External` (= Activision), `King_External_Careers`. ⚠️ `ZeniMax_*` and `Xbox*` 404
  ⚠️ **Known index discrepancy:** req R027921 serves a full JD and band on careers.blizzard.com
  but returns 0 from the `xboxgaming` Workday search index and is absent from all 38 Blizzard
  postings CXS returns. **Trust the req page over the index**, and browser-confirm before a packet.

- ⭐ **PlayStation's real Greenhouse tokens, found 2026-09-11** (this supersedes the
  "verified-dead `playstation` / `sonyinteractive`" note above — those tokens are dead, but
  **the boards were never missing, only misnamed**):
  **`sonyinteractiveentertainmentglobal`** (181 jobs) and **`siei`** (62), plus the studio
  boards `naughtydog`, `pdi`, `firesprite`, `haven`, `havenenglish`, `insomniac`, `bungie`.
  Guerrilla, Sucker Punch, Bend and Santa Monica have **no standalone boards** — their reqs
  route through the two global tokens. *Discovered by grepping `careers.playstation.com` for
  `greenhouse.io/<token>` — **the trick generalizes: grep a careers page for its own ATS token
  instead of guessing it.***

- **Ubisoft is Algolia, not SmartRecruiters** (2026-09-11). Every SmartRecruiters company-id
  guess returns `totalFound: 0`. App `AVCVYSEJS1`, search key
  `d2ec5782c4eb549092cfa4ed5062599a`, index **`jobs_en-us_default`** — 155 postings.

- 🔴 **EA's board silently truncates at 20 results per query, with no pagination in the HTML**
  (2026-09-11). One query returned 20 reqs; six rotated queries returned **79 unique**.
  **Always rotate queries against jobs.ea.com** or you will read a truncation as a complete
  result set.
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
