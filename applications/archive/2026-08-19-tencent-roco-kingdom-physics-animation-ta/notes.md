# Notes: Tencent 《洛克王国：世界》 Technical Art, Animation-oriented (physics)

**Status:** ⏸️ **ON HOLD — Te's call 2026-08-19: *"if it's not a match then let's not do it."***
Resume built and current, no cover letter, no export, nothing sent. Parked rather than deleted,
so it can go same-day if he changes his mind.

⚠️ **Note the tension with the standing decision.** [03-jobs-guide.md](../../03-jobs-guide.md)
records **"Apply to everything" (Te, 2026-08-01): fit analysis ranks send order, it never gates
whether to apply** — a rule he wrote specifically to stop himself self-rejecting, and reaffirmed
for this very cluster on 2026-08-17 (*"the studio screens for language; he does not
self-reject"*). This is one requirement out of nine, and the honest read is 8 of 9 clearing with
one partial miss, not a mismatch. Recorded here because he made the call knowing the packet was
already built; he can reverse it cheaply.
**Req:** 技术美术-动画向 · post 2020691350118363136 · 深圳 · IEG · 三年以上经验
**Posting updated:** 2026-08-10. ✅ Verified live 2026-08-19 (apply button present, login-gated).
**URL:** https://careers.tencent.com/jobdesc.html?postId=2020691350118363136
**Split from:** [2026-08-17-netease-tencent-rigging-animation-ta-china](../2026-08-17-netease-tencent-rigging-animation-ta-china/notes.md)
(req #11 of 14). That packet's own rule: *"If any single req deserves a bespoke pass, say so and
it gets its own folder."* Te asked for one on 2026-08-19.

## Why this req needed its own resume

**It is a physics animation req, not a rigging req.** The cluster resume leads with the League
of Legends toolset and rigging systems. This posting wants secondary motion and cloth:

| Their ask | Tier | Evidence |
|---|---|---|
| UE Springbone: Kawaii Physics, AnimDynamics, Spring Controller, **incl. 二次开发** | 精通 (mastery) | 🟡 **Anim Dynamics and Rigid Bodies yes. Kawaii Physics and Spring Controller confirmed NOT used (Te, 2026-08-19), not claimed.** Plug-in secondary development is real: custom Unreal C++ plug-in shipped on Valorant |
| UE cloth sim: **Chaos Cloth and NvCloth**, shipped, independent optimization | 精通 (mastery) | 🔴 **Hands-on both, no shipped title** (Te, 2026-08-19). Production cloth yes, at Blizzard. Production *UE* cloth no. The one real gap; see below |
| Solver-level differences NvCloth vs Chaos (architecture, collision, perf) | Required | 🟡 Hands-on with both, and twenty years tuning constraint solving, collision, and perf budgets in production |
| Animation Blueprint, State Machine, Physics Asset config | 熟悉 | 🟡 UE4/UE5 career, runtime rig, Control Rig. Blueprints listed; Physics Asset not named in profile |
| Artistic judgment on physics naturalness and style match | Required | 🟢 Started as a working animator, twenty years in character art, look-dev review across four vendor studios |
| Rigging fundamentals: hierarchy, weights, constraints | 熟悉 only | 🟢 Twenty years, far past this bar |
| Python or Blueprint scripting, independent tool building, standardization | Required | 🟢 Python 20 years, LoL toolset, Kaiju toolset, Qt/PySide, batch automation |
| Creature/companion physics (人形角色、精灵伙伴) | Core duty | 🟢 All monster and creature rigging at Tencent |
| Perf budgets, LOD tiers, platform differences | Core duty | 🟢 Set quality and performance benchmarks for a full UE5 open-world pipeline |
| 3+ years, shipped | Minimum | 🟢 20+ |

**Tencent history is an asset here.** He was TAD at Kaiju Studio (TiMi Seattle), drove rigging
standardization with HQ. Same company, and this req is IEG rather than TiMi, but internal
familiarity is a real advantage worth raising in any screen.

## ✅ Cloth question closed 2026-08-19 (Te) — and it is a genuine partial miss

**Te's answer: *"I've used Chaos and NvCloth, but I have not used it in a production setting."***
**Kawaii Physics and Spring Controller: not used.** Both recorded in
[source-profile/02_core_capabilities.md](../../source-profile/02_core_capabilities.md), closing
a [NEED] that had been open since 2026-08-16.

**What that does to the fit, stated plainly.** Their requirement #3 is 精通 mastery of Chaos
Cloth and NvCloth **with 实际项目落地经验, real shipped-project experience, and the ability to
independently optimize cloth**. Requirement #4 wants solver-architecture-level comparison
between the two.

- 🟢 **Production cloth simulation: he has it.** Blizzard, cloth tools and cloth setup and cloth
  simulation, 8 Overwatch heroes shipped through that system.
- 🔴 **Production *UE* cloth: he does not.** Chaos and NvCloth are hands-on only.

So he clears "has shipped cloth", not "has shipped cloth in these two solvers". That is their
single most specific bar and it is the one real gap in the packet. **Per the standing
apply-to-everything decision this does not gate applying**, but do not let the documents blur
it, and do not be surprised if it comes up first in a screen.

**How it is handled on the resume:** Chaos Cloth and NvCloth are named in the **skills rows
only**, which is an accurate familiarity claim and picks up the exact keywords. They appear in
**no achievement bullet**, and no bullet attaches "shipped", "production", or "optimized" to
them. Every shipped-cloth claim on the document is the Blizzard work.

**Prepped screen answer** (same shape as the MotionBuilder and Niagara answers already in the
story bank: name the real level, then show the transfer):

> Production cloth simulation, yes: I built the cloth tools, setup, and simulation for
> Blizzard's character team, and eight Overwatch heroes shipped through that system. Chaos and
> NvCloth specifically I've worked in hands-on, but not on a shipped title. The solver concepts
> underneath are the same ones I've been tuning in production for twenty years: constraint
> solving, collision handling, LOD tiers, and performance budgets per platform.

⛔ **Do not let the answer drift into implying shipped UE cloth.**

**Kawaii Physics** is named explicitly in their requirement #2 and would have been an exact
keyword match, but Te has not used it, so it is not on the document. Same for Spring Controller.

## Before sending

- [x] ~~Answer the Chaos Cloth / NvCloth question~~ ✅ **Closed 2026-08-19**, SSOT updated,
      resume adjusted
- [x] ~~Kawaii Physics and Spring Controller~~ ✅ **Not used, not claimed**
- [ ] Cover letter (not written yet). **Should it name the cloth gap directly?** The Torn Banner
      precedent says yes when the gap is their #1 or #2 requirement: state the real level, show
      the transfer, and let the shipped Blizzard cloth work carry it. **[NEED — Te]**
- [ ] Login to careers.tencent.com; the apply path is login-gated
- [ ] China work authorization is `[NEED — Te]` in `private-answers.md` and the form will ask
- [ ] Export, then em-dash gate and page-count check

## After sending

- [ ] Log in the cluster packet's [roles.md](../2026-08-17-netease-tencent-rigging-animation-ta-china/roles.md), req #11
- [ ] Tracker row
