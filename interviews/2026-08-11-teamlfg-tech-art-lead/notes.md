# Notes — teamLFG (PlayStation Studios), Tech Art Lead

**Status:** 🔥 **ACTIVE — FINAL LOOP: TWO DAYS, Sep 9–10, six sessions, MS Teams.** Still
outranks everything else in the pipeline. A 59-page **Loop Binder** arrived 2026-08-28 from
Felipe (the friend) and his agent — full schedule, seven interviewer dossiers, mock kit,
14-day plan: [Te-teamLFG-Loop-Binder.pdf](Te-teamLFG-Loop-Binder.pdf).
**Operational digest + SSOT verification: [round-2-panel.md](round-2-panel.md)** — the
binder has 🔴 **eight fact-conflicts/unknowns vs the record** (Dead Space credit, iAnimate,
Squid Validator, Tell Me Why, Microsoft dates, "grew the function to N", plus two found
2026-09-01: the spine opens at Namco 2004 when the first game job is **Ronin 2000**, and
**Bonfire Studios 2019–2020 is missing from the career spine entirely**) that Te must
resolve before rehearsing its model answers.

✅ **The mock question set is complete (2026-09-01): all six sessions, 47 questions.**
Reorganized 2026-09-02 into **six numbered sheets matching the loop order**, teardown
drills folded in:
[sheet-1-origin-story.md](sheet-1-origin-story.md) ·
[sheet-2-production-leadership.md](sheet-2-production-leadership.md) ·
[sheet-3-product-alignment.md](sheet-3-product-alignment.md) ·
[sheet-4-rigging-tech-art.md](sheet-4-rigging-tech-art.md) ·
[sheet-5-engineering.md](sheet-5-engineering.md) ·
[sheet-6-design.md](sheet-6-design.md). Each is
self-sufficient — questions, answer beats, Te's verified material, landmines, and the
questions to ask — so any one can be handed to Felipe to run cold. The 🔴 **master open-questions
table** (22 items, all Te's to answer) lives at the end of `round-2-panel.md`. Day 1 opens with **Te presenting on teamLFG's own template**
(authored by interviewer M.E. Chung): ~10 min, four sections (Road to Games · Recent Gig ·
Why teamLFG · Career Goals), ~1 hour of build by their instruction. **Full spec recorded in
the prep doc**; Te keeps the working .pptx outside the repo. Four mocks with Felipe: Aug 31, Sep 4, 7, 8.
**Folder created:** 2026-08-11. The process predates the tracker; this packet was built the
morning of the interview, so there is **no resume.md or cover-letter.md here** — whatever was
originally sent (if anything) isn't recorded. See "Origin" below.
**Where:** ✅ **United States, Remote** (their whole Greenhouse board is US Remote); HQ Bellevue, WA
**Comp:** 🟢 **$143,000 – $215,000 base published**, Seattle-quoted, varies by geography.
SIE benefits, 401(k) match, bonus eligible.

## Interview

| | |
|---|---|
| **Date** | 2026-08-11 |
| **Shiek Wang** | Hiring manager. Career **art director** — Halo concept art → Art Director, *Destiny 2* → Supervising Art Director, *Marathon* → teamLFG |
| **Javier Burgos** | **Senior Rigging TechArt Lead, Bungie.** Rigger on *Destiny*; Principal Technical Artist on *Marathon*. Maya / Python / MEL. Ex-Crystal Dynamics, Carnegie Mellon |
| **Rehearsal script** | [mock-interview.md](mock-interview.md) — two mock rounds, one per interviewer |
| **Pocket version** | vault `Career/Interviews/TeamLFG Tech Art Lead Interview Book.md` |

**Expect a test.** Bungie-lineage studios commonly run paid art/tech tests for senior roles.
Best available process detail (ArtBlast's Bungie hiring guide, artblast.co — the one solid
source; Glassdoor blocks fetches and climbtheladder's question list is auto-generated junk):

1. Portfolio review (1–3 wks) — "generic AAA without Destiny-adjacent quality won't advance"
2. Recruiter screen (30–45 min)
3. **Lead artist interview (60–90 min)** ← *tonight's stage* — "production workflow, tool
   choices, how you handle feedback, live-service cadence"
4. **Paid art test (1–2 wks, compensated)** — brief with style refs + tech specs
5. Final panel (2–3 hrs) — collaboration, pressure in live-service cadence, cultural fit

Their stated character-art bar is *"silhouette clarity at distance"* — the readability angle
in the prep is their own vocabulary. **teamLFG itself has zero interview reviews anywhere**
(announced May 2025) — Te may be among the first through this loop.

## The JD, and what changed by finding it

The Tech Art Lead JD had **never been captured** — teamLFG existed in the tracker only as an
interview row. Pulled from the Greenhouse public API this morning. Three things it changed:

1. **The role is Lead + IC with explicit people management** — "define the team's goals while
   also contributing directly as an IC in early stages," "build and manage the Technical Art
   team, including mentoring and management of internal Tech Artists **and overseeing external
   Tech Art work**." Star Atlas (4 vendor studios) and Riot (5 direct reports) both answer this
   directly. It is not a senior IC seat.
2. 🔴 **Substance Painter is a REQUIRED skill.** The Substance blocker that has been sitting
   open since 2026-08-02 — gating Wargaming, Epic, and Riot Sydney — is live in this room
   today. Scripted answer drafted in the mock file; **Te needs to confirm the real answer.**
3. **Comp is published**, which changes negotiation posture from "ask early" to "name no
   number" per [09-negotiation-guide.md](../../09-negotiation-guide.md).

## Requirement map

| Their requirement | Evidence |
|---|---|
| Rigging workflow & pipeline creation | The LoL toolset · Valorant character/weapon systems · Blizzard modular components |
| Maya, **Substance Painter**, Photoshop, Python | Maya and Python are career-long. 🔴 **Substance is the gap.** |
| Translate art-team goals into solutions with cost/quality tradeoffs | Star Atlas standards across 4 vendors · Tencent studio standards from zero |
| Clear technical documentation, simplify complex topics | Cross-studio standards docs · **how-to walkthrough videos for his own tools** |
| Stability, performance, memory across platforms | RenderDoc / Nsight / Unreal Insights, whole-game; UE5 pipeline benchmarks at Star Atlas |
| Unreal Engine | UE4 and UE5, 2017–2024, four employers, incl. a custom C++ plug-in |
| Managing external resources | 4 external vendor studios, no internal reports — influence and tooling only |
| Shipping across PC and console | EA, Blizzard, Riot |
| *Nice:* R&D / incubation success | Tencent (new studio), Blizzard Titan, Series.ai (5 prototypes) |
| *Nice:* custom shaders | HLSL / GLSL held |
| *Nice:* **gameplay VFX** | 🔴 **Gap** — named honestly in the mock answers |
| *Nice:* modular environment systems | Bidirectional Maya↔Unreal env tool · Unreal PCG |

## Angles worth using

- **"Moment-to-moment game feel"** is their phrase and the Valorant runtime rig is the exact
  answer — a parameter-driven runtime rig for recoil/lean/first-person actions, written before
  Control Rig existed, on a game where weapon feel *is* the game.
- **Shiek's ShotGrid tell.** He publicly named review/feedback/cross-department alignment as
  what he values in tooling. The Unreal look-dev review tool is aimed straight at him.
- **Comedic and whimsical characters** — *The Simpsons Game* and League. Don't let the Valorant
  credit imply realism-only.
- **LoL vets on staff** may have shipped through Te's champion toolset. Still worth the
  LinkedIn pass.
- **mGear 3.0 contributor** is the peer credential with Javier specifically.

## Origin — still unrecorded

**[NEED]** How did this process start — recruiter, referral, or application? Nothing in the
repo records it, and there's no submitted resume on file. Worth asking today so the tracker
is accurate, and worth knowing whether someone inside advocated for him.

## After the call

- [ ] **Debrief within the hour** — template in [08-interview-guide.md](../../08-interview-guide.md)
- [ ] Thank-you notes within 24h, one per interviewer, each referencing something specific they said
- [ ] Record the outcome and next stage in [03-jobs-guide.md](../../03-jobs-guide.md)
- [ ] If a test is issued, scope and timebox it before agreeing
