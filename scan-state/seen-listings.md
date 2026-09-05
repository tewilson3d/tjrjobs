# Seen Listings — Scan Deduplication State

Machine-maintained state file for the scan procedure in [07-scan-guide.md](../07-scan-guide.md).
The scan guide's Step 1 and Step 5 read and write this file.

**Do not edit by hand** except to remove a stale entry you want re-surfaced.

> # 🔴 THIS FILE WAS DESTROYED AND PARTIALLY REBUILT — 2026-08-31
>
> **What happened:** during the 2026-08-31 scan, a Python edit script opened this file with
> mode `'w'` (which truncates immediately) and then failed on a Unicode encode error before
> writing anything back. The file went to **0 bytes**. Git held only the original empty
> template (1,346 bytes, never committed with data), and `git fsck` found no dangling blob
> carrying the real content. **The working-tree version was unrecoverable.**
>
> **What is below** is reconstructed from fragments captured in that session's own tool output
> (greps run minutes earlier), plus the 2026-08-31 scan results. It is **incomplete**:
> roughly a dozen rows survived out of an estimated 150+ lines.
>
> ## ⚠️ TREAT DEDUP AS UNRELIABLE UNTIL RE-BUILT
> A listing absent from this file is **no longer evidence it is new.** Expect re-surfacing of
> already-seen jobs on the next few scans, and cross-check against
> [03-jobs-guide.md](../03-jobs-guide.md) — **the tracker is intact and is now the better
> dedup source** (it carries every packeted role with URLs).
>
> ## What was lost
> - Most `Seen` rows from the 2026-08-01 → 2026-08-25 scans, including **~45 live listings
>   found in the 2026-08-25 six-arm sweep**
> - Most of the `Confirmed Dead` list — so dead listings will be re-checked and re-verified
> - Parts of the scan log, though the four most substantial entries survived below
>
> ## Prevention (applied same day)
> **Never edit a state file by truncating it.** Read fully, transform in memory, write to a
> temp path, verify non-empty and larger than a floor, then replace. Encode with
> `errors='replace'` so a stray surrogate can never abort a write mid-flight.

## How it's used

- **Step 1 (Load):** Read every URL in the table below. Any URL here is NOT new.
- **Step 5 (Update):** Append every newly-verified URL found this run.

Dedupe on the **canonical URL** — strip query params like `?gh_src=`, `?utm_source=`,
`&ref=` before comparing. The same job posted to two boards is still one job; when you
spot a duplicate, keep the company's own career page URL as canonical.

## Seen

