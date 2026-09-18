# Notes — NetEase Games, Lead Animation Technical Artist

**Status:** 🟡 **`drafted` 2026-09-18.** Markdown only. ⛔ **Not exported, not sent.** Exporting
and applying are separately-called steps, and a human submits.
**Created:** 2026-09-18, from the 2026-09-18 ATS token sweep (`scan-state/seen-listings.md`).
**Source:** https://job-boards.greenhouse.io/neteasegames/jobs/5238470007
**Greenhouse req:** `neteasegames` / `5238470007`
**Captured:** JD pulled verbatim from the Greenhouse public API `content` field on 2026-09-18,
stored in [job-description.md](job-description.md). Board reports `live`.
**First published:** 2026-09-15 (three days old at capture). **Last updated:** 2026-09-15.
**Location (board field):** **Bothell - Onsite; Irvine - Onsite; Mountain View - Onsite;
Vancouver - Onsite.** ⛔ **Onsite, four sites, no remote option stated.**
**Comp:** ⚠️ **not published.** Nothing on the req, nothing in the board metadata.

## 🔴 This is a SECOND, separate NetEase req

There are two live NetEase **Lead Animation Technical Artist** requisitions:

| Req | Location | Logged | Note |
|---|---|---|---|
| **`5238470007`** ← **this packet** | Bothell · Irvine · Mountain View · Vancouver, **US onsite** | 2026-09-18 | Dual-perspective shooter, runtime animation, matrix management of an animation TA team |
| `5226056007` | **Singapore** | 2026-09-11 | Logged in [03-jobs-guide.md](../../03-jobs-guide.md) and `scan-state/seen-listings.md`; **no packet built** |

Same title, same Greenhouse token, different requisition and different region. **Dedup on the
req id, never the title.** They are not duplicates and this packet does not cover the Singapore
one.

## 🔴 The central gap: this req is a runtime-shooter specialist seat with a leadership half

Read their five responsibilities and the split is clean:

| Their point | Shape | Te |
|---|---|---|
| 1. Technical R&D and quality breakthroughs of the **runtime animation system** for a dual-perspective shooter | runtime specialist | 🔴 |
| 2. Personally design and implement **aiming and weapon handling, procedural animation, animation graphs, state orchestration** | runtime specialist | 🔴 |
| 3. Decision authority on the animation technical approach; **set specifications, review standards, diagnosis methods, acceptance mechanisms** | leadership | ✅ |
| 4. Translate animation technical solutions into development plans with animation, programming, and design; drive **cross-team implementation** | leadership | ✅ |
| 5. Lead and mentor the animation TA team through **matrix management**; technical direction, coaching, capability building | leadership | ✅ |

And their requirement 1 prefers *"runtime animation development for Call of Duty PvP or
equivalent-level shooting projects."* That is a named specialty Te does not hold.

**The packet is built on that split and does not paper over it.** The resume leads the
leadership and animation-pipeline record; the letter states the runtime-shooter boundary in one
plain paragraph. **No bullet was written to answer a runtime line**, per the selection-only rule.

## Fit read

| Their ask | Evidence | Verdict |
|---|---|---|
| **Matrix-style technical leadership**, set animation technical standards, break down R&D tasks, guide TAs' growth | ⭐ Star Atlas: **four external vendor studios across the animation, rigging, and vehicle teams, entire span of control external, no internal reports**, run on standards, review, and tooling. Tencent: studio technical art standards from zero, plus **rigging standardization across Tencent's central game teams with HQ**. Riot LoL: **5 direct reports grown into senior and lead roles**. Microsoft: standards across the first-party portfolio | ✅ **strong** |
| **Review standards and effect acceptance mechanisms** | The **Unreal look-dev review tool** holding a consistent quality bar across four outsourced studios on daily asset approvals. Framing per [experience_02.md](../../source-profile/experience_02.md): standards and consistency, **never a speed or throughput number** | ✅ |
| **Cross-team delivery with animation, programming, and design** | Tencent **pathfinding partnership with engineering to define movement and game feel**; Blizzard daily toolset across tech art, design, animation, and engineering for an 8–12 person team | ✅ |
| **Complete game development pipeline experience** | 20+ years, DCC through engine, nine studios, shipped across LoL, Valorant, Overwatch, Xbox Avatars, six EA titles | ✅ |
| **Not limited to a single engine**; runtime animation architecture of at least one engine; DCC tools, scripting, toolchains | Unreal 4 and 5 plus Unity, plus proprietary engines at EA, Blizzard, and Riot (2005–2017). Python, Qt, Maya API, C++ tooling, custom UE4 plug-in | ✅ |
| **High-quality action game development, international collaboration** | Tencent HQ coordination, four vendor studios, Riot LA. Action-game record is LoL, Valorant, Overwatch | ✅ |
| **AI/Agents for animation data processing, R&D assistance, tool automation, workflow efficiency** (preferred) | ⭐ Series Entertainment: AI production pipelines for four disciplines, Avatar Creator **over a week to roughly 5 minutes**, ComfyUI and Python tooling, LoRA training, Claude Code and Codex in daily use | ✅ **strong, and rare** |
| **Runtime animation for a first-person shooter** | 🟡 The **pre-Control-Rig runtime rig in Unreal 4** driving recoil, lean, and most first-person actions on Valorant. Real, shipped, and the closest credential he has. It is **a runtime rig, not a runtime animation system**, and the packet never widens it | 🟡 **partial, and it is the bridge** |
| **Feel and runtime performance of dual-perspective (FPS/TPS) shooting games** | 🔴 Valorant and Overwatch are both top-tier PvP shooters, but his contribution to each was **rigging, tooling, and pipeline**, not the runtime feel layer. No third-person or dual-perspective animation-systems record exists | 🔴 **the real gap** |
| **Aiming and weapon handling, procedural animation, animation graphs, state orchestration as closed-loop delivery** | 🔴 AnimBP, state machines, blend spaces, and montages are claimable as fluency ([technical_programming.md](../../source-profile/technical_programming.md)), and Motion Matching / Lyra / the Game Animation Sample are recorded as hands-on tracking. **Owning a 3C module as a named job responsibility is named there as the genuine gap** | 🔴 **named in the letter** |
| **"Call of Duty PvP or equivalent-level"** runtime animation (preferred) | 🔴 Not held. Note the adjacency without stretching it: Tencent TiMi is the CoD Mobile studio group, but Te's TiMi Seattle project was **unannounced and cancelled**, and he did not work on Call of Duty | 🔴 **not claimed** |
| **Multi-character, multi-state, high-concurrency multiplayer quality/performance/maintainability** (preferred) | 🟡 Whole-game profiling (RenderDoc, Nsight, Unreal Insights), draw-call, CPU, GPU, memory, per-tick and long-running game-logic work; LoL is a live-service title with hundreds of millions of players. **Replication: he has worked the animation side only** (making sure AnimBP parameters and assets replicate), **never the netcode model** | 🟡 partial, boundary recorded |
| **Many years in game animation and animation TA R&D** | 20+ years, and the first five as an animator at EA. He animates with the rigs he builds | ✅ |

