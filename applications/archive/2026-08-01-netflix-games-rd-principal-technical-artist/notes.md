# Notes — Netflix, Games R&D Principal Technical Artist

**Status:** 🔴 **ARCHIVED 2026-08-13 — no longer accepting applications.** Te hit the closed state attempting to apply (LinkedIn). ⚠️ The *public* LinkedIn view still rendered 'live' to automation the same day — known staleness; the logged-in view is authoritative. Exported PDFs in submitted/ were never sent.
**Created:** 2026-08-01
**JD capture:** ✅ Verbatim (`inbox/netflix.txt`) + ✅ **URL verified live 2026-08-01**
**URL:** https://www.linkedin.com/jobs/view/4409212548/
**Comp:** **$310,000 – $520,000** — stated in the posting
**Competition:** 🔴 **200+ applicants within 7 hours of posting**

---

## The headline: this is the best-paying role in the pipeline by a wide margin

**The bottom of Netflix's band ($310k) is above Te's stretch ask ($260–280k).**

Every other posting in [03-jobs-guide.md](../../../03-jobs-guide.md) has comp listed as
"⚠️ not stated." This one states $310–520k in writing. That single fact makes it worth
applying even at a stretch on the requirements, and it has implications well beyond this
req — see the Market Intelligence note added to
[09-negotiation-guide.md](../../../09-negotiation-guide.md).

**Do not name a number in this process.** The band is published; there is no reason to
anchor below it, and Netflix's stated method is "top of market for your job family." The
correct move is to let them place him in the band.

## The honest assessment

**Roughly two-thirds of this role is Te. The remaining third is the part the posting
emphasizes most.**

**His two-thirds — and it's a strong two-thirds:**
- *"Pipeline and tooling: architect and maintain art pipelines, tools, and automation that
  allow a small team to punch well above its weight"* — this is a literal description of
  the Series Entertainment job and of twenty years before it.
- *"Rapid, focused, smaller form vs. multi-year investments"* — five prototypes (3 shipped)
  while holding down a full pipeline role. Direct.
- *"Constrained, early, or unproven platforms"* — HTML5/Three.js/Phaser in a browser is a
  genuinely constrained target, and the AI R&D work is entirely unproven-technology work.
- *"Multiple engine technologies"* — UE4 and UE5 across four employers, Unity at Bonfire
  and in the prototypes, plus web engines. Unusually broad.
- *"Art outsourcing, establishing technical specs and review processes that protect
  performance targets"* — listed as a **bonus** skill, and it may be his single best match
  in the whole posting: four vendor studios at Star Atlas plus a purpose-built look-dev
  review tool to enforce the bar.
- *"Mentor engineers and artists"* — 5 direct reports grown into senior and lead roles.

**What isn't his (revised 2026-08-03 — the list shrank):**
- ~~Deep performance optimization~~ → ✅ **confirmed hands-on 2026-08-03**: RenderDoc,
  NVIDIA Nsight, Unreal Insights; materials/texture optimization, per-tick, long-running
  game-logic profiling, whole-game. The role's hardest stated requirement is now met and
  claimed in the letter and resume.
- 🟡 **VFX, texturing, lighting authoring** — he builds tooling *for* VFX teams; he doesn't
  author VFX. Lighting credit is TribeFX, 1998. **This is now the letter's one honest gap.**
- 🔴 **Custom render features, post-process, compute shaders** (bonus) — not evidenced.

The letter names the remaining gap (effects authoring) directly. With profiling confirmed,
this application moved from "two-thirds fit with the emphasized third missing" to
"strong fit with one bonus-tier gap" — the ranking rationale below strengthens accordingly.

## Ranking

**Recommend #1 or #2 in the pipeline**, above everything except possibly Riot Sydney.

The reasoning is not that it's the best requirement match — Riot Sydney is. It's that this
is the only role in the pipeline that is **simultaneously remote, Principal-level, at a
company that pays above games-industry bands, with the number in writing.** Riot Sydney
requires relocating to Australia for unstated comp.

