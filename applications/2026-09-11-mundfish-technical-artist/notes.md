# Notes — Mundfish, Technical Artist

**Status:** 🟡 **`drafted` 2026-09-11.** Markdown only. ⛔ **Not exported, not sent.** Exporting
and applying are separately-called steps and a human submits.
**Created:** 2026-09-11, from the vault inbox drop captured 2026-08-31.
**Source:** https://mundfish.com/en/careers/technical-artist, the studio's own careers page.
**✅ Verified live 2026-09-11**, page loaded directly: posting present, `#remote` and `#middle`
tags intact, both contact routes unchanged. Verbatim text in
[job-description.md](job-description.md).
**Location:** remote (their tag, and their site describes a global remote workforce).
**Comp:** ⚠️ **not published.**

## ⚠️ There is no ATS form. The email is the application.

Their only routes are **job@mundfish.com** and Telegram **@MundfishJobs**. The packet therefore
carries [email.md](email.md), and the send is a mail send, not a form fill. Under the standing
rule that a human transmits, **Te sends it**; the draft is where Claude stops.

## 🔴 Flags for Te

### 1. The req is pitched at "Middle", 3+ years

Their own tag is `#middle` and the stated minimum is *"at least 3 years"*. Te is 20+ years, lead
and principal and director. Two consequences:

- **Comp is untested.** Nothing is published, and a middle-level band at a mid-size studio can
  land well under the **$150k floor** in [09-negotiation-guide.md](../../09-negotiation-guide.md).
  Unlike ArenaNet, there is no number to check it against, so **the floor question is open rather
  than failed**. Ask their band early, and per the standing rule never name a figure first.
- **Level mismatch is addressed once**, in the letter's close, and nowhere else. The alternative
  (sending a 20-year principal resume against a 3-year req and saying nothing) reads as a
  mis-sent application.

**[NEED — Te]: is a middle-level req worth the send at all, given the band is unknown?** The
apply-to-everything decision covers it, since nothing here is *below* a known floor; this is a
send-order question, not a gate.

### 2. Corporate structure, payment routing, and sanctions exposure

Mundfish is publicly associated with a Russian founding and a subsequent move of corporate
domicile, and **this packet has not verified either**, so nothing about it is stated as fact
anywhere in the documents. It still matters to a remote contract or employment relationship:

- **Where would payment originate, and in what currency and rail?**
- **Which entity would the agreement be with, and where is it registered?**
- **Any sanctions or banking exposure** given Te's own residency and banking arrangements.

**[NEED — Te]: your call, and worth resolving before a first conversation gets far.** These are
first-response questions to *them*, not reasons to skip the application, and they are
deliberately kept out of the letter and the email.

### 3. This is an optimization and rendering req, not a rigging and pipeline one

Worth saying plainly, because most of the funnel is the other shape. Their four responsibilities
are: new technical and visual features, **profiling and optimizing Unreal locations**, **lighting
and materials in cutscenes and locations**, and **performance measurement**. Only the profiling
half is squarely Te's. The rigging depth that carries most packets is close to irrelevant here,
which is why the resume selection is performance-first and the Riot rigging bullets are used as
*complex visual feature* evidence rather than as craft evidence.

## Fit read

Genuinely split. The profiling and optimization half is his; the lighting and hero-material half
is not.

| Their ask | Evidence | Verdict |
|---|---|---|
| **Profiling and optimization of game locations in Unreal** | ⭐ Whole-game profiling with RenderDoc, NVIDIA Nsight, Unreal Insights; draw-call, CPU, GPU, memory; per-tick and long-running game-logic profiling; material and texture budgets; LOD and per-platform targets. Star Atlas UE5 open-world: quality and performance benchmarks for the entire art pipeline, PCG environment pipelines, Nanite exporters. Tencent: set the Unreal quality and performance standards | ✅ **strong** |
| **Conducting performance measurements of tech art features** | Same record. *"Lots of experience profiling the entire game"*, explicitly whole-game rather than per-asset ([technical_programming.md](../../source-profile/technical_programming.md)) | ✅ **strong** |
| **Development and support of new technical and visual features** | The pre-Control-Rig **runtime rig in UE4**, the **Maya ↔ Unreal 4 environment tool** with a custom plug-in reading JSON, the **RBF auto-fit clothing system** across all 14 Xbox Avatar proportions, the prompt-driven Avatar Creator | ✅ |
| **Working with lighting and materials in cutscenes and game locations** | 🔴 Materials from the **performance and pipeline** side only: budgets, optimization, look-dev tooling, and a shared smart-material library in Substance Painter. **Lighting as a discipline appears once in `source-profile/`, on a 1998 architectural fly-through** | 🔴 **the real gap**, named in the letter and the email |
| Experience **writing shaders** or developing complex visual features | The "or" is satisfied by the visual features row above. HLSL/GLSL is held and listed plainly as a language; **no shader-authoring credit exists in the record** | 🟡 satisfied through the "or", not through shaders |
| Releasing large mobile projects or **AA-AAA games for PC and consoles using Unreal** | ✅ **Valorant shipped on his rigging systems** (UE4, PC), confirmed 2026-08-01. Plus Overwatch (8 shipped characters), six EA titles, League of Legends | ✅ |
| **Proficiency in Unreal profiling tools** | Unreal Insights by name, plus RenderDoc and Nsight | ✅ |
| 3+ years as a TA in product companies | 20+ | ⚠️ **far over**, one sentence in the letter |

## Gaps

| Gap | Severity | Handling |
|---|---|---|
| **Lighting in cutscenes and locations** | 🔴 a stated responsibility, not held | Named in one plain paragraph in the letter and one sentence in the email. **Not claimed anywhere.** No bullet was written to cover it, per the selection-only rule |
| **Authoring hero materials** | 🔴 stated boundary in `source-profile/` | Same paragraph. Substance is claimed as it is recorded: pipeline-and-enablement level, never power-user |
| **Shader authorship as a credit** | 🟡 partial | HLSL/GLSL listed plainly as a language, per the name-it-and-stop rule. No bullet claims a shipped shader. Their requirement is an "or", and the other branch is answered |
| **Shipped UE5 title** | 🟡 open repo-wide | Valorant is UE4 and is stated as UE4. Whether Star Atlas shipped in Te's window is still the standing **[NEED]** in `technical_programming.md`. Their req says "using Unreal Engine" without a version, so this does not block |
| **Level mismatch** | ⚠️ structural | One sentence in the letter's close. No rate signalled |
| **Comp unknown** | ⚠️ open | Ask their band in the first reply. Never name a number first; the floor is private |

## Not claimed

Lighting as a discipline · hero material authoring · Substance as a power user · shipped shader
authorship · a shipped UE5 title · mobile-title release at scale (the Series prototypes are
mobile and HTML5 releases, not "large mobile projects", and are not stretched into that claim)

## Before anything goes out (Te-only)

- [ ] Decide on the send, given the middle-level pitch and the unpublished band
- [ ] Decide how far you want the corporate-structure questions resolved before engaging
- [ ] **Re-verify the posting** at send time; a studio careers page can drop a role with no notice
- [ ] **Export gate, when you call for it:** `grep -c "—"` must return 0 on both sendable files
      (currently 0/0), then resume plus cover letter, both .docx and .pdf
- [ ] Send [email.md](email.md) yourself with both PDFs attached. Telegram only as a later nudge,
      and only if you want it