## Gaps

| Gap | Severity | Handling |
|---|---|---|
| **Runtime animation development on a CoD-level PvP shooter** | 🔴 their preferred requirement 1 | One plain paragraph in the letter. **Not claimed anywhere.** No bullet written to cover it |
| **Dual-perspective (FPS + TPS) feel and runtime performance** | 🔴 their requirement 2 | Same paragraph. The Valorant runtime rig is stated as first-person only, which is what the record says |
| **Animation graphs and state orchestration as closed-loop delivery** | 🔴 requirement 2 | Letter claims the honest level (AnimBP, state machines, blend spaces, montages) and names the 3C-module boundary. ⚠️ **Do not re-open the 2026-08-19 error** that recorded AnimBP authoring as "not evidenced"; it was corrected 2026-08-21/22 and AnimBP fluency **is** claimable |
| **Procedural animation as a shipped system** | 🔴 requirement 2 | Not claimed. The nearest true systems are the RBF auto-fit clothing system and the runtime rig, and neither is relabelled as procedural animation |
| **Onsite, four US-region sites** | ⚠️ structural | One sentence in the letter's close, sourced to the standing relocation and onsite answers. **US work authorization is unresolved here, see below** |
| **Comp unknown** | ⚠️ open | Ask their band in the first reply. Never name a number first; the $150k floor is private and never spoken |
| **Level** | 🟢 none | "Lead" matches, and the summary self-describes as Lead per the level-match rule. This is one of the few reqs in the funnel with no level mismatch to explain |

## Not claimed

Call of Duty or equivalent runtime animation experience · dual-perspective or third-person
animation systems · animation graph or state-orchestration authorship as a job responsibility ·
procedural animation as a shipped system credit · a 3C (character, camera, control) module ·
netcode, prediction, or rollback · shipped Chaos Cloth · any NetEase studio, title, or roadmap
fact (none was verified in this packet, so none appears in the documents)

## ❓ Open questions, Te only

1. **US work authorization.** Every site on this req is onsite and US-region. The SSOT is
   `source-profile/private-answers.md`, which is **gitignored and not present on this machine**,
   and [03-jobs-guide.md](../../03-jobs-guide.md) records that its work-rights entries have been
   wrong before (the Malaysia correction, 2026-09-02). **Answer this before any form is
   touched.** A wrong work-authorization answer on a submitted ATS form cannot be recalled.
2. **Which site, and is "Vancouver" WA or BC?** The board lists it inside a US-region set, and
   NetEase has not been checked. If it is BC, Te has already confirmed Canada relocation as a
   yes (2026-08-21). If he has a preferred site, the letter's close should name it.
3. **Both NetEase reqs, or one?** `5226056007` (Singapore) is still live and unpacketed. Same
   company, same title, same Greenhouse token, so both applications will likely land in front of
   the same recruiting org. Apply to both, or pick one?
4. **How far did the Valorant runtime rig actually go?** The record says recoil, lean, and most
   first-person actions. **Did it touch aim offsets, ADS, or weapon-state transitions?** If it
   did, that is the single highest-value fact available for this req, and it would go into
   `resume-master.md` first and only then into a variant. It is **not** assumed anywhere in this
   packet.
5. **Anything shooter-side not yet in `source-profile/`?** Same rule: it enters the master from
   his own account, never from a JD line.

## Before anything goes out (Te only)

- [ ] Answer the US work-authorization question above
- [ ] Decide the site, and whether the Singapore req gets its own packet
- [ ] Decide the send given an unpublished band. Apply-to-everything covers it; nothing here is
      below a *known* floor, so this is send-order, not a gate
- [ ] **Re-verify the req is live** at send time, by req id `5238470007`. It was three days old
      at capture, so it should hold, but check
- [ ] **Export gate, when Te calls for it:** `grep -c "—"` must return 0 on both sendable files
      (currently **0 / 0**), then resume plus cover letter, both .docx and .pdf
- [ ] Application route is **Greenhouse** (`job-boards.greenhouse.io/neteasegames`), so the
      "apply to NetEase" procedure applies when Te calls it. ⛔ Claude fills and stops
