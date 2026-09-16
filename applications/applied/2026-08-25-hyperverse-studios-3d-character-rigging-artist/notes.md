# Notes — Hyperverse Studios, 3D Character & Rigging Artist

**Built:** 2026-08-25 (vault inbox drop, Hermes)
**Status:** `drafted` · never exported · **ranked LOW**
**Track:** B (IC, multi-hat), leading with character and rigging

---

## Verification

| Check | Result |
|---|---|
| Application form (Tally) | ✅ **live 2026-08-25**, HTTP 200, accepting responses, no expiry stated |
| Studio LinkedIn | ✅ **exists** — Chennai, India · 2–10 employees · Computer Games · **founded 2025** |
| LinkedIn hiring post | ✅ ~2026-08-19, and it says **remote contract** (the form itself states no location) |
| Studio website `hyper-verse.in` | 🔴 **does not resolve** — HTTP 000 on all four variants tried; DNS returns a name with no address |

The dead website is the one thing that gives me pause, though it is not disqualifying on its
own for a studio founded in 2025 with under ten people. The LinkedIn company page, the
active Tally form, and the `hr@hyper-verse.in` contact all corroborate each other.

---

## Craft fit

**The rigging half is one of the cleanest matches in the funnel.** The posting asks for
game-ready characters, creatures, **outfits**, and props, plus anatomy, deformation, facial
topology, and Unreal character pipelines. Against that:

- **Outfits** is answered by the Microsoft RBF clothing system, every garment auto-fit across
  all 14 Xbox Avatar proportions
- **Facial topology and deformation** is answered by the Riot joint-based FACS tool and the
  EA UCap 80-joint facial system
- **Creatures** is answered by Tencent, where he handled all monster and creature rigging
- **Unreal character pipelines** is answered by the Valorant runtime rig plus Control Rig,
  Animation Blueprints, and MetaHuman
- **Skinning and deformation quality**, which they call out twice, is the through-line of the
  whole career

## 🔴 The mismatch, and it is real

**This is a hybrid character-artist plus rigger req, and Te is only the rigger half.** The
posting wants "character modeling, sculpting, texturing, rigging, and skinning" from one
contractor. Two named requirements have **no support in `source-profile/`**:

| Requirement | Status |
|---|---|
| **ZBrush** | ❌ **Absent from `source-profile/` and `resume-master.md` entirely.** Sculpting is not his discipline |
| **Advanced Skeleton** | ❌ **Absent.** mGear is the direct analogue and he is a **3.0 contributor**, which is a genuinely strong adjacent claim, but it is not the same tool |

Both are named honestly in the cover letter rather than papered over. **No bullet was written
to answer either one**, per the standing rule that new bullets enter the master first.

If they want one person to carry a character from sculpt through to engine, he is a partial
fit. If the real pressure is rigging, skinning, deformation, and Unreal integration, he is
overqualified.

---

## ⚠️ [NEED — Te] Two decisions before this goes anywhere

1. **Compensation is asked in INR per month, and both fields are required.**
   The form wants **Current Monthly Compensation (INR/month)** and **Expected Monthly
   Compensation (INR/month)**. This is an India-market contract at a sub-ten-person studio,
   so it will land **far below the $150k US floor**, probably by an order of magnitude.
   `source-profile/application-answers.md` has no INR figure and no monthly-rate answer.
   **Under apply-to-everything this still gets a packet and is not a `hold`**, but the two
   comp fields cannot be filled without a number from Te. There is also no honest answer to
   "current monthly compensation in INR" at all.

2. **Portfolio, and it gates this one harder than most.**
   They state they value **portfolio quality above formal qualifications**, and the form
   requires an ArtStation or website link showing *"character modeling, sculpting, rigging,
   skinning, and game-ready production."* Cross-cutting blocker #2 in
   [03-jobs-guide.md](../../03-jobs-guide.md) still has the site unfinished, prototype links
   missing, and the reel not final. For a posting that explicitly ranks portfolio first, a
   thin link is worse here than at a studio screening on résumé.

**Also worth knowing:** they ask whether he is comfortable with a **practical character
modeling/rigging assessment**. The letter says yes. If the assessment leans modeling and
sculpting rather than rigging, that is where the ZBrush gap surfaces concretely.

---

## Ranking rationale

Ranked **low** despite the strong rigging match, on three counts that are all commercial
rather than craft: India-market monthly comp far under the floor, a required portfolio he
cannot currently show at full strength, and a half-scope match on the art side. The craft
argument for sending it anyway is that creature, garment, and facial deformation on a UE5
period title is genuinely his work.
