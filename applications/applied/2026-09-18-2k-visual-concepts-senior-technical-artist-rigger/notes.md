# 2K / Visual Concepts — Senior Artist, Technical (Rigger), NBA 2K (California)

**Status: 🟡 `drafted` + ✅ exported 2026-09-18. Not sent.**
Found by the 2026-09-18 scan. JD captured verbatim in [job-description.md](job-description.md).

**Te's ruling, 2026-09-18: the temp hourly seat is in scope.** He called "export the 2K
application" twice after the hold below was surfaced, which under the reaffirm rule is the
decision. Packet built the same day from the master under the selection-only rule
([resume.md](resume.md), 29/29 bullets master-verbatim; [cover-letter.md](cover-letter.md),
~360 words) and exported to `submitted/`: resume **2 pages** at 9.8pt / 0.5in with the page
break landing cleanly before the Riot Principal heading, cover letter **1 page** at defaults,
em-dash count 0 on both, and every 6-word window in both .docx files verified against its
source markdown. **UCap was removed from both documents mid-build on Te's correction** (he
worked with it, did not build it) and the master was corrected the same day. **Apply to `2k/7978391003` only**, never both boards
(see § Dedup note).

## Gaps: named here, claimed nowhere

Three items from their qualifications and nice-to-have lists are **unrecorded in
`source-profile/`**, which is not the same as known-absent. None appears on the resume or in
the letter. **[NEED: Te]** for each, so the answer is ready for a screen:

| JD item | What the documents carry instead | Ask Te |
|---|---|---|
| **ngSkinTools** (nice-to-have) | "skinning and weight painting" in the Technical Art row; clean skinweight work is implied by 8 shipped Overwatch heroes and every Valorant agent | Used it or not? If yes, it goes in the Languages / Tooling row next to mGear |
| **PyMel** (qualification: "Python/PyMel") | Python, Maya API, MEL in the Languages row | Almost certainly yes given 15 years of Maya Python, but it is not written down. Confirm and add to `technical_programming.md` |
| **Jiggle joints / dynamic simulation setups** (nice-to-have) | "ragdoll and cloth simulation" in Technical Art; Anim Dynamics, Rigid Bodies, Cloth in Engines; the Blizzard cloth tools bullet | Secondary-motion and jiggle setups in Maya specifically: done or not? |

Also **not claimed:** anything about the NBA 2K engine (proprietary), any
real-player-likeness capture claim, and **UCap** (removed from the packet and corrected in
the master on Te's 2026-09-18 note that he worked with the system and did not build it).

**Level answer, prepped for the screen only:** the last four titles are Technical Art Director
and this is a Senior IC reporting to a Lead. **The letter does not raise it** (Te, 2026-09-18:
no need to explain applying for a smaller role). If a screener asks, the answer is that the
hands-on character work is what he wants to be doing, plus the fact that he animates with the
rigs he builds.

| | |
|---|---|
| **Requisition** | **`R_118611`** — the stable identity. Double-posted to two boards, see § Dedup note |
| **Board IDs** | Greenhouse `2k` / `7978391003` · Greenhouse `visualconcepts` / `7964938003` |
| **URL** | https://job-boards.greenhouse.io/2k/jobs/7978391003 (apply to **one** board only) |
| **Team** | NBA Tech Art, **Novato**. Reports to the Lead Technical Artist |
| **Location** | Board field reads *California, United States*. 🔴 **No remote language anywhere in the posting**, and the bands are state-tiered, so treat it as location-based |
| **Employment** | 🔴 **Temporary.** The body says *"expert character rigging artist (temporary)"* |
| **Published band** | **CA $54 - $75/hr** · NY / NJ / MD / CO $48 - $68/hr · (third tier $47 - $67/hr) |
| **First published** | 2026-08-26 |
| **Last updated** | 2026-09-10 |

## 🎯 Why this is the strongest craft match on file

Every line of the "What You Will Do" list sits in Te's deepest area:

- Update character rigs to improve deformation and simulate human anatomy
- **Math node networks** for body and face rigs
- **Blendshapes and corrective shapes**
- Clean **skinweight and blendweight maps**
- **Python automation**, procedural setups, workflow efficiency
- Diagnose and resolve rigging errors across tools and the game
- Stated quals name **Maya**, human anatomy and deformation, **Python/PyMel**, and
  **FACS-based rigs**

The 2026-09-11 scan already called this title *"the purest title match on record."*

## 🔴 Why it is not auto-packeted: the comp question is Te's, not mine

The band **straddles the floor rather than clearly failing it**, which is why this is a
question rather than a decision:

| | |
|---|---|
| CA ceiling, $75/hr | ≈ **$156,000** annualized — **above** the $150k floor |
| CA midpoint, $64.50/hr | ≈ $134,000 — below |
| CA floor, $54/hr | ≈ $112,000 — well below |

And the annualization is generous on its face: this is **hourly and temporary**, so there is
no base salary, and benefits, bonus and equity are not part of it. A $150k *base* floor and a
$75/hr *temp rate* are not really the same unit.

**[NEED — Te]: is a temp hourly seat in scope at all?** The apply-to-everything decision
governs postings above the floor, and the below-floor ruling was written about permanent base
salaries. A temporary contract at this rate is a case neither one squarely covers.

Two further flags if it is in scope:

- **Level.** Pitched as a Senior IC reporting to a Lead, while the recent arc is technical art
  leadership. Not a disqualifier under apply-to-everything, but it is a positioning question
  the letter would have to answer.
- **Location.** No remote language at all. Relocation is open and offer-dependent
  ([03-jobs-guide.md](../../03-jobs-guide.md) § Must-Have), but relocating for a temp contract
  is a different proposition from relocating for a permanent seat.

## Dedup note — ✅ RESOLVED 2026-09-18: one seat, not two

The open question from the 09-18 scan is answered. **This is the same requisition as the
2026-09-11 row in the tracker, and Visual Concepts is not filling two rigging seats.**

Verified against the Greenhouse public API, which exposes a `requisition_id` field the public
job page does not show:

| Board / job ID | Title | Location field | Requisition | First published | State |
|---|---|---|---|---|---|
| `2k/7978391003` | Senior Artist, Technical (Rigger) - NBA 2K | California, United States | **`R_118611`** | 2026-08-26 | ✅ live |
| `visualconcepts/7964938003` | Senior Artist, Technical (Rigger) - NBA 2K | Novato, CA | **`R_118611`** | 2026-08-26 | ✅ live |
| `2k/7930922003` | *(recorded 2026-09-11)* | — | — | — | 🔴 dead, API returns nothing |
| `visualconcepts/7930598003` | *(recorded 2026-09-11)* | — | — | — | 🔴 dead, API returns nothing |

**Both live listings carry the same requisition ID and the same first-published date**, so they
are one opening double-posted to the parent-label board and the studio board. The pair recorded
on 09-11 has been removed from Greenhouse entirely, which means the seat was reposted under new
board IDs rather than duplicated.

⚠️ **Apply once, to one of the two URLs.** Applying to both would put two applications against
`R_118611` in the same ATS, which is the exact failure mode this check exists to prevent.

📌 **Lesson for the scan procedure: the board job ID is not the requisition ID.** Deduping on
the URL's numeric ID would have opened a second packet for this seat. The API's
`requisition_id` is the stable identity and the public posting never shows it. This is the
third identity-shift case in the pipeline (cf. Blizzard R027921 retitled, Tencent R105688 under
two LinkedIn IDs) and the first one where two *live* URLs pointed at a single req.

**None of this changes the hold.** The seat is still temporary, still hourly, still Novato with
no remote language, and the comp question above is still Te's to answer.
