# Notes — Side (formerly PTW), Senior Technical Artist (CoDev)

**Status:** 🔄 **REBUILT from scratch 2026-08-23** after Te caught a fabricated claim
("shipped a custom Unreal C++ plug-in on Valorant, extending engine behaviour past stock
systems" — the real fact is the Maya↔Unreal environment tool, master line 116). Both documents
now contain **only master-verbatim bullets plus Te-stated facts**; the incident and the new
selection-only rule are recorded in `CLAUDE.md`, `01-resume-guide.md`, and memory.
Originally `drafted` 2026-08-21.
**Status 2026-08-24: `ready-to-submit`.** Digested, re-verified, skills table rebuilt to Te's
stated order, summary rebuilt to speak to the JD (Unreal open-world stack surfaced;
Phaser/Three.js/Unity compressed to "prototyping for mobile and HTML5"), and **re-exported on
Te's call the same day**: 4 files in `submitted/`, resume **2pp** + letter **1pp**,
content-verified both directions (1004/1004 and 358/358 words, 0 invented, 0 dropped), new
summary confirmed present in the export. ⛔ **NOT SENT.** A human submits, always.
**Location:** Fort Lauderdale, Florida 🇺🇸 — **Remote**
**Employment:** Full-time
**Comp:** *"Competitive salary"*, **no range published by Side**
**Posted:** 2026-08-19 (fresh)
**Apply:** Workable — https://apply.workable.com/sideinc/j/1E1E93F4AE/apply
**Source:** vault inbox drop, Hermes, 2026-08-20
**Tracker:** row 44

## ⭐ Why this is the strongest new lead in the 2026-08-20/21 batch

Of the nine postings processed across those two days, **this is the only one with no
work-authorization gate.** It is remote, US-based, full-time rather than contract, freshly
posted, and at a company with 20 studios across 14 countries.

Everything else in the batch died on eligibility (three Canada reqs, one Malaysia gate now
cleared), level (Konkan asks 1–2 years), language (Scopely Shanghai wants Mandarin), timezone
(Fool's Theory, ±2h of GMT+1), or money (StudioBAKKI offers profit share).

## Fit

| Their ask | Evidence | Verdict |
|---|---|---|
| **Open-world environment optimization on AAA** | Star Atlas: set quality and performance benchmarks for an entire **UE5 open-world** pipeline, across vehicles, environments, and outsourced production | 🟢 direct |
| LOD, materials, textures, shaders, **asset streaming**, real-time rendering | 🟢 **Upgraded 2026-08-22.** **World Partition** (UE5 streaming), **Nanite** (geometry/LOD), and **Chaos** (physics) all confirmed as production experience, plus DCC exporters built for skinned and Nanite assets. Their *"LOD, HLOD, and asset-streaming"* line is describing exactly these systems by generic name. Materials and shaders ✓ | 🟢 was 🟡 |
| **Profile CPU, GPU, memory**; find bottlenecks; drive fixes with Art and Engineering | RenderDoc, Nsight, Unreal Insights; whole-game profiling as routine work; ✅ **draw-call optimisation and long-running game-logic / per-tick profiling** (Te, 2026-08-22) | 🟢 |
| **Strong C++**, tools and pipelines in modern engines | The **Maya↔Unreal environment tool with its custom UE4 plug-in reading JSON** (master line 116); runtime rig in UE4; ✅ **writes C++ that creates and manipulates Blueprints** (Te, 2026-08-22). Python is still his first language. 🔴 **A prior version of this row claimed "shipped a custom C++ plug-in on Valorant", which Te flagged as fabricated on 2026-08-23** — the plug-in exists only as part of the environment tool | 🟢 |
| Bridge Art and Engineering | The description of his whole career; look-dev tool across four vendor studios; pathfinding work with engineers at Tencent | 🟢 |
| Content scalability solutions | **Unreal PCG procedural environment pipelines** at open-world scale | 🟢 |

## ✅ Gaps closed 2026-08-22

Te confirmed **World Partition, Nanite, Chaos, C++-driven Blueprints, and draw-call
profiling**, all previously missing from `source-profile/`. That closes the two soft spots this packet was originally written around:

- *"HLOD and streaming implementation not evidenced"* → **World Partition and Nanite are the
  named UE5 systems their requirement describes.** This was the single weakest line in the fit
  table and is now a strength
- *"C++ real but not his primary"* → still true that Python is first, but **C++ that authors
  and drives Blueprints** is a materially stronger claim than a standalone plug-in

**Only one gap remains** (below), and it is about background, not capability.

## ✅ The last gap reframed, not conceded (Te, 2026-08-22)

The letter used to apologise for coming up character-side rather than environment-art. **Te's
reframe replaced it:** *"you can just say facilitating content pipelines. Whether it's a
character or an environment, it's still an object going through the pipeline."*

**That is truer than the apology was.** Pipeline constraints are asset-agnostic: budget,
streaming behaviour, LOD, memory cost, and runtime behaviour are the same conversation whether
the object is a hero character or a rock. His expertise is the pipeline itself, and the pipeline
does not care what moves through it.

The paragraph **still states his character and animation depth plainly**, so nothing is hidden.
It just stops leading with a deficit, and it stops implying that environment work is a different
skill rather than the same skill pointed at a different asset. ⭐ **Reusable framing** for any
environment or world-building req where the craft history reads character-side.

**No gaps remain flagged on this packet.**

## ⚠️ NEW 2026-08-24: this req has a **second location — Montreal, Quebec 🇨🇦**

Re-verification via the Workable API today returned **Fort Lauderdale, Florida *and* Montreal,
Quebec, Canada** on the same req. The original capture (2026-08-20) recorded only Fort
Lauderdale, and neither the JD nor the fit table above knows about Montreal.

**This does not break the packet, and the "no work-authorization gate" thesis still holds:**
the req is `remote: true` with a US primary location, and Te is authorized to work in the US.
A US-based remote hire against the Florida location needs nothing he doesn't have.

**But it introduces a routing risk worth one question.** Side runs a Montreal studio, and
every other Canada req in this batch (rows 42 and 45) died on exactly this gate: Canadian
eligibility **plus** residence. If Side intends to hire this seat through the Canadian entity
and the Florida listing is the mirror rather than the primary, the same wall applies.

- ✅ Do **not** pre-concede anything. Apply against the US location, which is what the packet
  is built for
- ❓ **Ask in the first recruiter exchange, alongside comp:** is this seat hiring into the US
  entity, the Canadian one, or either? One sentence, asked early, costs nothing
- 📌 **Reusable:** a Workable req can carry multiple locations that the human-readable page
  renders as one. Re-verify location at send, not just `state: published`

## 💰 Comp: do not trust the number attached to the lead

The vault drop carried a **third-party estimate of US$130,000–170,000**. **Side does not state
this.** The official posting says only *"competitive salary."*

- Do not quote it, do not anchor on it, do not treat it as verified
- If a form has a salary box, the standing answer is **`Competitive`**
  ([application-answers.md](../../source-profile/application-answers.md))
- **Surface comp early in the first recruiter exchange.** If the estimate is right this clears
  the floor; if it is wrong there is no published band to fall back on

## Before sending

- [x] ~~Keep or cut the environment-background paragraph~~ ✅ **Reframed 2026-08-22** to content-pipeline framing, Te's wording
- [x] ~~Re-verify live~~ ✅ **Re-verified 2026-08-24** via the Workable API: `state: published`,
  `remote: true`, posted 2026-08-19, no salary published. ⚠️ **Location now reads Fort Lauderdale
  *and* Montreal, Quebec** — see the section above
- [ ] Workable does not require a pre-existing account; the apply URL is direct
- [x] ✅ **`cover-letter-paste.md` added 2026-08-24** for the form's optional cover-letter text
  box (~170 words, plain text, em-dash clean). Condensed from the full letter, no new claims.
  The full letter PDF still attaches as the document; the paste block fills the box.
  ⚠️ **The form also has a required English-proficiency question** (written + verbal, for
  international team communication). No standing answer in `application-answers.md` yet;
  Te answers it on the form (free-text or scale, per the field). Worth adding to standing
  answers, since a 20-studio/14-country services company won't be the last to ask
- [x] ~~Export gate~~ ✅ **Passed 2026-08-24.** Em-dash 0/0 on both sendable bodies; every resume
  bullet re-checked against `resume-master.md` and confirmed verbatim; ~1,020 resume words (2pp)
  and ~340 letter words (1pp). **Two open judgment calls for Te below**
- [x] ~~Export~~ ✅ **EXPORTED 2026-08-24 on Te's call.** All four files in `submitted/`:
  `Te Wilson - Resume - Side.docx/.pdf` (**2 pages**, `--size 9.8 --margin 0.5`) and
  `Te Wilson - Cover Letter - Side.docx/.pdf` (**1 page**, defaults 10.5/0.6).
  ✅ **Content verified both directions:** every 6-word window in each `.docx` traces to its
  source markdown (0 invented) **and** every 6-word window of source appears in the export
  (0 dropped); word counts match exactly, 991/991 and 358/358.
  ⚠️ The letter was first exported at the resume's 9.8/0.5 and **re-exported at letter defaults**
  so its typography matches every other letter he has sent.
  🔴 ~~SUPERSEDED same day: summary rebuilt after this export~~ ✅ **Re-exported on Te's call
  later the same day** with the JD-facing summary, then **once more after Te dropped Houdini
  from the summary** (it stays in the DCC skills row). Current `submitted/` files: resume 2pp
  (1003 words, `--size 9.8 --margin 0.5`), letter 1pp (defaults), both content-verified
  0 invented / 0 dropped, summary confirmed in the .docx
- [x] ~~Te's calls #1 and #2 on the skills rows~~ ✅ **Both answered by Te 2026-08-24, table
  rebuilt.** His order: *"Python slash Qt, comma, C++ tooling for Maya and Unreal. DCC experiences
  like Maya, Blender, Houdini. And then AI line."* Now promoted to house style in
  [01-resume-guide.md](../../01-resume-guide.md) § *Skills-row ORDER*, so it applies to every
  future variant, not just this packet:
  - **Languages / Tooling** leads with **Python/Qt**, then **C++ tooling for Maya and Unreal**
    (Maya API, custom Unreal plug-in development). ⭐ **The rule, in Te's words: *"it just reads in
    order of like strongest."*** Skills lists are ordered by actual proficiency, so Python precedes
    C++. ⛔ A C++-first reorder made to match the posting's *"strong C++"* line was reverted the
    same day: **a posting's emphasis never changes the ranking.** Describing the C++ accurately is
    what carries the requirement
  - **DCC** second, **AI / Generative** third. The AI row was **absent from this variant and is now
    restored** from the master, even though the req never mentions AI. It is a differentiator here,
    not a core claim
  - **Engines** now leads with the environment subset (**World Partition, Nanite, Chaos, PCG**) per
    the per-role guidance, with the character-facing items retained behind them for ATS surface.
    Nothing was cut, so no keyword coverage was lost
  - `Tools / UI` folded into `Languages / Tooling`; row count unchanged at 7
- [x] ~~US work authorization~~ ✅ **Confirmed 2026-08-22: authorized to work in the US, no sponsorship needed.** Recorded in `private-answers.md`. **No work-rights gate on this req**

## After sending

- [ ] Tracker row 44 → `sent` **only on Te's word**
- [ ] Ask about comp in the first exchange; nothing is published