| First Seen | Company | Role | URL | Last Verified | Status |
|---|---|---|---|---|---|
| 2026-09-01 | Keywords Studios (Keywords Studios Singapore) | ⭐ **Technical Artist - Animation — Malaysia or Indonesia, remote, permanent** — packeted 2026-09-01 (Te-supplied). 🔴 work-rights gate corrected 2026-09-02: no Malaysian work rights held; applying anyway per Te, documents silent on eligibility | https://www.keywordsstudios.com/en/careers/browse-careers/AQT-technical-artist-animation/ | 2026-09-01 | `live` — verified on Keywords' own careers site and their Workable board, not on LinkedIn alone. ⚠️ **Two LinkedIn IDs are ONE req**: `4461718404` (Indonesia-first) and `4461723314` (Malaysia-first). Dedup on the requisition, never the URL |
| 2026-08-31 | BulletFarm (indep. AAA, GreaterThan Group) | Expert Technical Artist, US Remote, $152-175K — ⛔ **DROPPED 2026-08-31, Te's call: "not a real fit."** Packet archived, never sent | https://jobs.ashbyhq.com/bulletfarm/471a8f4c-66f8-4b6f-899b-5d6238ac1d68 | 2026-08-31 | `live` but **not pursuing**. VFX/Niagara + lighting are 2 of the 3 stated disciplines and neither is held |
| 2026-08-31 | BulletFarm | ⭐ **Senior AI Tools Engineer, US Remote, $150-180K** — Track D, higher band than their TA seat. **[NEED, Te]: packet?** | https://jobs.ashbyhq.com/bulletfarm | 2026-08-31 | `live` (Ashby API) |
| 2026-08-31 | BulletFarm | Senior Lighting Artist $130-150K; Lead Gameplay Designer $145-165K | https://jobs.ashbyhq.com/bulletfarm | 2026-08-31 | `live`, not his lane. 📌 **The separate Lighting req is leverage** — it suggests the TA seat's lighting line is support, not authoring |
| 2026-08-31 | Epic Games | Senior Technical Artist, **Cary NC on-site** (6139762004) | https://epicgames.com/careers/jobs/6139762004 | 2026-08-31 | `live` (GH API). 🔴 Not remote, no band, centred on Substance Designer + world environmental lighting — both gap areas. Low priority |
| 2026-08-31 | Epic Games | Sr TA + Sr TA World & Content Creation — Montreal 🇨🇦 / Vancouver 🇨🇦 / Porto Alegre 🇧🇷 (6099870004, 6144551004, 6144329004, 6099879004) | https://epicgames.com/careers/jobs/6144551004 | 2026-08-31 | `live` (GH API) but 🔴 no work rights (Canada confirmed no) or wrong market |
| 2026-08-31 | Epic Games | Sr TA World & Content Creation — Cary NC (6144078004) | https://epicgames.com/careers/jobs/6144078004 | 2026-08-31 | `live` (GH API), on-site NC |
| 2026-08-31 | Riot Games | Rendering TA II (Singapore, contract); Sr TA Animation (Shanghai); TA Manager (Sydney) | https://www.riotgames.com/en/work-with-us | 2026-08-31 | `live` (GH API), all 🔴 non-US, work-rights gated |
| 2026-08-31 | Avalanche Studios | Senior Technical Artist — Stockholm 🇸🇪 | https://jobs.lever.co/avalanchestudios/1bcb2598-8253-404a-b897-91b72ad6085c | 2026-08-31 | `live` (Lever API), 🔴 non-US |
| 2026-08-25 | Hyperverse Studios (Chennai, IN — founded 2025, 2–10 people) | **3D Character & Rigging Artist — contract, remote** — ⭐ packeted 2026-08-25 (vault inbox / Hermes drop) | https://tally.so/r/BzJXQ7 | 2026-08-25 | `live` (Tally form HTTP 200, accepting) — posted ~2026-08-19. 🔴 comp asked in INR/month, far below US floor; 🔴 ZBrush + Advanced Skeleton gaps; ⚠️ studio site `hyper-verse.in` does not resolve |
| 2026-08-10 | Unity Technologies | Senior Tech Artist — Technical Content Marketing (JOBREQ-2616167) | https://unitytech.wd1.myworkdayjobs.com/Unity/job/Montreal-Canada/Senior-Tech-Artist_JOBREQ-2616167 | 2026-08-12 | `live` (via Workday CXS API; `canApply: true`) |
| 2026-08-03 | Epic Games | Senior Technical Artist (Materials, Fortnite) — Cary/Montreal/Porto Alegre | https://epicgames.com/careers/jobs/6098902004 | 2026-08-13 | `live` (Greenhouse API; updated 2026-08-13) |
| 2026-08-03 | Second Dinner | Senior Animator, Unannounced Game (Contract) — US Remote | https://jobs.ashbyhq.com/SecondDinner/a359dce9-0728-41d8-a1fe-4fa83c3ed728 | 2026-08-13 | `live` (Ashby API, isListed true; **comp published: $60–70/hr**) |
| 2026-08-02 | Debuz | Technical Artist (closed; applying anyway) | https://www.debuz.com/careers | 2026-08-02 | `live` |
| 2026-08-02 | CORECELL | Open call (invited) | https://www.corecell.co.th/about.html | 2026-08-02 | `live` |
| 2026-08-01 | Unknown Worlds (KRAFTON) | Senior Technical Animator — *Subnautica 2* | https://job-boards.greenhouse.io/unknownworlds/jobs/8621850002 | 2026-08-14 | `live` (Greenhouse API; updated 2026-08-06) — 🔴 **comp published $113–144k CA, below floor** |

*(Rows above 2026-08-25 are the surviving fragments only. See the damage notice.)*

**Status values:** `live` (confirmed open) · `dead` (404 / removed) · `applied` · `unverifiable` (JS-rendered or login wall)

## Confirmed Dead — Do Not Re-Check

⚠️ **Mostly lost in the 2026-08-31 truncation.** Only these survived; expect dead listings to
be re-checked until this rebuilds.

| Company | Role | URL | Died |
|---|---|---|---|
| Epic Games | Director, Technical Art (Remote/Montreal) | showbizjobs.com jid-j68e30 | filled 2026-03-24 (checked 2026-08-03) |
| Netflix | (role per 2026-08-13 sweep) | — | closed 2026-08-13, Te firsthand — **still rendered live to automation** |
| Riot Games | Sydney req | — | closed 2026-08-13, Te firsthand — rendered page ≠ open intake |
| Wargaming | WoT Console TA | — | removed 2026-08-13 (URL → careers index) |
| Zeromatter | both reqs | https://zeromatter.com/job/ | 404 as of 2026-08-13 |

## Scan Log

One line per scan run, so you can see cadence and yield over time.

