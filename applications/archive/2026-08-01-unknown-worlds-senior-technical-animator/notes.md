# Notes — Unknown Worlds Entertainment, Senior Technical Animator (*Subnautica 2*)

**Status:** ⏸️ **HOLD — Te's ruling 2026-08-14: "let's forget those two for now"**
(decided together with Asobo, the other below-floor posting). Drafted, never sent.
**Reversible:** the posting is live and the packet is built — one re-verify from sending if
Te changes his mind. Do not re-raise as an open question.
**Created:** 2026-08-01
**JD capture:** ✅ Verbatim — ✅ **URL supplied by Te 2026-08-14 and verified live**
(Greenhouse API, posting updated 2026-08-06). The pasted text matches the live posting.
**URL:** https://job-boards.greenhouse.io/unknownworlds/jobs/8621850002
**Comp:** 🔴 **$113,000 – $144,000 (California, published)** — **ceiling is $6k below the
$150k floor.**

---

## The honest assessment

**This is the best pure-craft match in the entire pipeline, sitting behind one hard
requirement he doesn't cleanly meet.**

Strip away titles and this is a job description for what Te has actually done for twenty
years: real-time character and creature rigging, deformation, runtime animation systems,
and the animator-facing tools that make a team productive. Line by line, the *Qualifications*
section matches better than any other posting on file — including the two Riot reqs.

**What lands hardest:**
- **Runtime gameplay animation.** The *Valorant* UE4 runtime rig — parameter-driven recoil,
  lean, and first-person actions, built pre-Control-Rig — is a near-verbatim answer to
  their "state-driven and parameterized animation approaches, runtime gameplay animation,
  performance-conscious implementation." Worth noting this material only entered
  `source-profile/` on 2026-08-01; before that, this application would have looked far weaker.
- **Creature systems.** Tencent: owned all monster/creature rigging *and* partnered with
  engineering on monster pathfinding to define movement and feel. For a Subnautica sequel,
  that is the single most on-theme thing in his history.
- **Animator-facing tooling.** LoL toolset, Blizzard animation workflow tools and cloth,
  Tencent pipeline toolset. Their fifth responsibility is his career.
- **Rigging fundamentals** — weighting, blend shapes, deformation joints, Blender. Well
  above a Senior bar.
- **Remote, globally distributed.** He's done exactly this since 2022, including four
  vendor studios across time zones. **This is the only posting in the pipeline that is
  natively remote with no relocation conversation attached.**
- **He was an animator first.** *Bruce Lee* fighting styles, Massive crowds, EA cinematics.
  Their "deep understanding of animation, art fundamentals, and aesthetic judgment" is a
  qualification most technical animators fudge; he doesn't have to.

**The blocker:**

🔴 **"At least one shipped Unreal Engine 5 title in a Technical Animator role."**