Expected-value ordering, roughly: a 30% shot at $310k+ remote beats an 70% shot at an
unstated band that requires moving to Sydney.

## Blocking

- [x] ✅ **Profiling confirmed 2026-08-03: RenderDoc, NVIDIA Nsight, Unreal Insights — hands-on, whole-game.** Letter and resume updated; the role's hardest stated gap is closed. *(Original question below for the record.)*
      🔴 ~~Profiling and GPU-capture experience — does he have it?~~ Twenty years of
      technical art almost certainly includes *some* Unreal Insights, Unity Profiler, or
      RenderDoc exposure; it has simply never been recorded. **This is the single
      highest-value question for this application**, and it also affects how the resume's
      Performance & Standards row should read. Added to
      [FILL-IN.md](../../../FILL-IN.md). **Do not add any profiling tool to the resume until
      Te confirms it.**
- [x] ~~**Substance Suite**~~ — ✅ **resolved 2026-08-11, applied 2026-08-13.** Working
      knowledge from the tech-art seat (Allegorithmic-era, Designer > Painter, shared
      smart-material library + workflow tooling — see
      `source-profile/technical_programming.md`). Added to the resume DCC line. The JD
      lists Substance inside a "such as" DCC menu — working knowledge covers it; never
      claim hero authoring.
- [x] ~~Confirm the posting is live~~ ✅ **verified 2026-08-01**, ✅ **re-verified live
      2026-08-13** via https://www.linkedin.com/jobs/view/4409212548/ — still accepting
      applications. *(2026-08-13 pass also folded in Claude Code + Codex — summary, skills
      line, and letter — per the 2026-08-10 ammunition note.)*
- [ ] 🔴 **Find a referral into Netflix Games — this is now the top action on this
      application.** 200+ applicants in 7 hours means the portal is a filter, not a door.
      Netflix Games has absorbed a lot of ex-AAA people; check the Riot, Blizzard, EA, and
      Microsoft threads in [10-outreach-guide.md](../../../10-outreach-guide.md).
- [ ] **Portfolio.** "Strong art skills" is a stated requirement and this is an
      art-and-craft role. The unfinished site and the broken Avatar Creator demo hurt more
      here than on a pure pipeline req.
- [ ] **Confirm "Remote" scope.** Location reads "LG/LA/Remote" — confirm remote is a real
      option for this req and not LA-adjacent-only, since comp "will vary based on location."

## Not claimed

- **Claimed as of 2026-08-03:** RenderDoc, NVIDIA Nsight, Unreal Insights — confirmed by
  Te. **PIX, Unity Profiler, and Xcode Instruments remain unclaimed** (not confirmed).
- No claim of authoring VFX, lighting, or texturing — only of building tooling for those teams.
- No compute-shader, post-process, or custom render feature claim.
- No Lua.

## Worth knowing

**Netflix Games is in a visibly uncertain period.** Netflix has restructured its games
strategy more than once, and a "Tech Lab" building experimental prototypes to *"validate
and steer emerging technology investments"* is, by construction, an R&D bet rather than a
shipping product team. That's not a reason to avoid it — it's the most interesting kind of
work on offer here — but it is worth asking directly about team stability, how long the
lab has existed, and what happens to the team if the technology bets don't land.

**Netflix's culture is a genuine variable**, not boilerplate. High autonomy, high
directness, and the "keeper test" are real and unusual. The compensation is top-of-market
partly because tenure expectations differ from the games industry norm. Worth reading
their culture memo before an interview and forming an actual opinion on it — they ask.

**The salary/stock election is unusual and worth understanding before an offer:** Netflix
lets you choose your salary/stock-option split annually. That's a meaningfully different
decision from a standard RSU grant and interacts with the equity-preference question still
open in [FILL-IN.md](../../../FILL-IN.md).

- [ ] Add Netflix to [04-companies-guide.md](../../../04-companies-guide.md) if pursuing