| Date | Sources Checked | New Found | Notes |
|---|---|---|---|
| 2026-08-31 | **Targeted ATS sweep** — known endpoints + Greenhouse/Lever/Ashby token probe across 19 studio boards, filtered to tech-art titles. Scope: work-rights-eligible first | **1 actionable (BulletFarm) + 3 sibling reqs** | ⭐ **BulletFarm Expert TA is the find: US Remote, $152–175K, posted 08-24, Ashby.** Packeted same day. ⭐ Their board also carries a **Senior AI Tools Engineer at $150–180K** — higher band than the TA seat, squarely Track D; flagged for Te. 🔴 Everything else geo-failed: Epic's 6 new reqs are Cary NC on-site or Canada/Brazil; Riot's 3 are Singapore/Shanghai/Sydney; Avalanche is Stockholm. 📌 **The 594-row source list was NOT swept** — this was the cached-endpoint slice only; the list needs the ATS-resolution pass to unlock. 🔴 **This run destroyed this file** (see damage notice). ⚠️ The 2026-08-25 sweep's three dead arms are still dead. |
| 2026-08-25 | **Six-arm parallel sweep** ⚠️ **2 of 6 arms completed** — games/remote boards · web search + LinkedIn · Thailand (expiry half only). **Died on API session limit: ATS token sweep, major-studio boards, Track D/AI** | **45 new live** | **12 phantoms · 8 Thai expiries** | ⭐ **Best Track D find on record: Magnopus AI Tech Artist** (LA onsite, project term) — node-based generative AI workflows and custom Python nodes, the Series Entertainment work almost verbatim. ⭐ **Highest bands of any scan: Epic Sr TA CA $166,744–277,906** and Sr TA World & Content Creation **CA $166,744–244,558**. ✅ **Netflix JR40381 confirmed genuinely US-Remote** — the "Onsite" work-type is a board-wide default on every Netflix req including remote ones, so `location` is the only truthful field. 🔴 **Three sources were lying:** hitmarker **ignores search params entirely** (same ~6 featured jobs for every query), workwithindies' homepage showed **6 of 6 closed roles**, and a logged-out LinkedIn job ID **resolved to an unrelated Swiss care-assistant posting**. 🔴 **Search 0-for-10 on live reqs; boards/APIs 22-for-22** — search earned its keep once, as a *company* pointer (dead builtin listing → live Magnopus board). 🔴 **Thailand: 8 of 11 expired**, including the 1 OAK/Chakrawiu Rigger **packeted 2026-08-10 and never sent** before its 2026-08-19 window closed. ⚠️ **Blizzard Sr TA I Pipeline is unresolved, not dead** — careers.blizzard.com served an un-rendered JS template; needs a browser check. **Re-run the three dead arms.** |
| 2026-08-13 (2nd pass) | **Full packet-liveness sweep** — every packet with a URL (15 listings), triggered by Te hitting closed walls applying to Netflix + Riot Sydney | 0 new | **5 dead/closed** | 🔴 **Netflix + Riot Sydney closed** (Te firsthand; both still *rendered* live to automation — LinkedIn public-view staleness confirmed as a real failure mode, and a rendered Riot page ≠ open intake). 🔴 **Wargaming WoT Console TA removed.** 🔴 **Both Zeromatter reqs 404.** ✅ Confirmed live: teamLFG (GH API), Epic (GH API), Second Dinner (Ashby — comp now published $60–70/hr), Asobo, Chakrawiu (expires 08-19), Monk, + 4 LinkedIn-weak (Black Shamrock 122 appl., Skydance 153 appl., UserWise, Playdead). **Folder restructure same day:** dead → `applications/archive/`, applied/in-process → `applications/applied/`. **Lesson: verify at send time, not the day before.** |
| 2026-08-03 | Web search ×6, Hitmarker, WorkWithIndies, greenhouse/lever sweep, Epic, T-Minus Zero, ProbablyMonsters, Second Dinner, Wonder Dynamics, Inworld | **0** | 6 | Search-engine-indexed listings were uniformly stale (2–6 months). Big boards (Epic, Ashby) block automated fetch (403/JS). Below-floor/ineligible live: Visual Concepts hourly (then removed), Jobgether $85–115k CAD + Blackbird = Canada-resident-only. **ATS public APIs (boards-api.greenhouse.io, api.ashbyhq.com/posting-api) bypass the 403/JS walls — use them first.** 2 live found via APIs: Epic Sr TA (materials), Second Dinner Sr Animator (contract, remote). Genies board: 1 job, no TA. Thai leads queued via Hermes (vault inbox). |

## Reference URLs noted in prior scans

- https://epicgames.com/careers/jobs/6143677004 — Epic Sr TA, **CA $166,744–277,906**