This fails on two axes at once:
1. **Engine version** — his shipped Unreal title is *Valorant*, which is **UE4**. His UE5
   work is *Star Atlas*, and whether it shipped in his window is still open
   (cross-cutting blocker #4 in [03-jobs-guide.md](../../03-jobs-guide.md)).
2. **Role framing** — at Star Atlas he was Technical Art **Director**, not a technical
   animator. Even if Star Atlas shipped, "in a Technical Animator role" is a stretch.

The cover letter names this in its fourth paragraph and makes the argument for why the
underlying work transfers, rather than hoping the reader doesn't check. That's the right
call for a studio this size — Unknown Worlds is small enough that the hiring manager will
read the resume properly.

🟡 **Animation Blueprints specifically.** `source-profile/` has Blueprints and Control Rig
but not Animation Blueprints by name. Their second qualification leads with it. The resume
does **not** claim Animation Blueprints. Worth confirming — see Blocking.

## 🔴 The comp problem — resolved 2026-08-14, and it's the bad answer

**The band is published and its ceiling is below the floor: $113,000 – $144,000
(California).** The $150k floor sits **$6k above the top of their range.**

The 2026-08-01 guess — "$140–190k, possibly near the floor" — was optimistic. The real
number means a *best-case* offer at the top of their band still fails a hard constraint,
and the realistic offer for a Senior IC hire lands mid-band, around **$128k**.

**This puts Unknown Worlds in the same category as Asobo (€33–51k):** the standing
apply-to-everything decision explicitly exempts postings that fail a hard constraint, and
"below the floor" is one of the two named valid reasons for a `hold`
([03-jobs-guide.md](../../03-jobs-guide.md)). **This is now Te's call, not a recommendation
the toolkit should make for him.**

**Two things worth knowing before deciding:**

1. **The range is labelled California.** Te's legal address is Redmond, WA, and the posting
   says pay varies by location — so the applicable number could differ. ⚠️ **Don't assume
   it's higher:** California and Seattle are both top-tier US markets, and CA ranges are
   usually at or near the top of a company's US bands. If this is pursued at all, the first
   question to the recruiter is *"is there a Washington-specific range?"* — but plan for
   the answer being "roughly the same."
2. **Nothing else about the fit changed.** This remains the best pure-craft match on file
   and the only natively-remote role with no relocation conversation. The argument for
   sending anyway is strategic, not financial: KRAFTON is a large parent company, a
   process here creates a relationship, and bands are sometimes flexible for a candidate
   who is visibly over-qualified. The argument against is that it's a Senior IC title at
   sub-floor pay, and running that process costs weeks of attention the live pipeline needs.

**The other blocker is unchanged and still real:** the shipped-UE5-title requirement.
Below-floor comp *and* a hard requirement he doesn't cleanly meet is a materially weaker
case than the craft match alone suggests.

There's a positioning cost worth naming even so: applying to Senior IC roles while
targeting Principal/Director elsewhere is fine in isolation, but if it becomes the pattern
it drags the anchor down across the search. That's an argument for **how to talk about
level in the process** — go in stating Principal-level scope and let them slot him up if
they want him — not an argument against applying.

## Ranking — rewritten 2026-08-14

**Was #3 in the send queue. Now a `hold` candidate pending Te's decision**, alongside
Asobo. Not because the craft fit weakened — it didn't — but because the hard constraint
it was assumed to clear turned out to fail.

*(Historical note: the old ranking benchmarked this against Netflix — "$310k floor,
Principal, remote" versus "unstated comp, Senior, remote." Netflix closed unsent on
2026-08-13, so that comparison is gone. The pipeline's top is now Unity.)*

**If the UE5 question resolves favorably (Star Atlas shipped 2022–2024), the requirement
gap closes — but the comp gap doesn't.** That fact is still the highest-leverage unknown
in the search for *other* reqs; it no longer rescues this one.

## Blocking

- [ ] 🔴 **Did Star Atlas ship while Te was there?** Now load-bearing rather than
      housekeeping — it decides whether he meets a *stated hard requirement* here.
- [x] ✅ **Animation Blueprints confirmed 2026-08-03** — built them, plus Unreal Motion
      Matching and Lyra. Now on the resume; their second qualification is fully met.
- [x] ~~**Ask comp before a full process.**~~ ✅ **Answered by the posting itself
      2026-08-14: $113–144k (CA). Below floor.** No longer a question to ask a recruiter —
      it's a decision for Te. See the comp section above.
- [x] ~~🔴 **[NEED — Te]: send anyway, or hold?**~~ ✅ **Answered 2026-08-14: HOLD.**
      Decided together with Asobo. Below-floor comp plus an unmet hard requirement
      outweighed the craft fit and the remote terms.
- [ ] **Portfolio / demo reel.** A rigging-and-animation role is exactly where the reel
      carries the most weight, and it's "almost finished"
      ([source-profile/project_01.md](../../source-profile/project_01.md)). **This is the
      application where finishing the reel most directly changes the outcome.**
- [ ] **Hair simulation** (preference) — not held. Low priority, it's a preference.

## Not claimed

- No Animation Blueprints claim.
- No shipped-UE5-title claim; the letter states the gap explicitly.
- No hair simulation.
- No underwater-game or Early Access experience.
- Star Atlas is described as UE5 production work under a Technical Art Director title,
  which is accurate — not as technical animation.

## Worth knowing

**Unknown Worlds is owned by KRAFTON** (PUBG, and the parent of several Western studios).
That matters for comp benchmarking — KRAFTON Americas bands, not indie-studio bands — and
it's worth asking how much autonomy the studio retains post-acquisition.

**The studio has had a turbulent recent period.** *Subnautica 2* has been the subject of
public reporting around the founders' departure and a dispute with KRAFTON over an earnout.
Do not raise it unprompted, but **do** go in informed, and it's reasonable to ask
neutrally about team stability and creative direction. It's also relevant to weighing an
offer against the runway situation at Series Entertainment — trading one uncertain situation for
another is worth doing with open eyes.

**The original *Subnautica* is a strong creature-design game** with a small team and a
distinctive craft culture. If Te has played it, that's genuinely useful in a conversation
here — this is a studio where knowing the game reads as interest rather than flattery.

**Recruiting security note from the posting:** legitimate contact only comes from
`@sds.com`, `@krafton.com`, `@unknownworlds.com`, or `@pubg.com`. Anything else is a scam.

- [ ] Add Unknown Worlds / KRAFTON to [04-companies-guide.md](../../04-companies-guide.md) if pursuing
