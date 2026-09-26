# Resume Guide — Playbook

> **This file is the *method*. Your actual resume content lives in
> [resume-master.md](resume-master.md); tailored variants live in
> [applications/](applications/).** Don't duplicate resume content here — it drifts.

## Objective
Maximize interview rate by producing a tailored, high-impact resume for each target
role, generated from `source-profile/` rather than written from scratch each time.

---

## The Generation Flow

```
source-profile/*.md   →   resume-master.md   →   applications/<job>/resume.md
   (facts, SSOT)          (full superset)          (tailored, trimmed)
```

- **`source-profile/`** holds every fact, unfiltered. Never trimmed for a job.
- **`resume-master.md`** is the complete resume — longer than 2 pages is fine.
  It's a menu, not a document you send.
- **`applications/<job>/resume.md`** is what you actually send: selected and reordered from the master for one specific posting.

**You never send `resume-master.md`.** It exists so tailoring is selection, not writing.

---

## Core Principles

- **Tailor every version.** Same resume to 40 companies is the #1 cause of silence.
- **Lead with outcome, not duty.** "Responsible for X" is invisible. "Cut X by 40%" isn't.
- **Quantify relentlessly.** Revenue, team size, users, dollars, percentages, time saved.
- **Aim for two readable pages.** Preserve distinct relevant master evidence first. Resolve layout at export; do not silently delete achievements or make type unreadable to force two pages.
- **Front-load.** Top third of page one decides whether the rest gets read.
- **Preserve depth.** Tailor through emphasis, ordering, and selection of relevant master evidence. Cut repetition and unrelated material before distinct achievements.

---

## Editorial structure (Te, 2026-09-19)

**Depth correction (Te, 2026-09-26):** Do not default to one or two bullets per employer when the master contains distinct relevant evidence. The CI Games draft was over-trimmed. Preserve meaningful craft, pipeline, shipped-work and team-support scope; select verbatim master bullets and cut repetition before distinct achievements. Keep the two-page target, with pagination verified at export.

### Master coverage is required (Te's repeated correction, September 26)

The master is the baseline for depth, not just a source of two highlights per employer. This rule supersedes earlier aggressive-trimming and page-limit instructions.

- Review every master experience section before tailoring. Preserve distinct relevant systems, tools, production scope, shipped work, and leadership evidence. A posting need not repeat a keyword for established craft and pipeline experience to matter.
- Do not impose a one- or two-bullet cap or a uniform bullet count per employer. Do not pad to a numeric minimum either: the amount of distinct evidence determines the length.
- For rigging and technical-animation roles, explicitly review Star Atlas character/vehicle pipelines, Maya/Blender/3ds Max rigging tools, modular rigging, DCC exporters, vehicle work and production-team support. Rigging, tool development and engine integration are separate evidence; one generic bullet does not replace them.
- Preserve both Riot roles and their systems, tools and team scope; review Tencent creature rigging and pipeline work, Bonfire integration, Microsoft deformation, Blizzard tooling/shipped work and EA craft. Leadership roles retain hands-on evidence; individual-contributor roles retain relevant mentoring and team support.
- Select achievement bullets verbatim from the master. Never invent a shorter replacement or fuse distinct accomplishments just to save space. Select only one of the Series prototype/end-to-end game alternatives.
- Before calling a draft ready, record a master-coverage review in packet notes: what was restored or retained, and why any otherwise relevant evidence was omitted. Check coverage, not only exact text matching.
- At export, adjust whitespace and compact skills first. Cut duplicate or unrelated content only with a recorded reason. If the supported relevant evidence still needs more than two readable pages, retain it and report the pagination; do not silently remove it.
- These rules apply to active drafts and future resumes. Applied/archived records remain frozen; explicit user holds and live interview records are not included in a bulk rewrite. Draft revisions make earlier exports stale; export remains a separately requested step.

Use a short professional introduction, chronological experience, compact skills, and
education. The introduction describes the person's experience and working scope; detailed
project examples and metrics belong under the relevant employer. Each achievement appears
once. Preserve distinct evidence and career progression before adding promotional framing.
A master summary can itself need editing: copying it is a consistency check, not a quality
check. Make editorial improvements in the master first, then select from it.

## The Bullet Formula

> **[Strong verb] + [what you did] + [scope/scale] + [quantified result]**

| Weak | Strong |
|---|---|
| Responsible for the payments team | Led 8 engineers rebuilding payments, cutting settlement time 4h → 12min |
| Worked on improving performance | Redesigned query layer, dropping p99 latency 40% and absorbing 10x traffic |
| Helped with hiring | Hired 11 engineers in 14 months; 100% still on team at 1 year |

**Verbs that work:** Led · Built · Shipped · Grew · Cut · Architected ·
Scaled · Launched · Maintained · Handled · Managed · Automated · Consolidated

**Verbs to avoid:** Helped · Assisted · Participated · Worked on · Responsible for ·
Involved in

> **⚠️ "Owned / owns / sole owner" is banned from Te's documents** — see the voice rule
> below. *(Generic resume advice loves "Owned"; Te's voice does not.)* "Supported" is
> fine for Te when it describes real scope — "supported an animation team of 6–8" — just
> not as a vague filler verb.

### When you don't have a number

You almost always do — you just haven't looked. Ask:
- How many people/teams/customers were affected?
- How long did it take before vs. after?
- What was the budget, contract value, or revenue touched?
- How many of the thing did you build/ship/handle?
- What percentage of something did it represent?

If genuinely unquantifiable, use scope instead: *"across 6 teams and 3 time zones."*

### Skills rows: name the thing, stop (Te, 2026-08-22)

**A skills row is a list, not an argument.** Te: *"we don't have to highlight or give an example
of every single thing, we can just say Chaos."*

- ✅ `Unreal Engine 5 (World Partition, Nanite, Chaos, PCG, Control Rig, MetaHuman)`
- ❌ `Chaos (physics system, used in production at Star Atlas)` — the example belongs in a
  bullet or an interview, not the row
- ❌ Parenthetical hedges like *(working knowledge)*, *(familiar)*, *(basic)* on individual
  items. If it is honest to list, list it plainly. If it is not, leave it off

**This is a separate question from honesty.** Genuine gaps still get named, but in the **notes
and the cover letter**, where there is room to say the real level and show the transfer. A
resume skills row that carries its own caveats reads as unsure rather than careful, and it
invites a screener to discount the whole row.

**Bullets keep the evidence.** The row says *Nanite*; the bullet says *built DCC exporters
handling skinned and Nanite assets for a UE5 open-world title*. Row for coverage, bullet for
proof.

**Generalized 2026-08-24 — honest but vague, boundaries stay off documents.** Te: *"For
things that I don't have a lot to show but I do have, and I can speak to — I don't think
it's important for us to always state what those boundaries are. We can just keep the
statements honest but vague."* Applies beyond skills rows, to summaries and cover letters:

- A bounded-but-real skill (GAS, AngelScript, Chaos, MotionBuilder, Substance) is **named
  plainly** — never inflated into a shipped/production claim, and never wrapped in a
  qualifier, caveat, or disclosure paragraph
- **The boundary itself lives in `source-profile/`** as the prepped interview answer
  (name the real level, then show the transfer). Documents carry the noun; Te carries
  the nuance into the screen
- Gap-disclosure paragraphs in letters are now **opt-in only** — written when Te asks for
  one (the Torn Banner comp paragraph was his call), never as a default. Honesty is in not
  overclaiming, not in volunteering the limits

### Skills-row ORDER, and how C++ gets framed (Te, 2026-08-24)

Te's stated order for the top of the Technical Skills table, in his words: *"Python slash Qt,
comma, C++ tooling for Maya and Unreal. DCC experiences like Maya, Blender, Houdini. And then
AI line."*

| # | Row | Content |
|---|---|---|
| 1 | **Languages / Tooling** | **Python/Qt** first, then **C++ tooling for Maya and Unreal** (Maya API, custom Unreal plug-in development), then the remaining languages and the tool/UI items |
| 2 | **DCC** | Maya, Blender, Houdini, MotionBuilder, and the 2D suites |
| 3 | **AI / Generative** | The master's AI row. ⭐ **Include it even on roles that never ask for AI** — it is a differentiator, not a core claim |
| 4+ | Engines, Performance, Pipeline, Technical Art | Role-relevant ordering below the fixed block; lead the Engines row with the [per-role subset](source-profile/technical_programming.md) |

### ⭐ The rule: skills lists read strongest-first (Te, 2026-08-24)

Te: *"It just reads in order of like strongest."* **A skills list is ordered by his actual
proficiency, highest to lowest.** That is the whole rule, and it governs every list in the
table, not just the languages one.

So **Python comes before C++** because Python is the stronger language. Not because of a
framing principle or an honesty rule, just the order.

**⛔ Never reorder a list to match a posting's emphasis.** Tried on the Side packet 2026-08-24
(C++ moved to first position because the req demanded "strong C++"), reversed by Te the same
day. A posting's priorities do not change how good he is at something. Selection and cuts are
tailoring; **ranking is a fact and stays put.**

*"C++ tooling for Maya and Unreal"* is the right **description** of the C++ (Maya API, the
custom Unreal plug-in), and it is what carries a C++ requirement. Describing the skill
accurately is always available; promoting it above a stronger one is not.

### Te's bullet cadence — the house style (settled 2026-08-02)

Te reviewed a generated resume against his own original CV and the verdict, agreed on
both sides, became the standing style. **His cadence + the metrics:**

> **One system per line · verb-first · metric attached · no rationale appendage.**

- **One system per line.** For technical art the systems *are* the resume — a hiring
  manager scans an inventory of systems in seconds. Never merge two systems into one
  bullet to save space; cut something else instead.
- **No rationale appendages.** Clauses like *"— letting a small team punch above its
  weight"* or *"— art and code solving one problem together"* explain what a technical
  reader already sees. They read as padding. Difficulty is self-evident to the audience.
- **Select relevant master bullets; do not rewrite them to mirror JD keywords.**
  Improve unclear wording in the master first, using source facts and Te's voice.
- **The metric rides the bullet** after a comma, as a participial clause:
  *"Built a prompt-driven Avatar Creator running in Maya, Blender, and HTML, cutting avatar
  creation from over a week to about 5 minutes."*
- **Never an em dash** (Te, 2026-08-16: *"stop adding —, those should never exist"*). This
  replaced the original em-dash form of the rule above. Where a comma reads clumsy, use a
  colon, parentheses, or a second sentence. En dashes in ranges stay: `2024 – 2026`,
  `8–12 person team`. The check is `grep -c "—"` on the packet, which must return 0 before
  export.

**Why this is the rule:** Te's original one-line-per-system style beat the generated
"compound bullet + selling clause" style on scannability, and the generated style beat
his on evidence. The hybrid keeps both. When regenerating any variant, write in this
cadence — do not revert to compound bullets.

### The voice rule — collaborative, never possessive (Te, 2026-08-02)

> *"We never own things... I don't want to be this 'I own everything' type of attitude."*

**Banned:** owned · owns · own all · sole owner · owning — and any phrasing whose
attitude is *possession* rather than *contribution*.

**Te's palette** (from his own original CV): **built · maintained · handled · managed ·
supported · worked with · partnered with · fostered · facilitated** — a core part of the
team, not the team's landlord.

**Scope facts survive; the attitude goes.** "Sole rigging technical artist supporting a
team of 6–8" stays — that's a factual role description with a collaborative verb.
"Owned all monster rigging" becomes "handled all monster rigging" (his original words).
"Sole owner across three disciplines" becomes "as the sole technical artist supporting
three disciplines." Prefer "developed and managed" over bare "maintained" for tools Te
actually built — "maintained" undersells authorship (Te, 2026-08-02). The impressive scope is untouched; the possessive framing is not.

**History note:** a 2026-08-02 audit found 75 ownership-language instances across the
generated documents — *none of which came from Te's original CV*, which consistently used
the collaborative palette. The generation process injected them. When writing new
variants, default to his verbs, not resume-cliché verbs.

---

## Tailoring Procedure

Run this for every application. It takes about 15 minutes and is the highest-ROI
step in the whole process.

> **⛔ The prime rule (Te, 2026-08-23): bullets are SELECTED from `resume-master.md`,
> never written for the posting.** Matching the posting governs the opening title and
> selection of relevant material — **it never licenses authoring a new bullet to answer a JD
> line.** That is the fabrication mechanism, and it produced a made-up "shipped a custom C++
> plug-in on Valorant" claim across three packets before Te caught it. A requirement no
> master bullet answers is a gap: name it in the cover letter or notes, or add a new bullet
> **to the master first** from `source-profile/` facts and select it from there. If a variant
> contains a sentence that exists nowhere in the master, that sentence is the bug.

1. **Save the JD** to `applications/<job>/job-description.md` — verbatim, with URL and date.
2. **Extract their top 8 keywords** — the nouns and skills repeated in the posting,
   especially in "requirements."
3. **Copy the summary** or a track opening from the master's Summary block (A, B, or D). Only the leading title may change.
   **The self-description level MUST match the posting's title** (Te, 2026-08-23: *"if the job
   application is senior technical artist then the summary should say senior technical artist,
   not principal technical artist. The verbiage should match."*): a Senior req opens "Senior
   technical artist…", a Principal req "Principal technical artist…", a plain TA req
   "Technical artist…". A summary pitched above the posting reads as expensive and
   flight-risky; below it, as underqualified. Historical job titles in the Experience section
   stay as they were, only the self-description adapts.
   **⛔ The summary is COPIED from the master, never composed (Te, 2026-09-19).** Te, on the
   rigging cluster resume: *"the summary needs to match the master resume more closely. This
   is not the way we should be writing things."* The summary in a variant is **the master's
   Summary paragraph, or one of its track openings, verbatim**. The only permitted edit is the
   leading self-description, changed to match the posting's level and title per the rule
   above. **No sentence is written for the posting, no JD nouns are surfaced, nothing is
   assembled from skills rows or bullets.** The composed summaries written between 2026-08-24
   and 2026-09-18 (Side, ArenaNet, Mundfish, NetEase Lead Animation TA, 2K, Tencent Technical
   Animation Expert) are the failure mode: six-line keyword paragraphs in fragment sentences
   that repeat the bullets below them.
   *(Retired by the rule above: the 2026-08-24 "surface the JD's system nouns" and "compress
   engines to platform terms" guidance. It licensed assembly, and assembly became
   composition. If the master's summary reads wrong for a whole class of postings, the fix is
   a new track opening in the master, made with Te, and then copied.)*
4. **Select the bullets** — verbatim from the master. Reorder so the most relevant sits
   first under each role.
5. **Cut anything irrelevant** to this posting. Yes, even good material — **except the
   most recent role: Series Entertainment keeps its FULL master bullet set in every
   variant** (Te, 2026-08-23: *"Why did you drop the games that I made? …I want all the
   good points from Series Entertainment in the resume."*). The current role is what a
   recruiter reads first and hardest; thinning it for "relevance" reads as a thin recent
   role, not a focused resume. Cuts come from the older roles and the optional sections.
6. **Select skills** from the master. Keep Languages / Tooling, DCC, and AI / Generative
   as the first three rows, per Te's stated order. Shorten by omission; preserve proficiency
   order within lists and use the established C++ tooling description.
7. **Check the structure.** Use a short introduction, chronological Experience, compact
   Technical Skills, and Education. Each achievement appears once. Preserve meaningful
   promotions and dates. Do not add a highlights section that repeats Experience.
8. **Check length and layout.** Cut repetition before distinct evidence. At export, keep
   headings with their entries and make roles and section headings visually distinct.
   Fix pagination through layout settings, never by adding a bullet as a spacer.
9. **Log it** in the tracker below and in [03-jobs-guide.md](03-jobs-guide.md).

---

## ATS Rules

Most applications are parsed by software before a human sees them.

**Do:**
- Standard section headers: `Experience`, `Education`, `Skills`
- Single column, simple layout
- Standard fonts, black text
- Dates as `MM/YYYY` or `Month YYYY`, consistently
- Submit `.docx` or `.pdf` — whichever they ask for
- Spell out and abbreviate on first use: `Search Engine Optimization (SEO)`

**Don't:**
- Tables, text boxes, columns, or headers/footers for critical info
- Icons, graphics, logos, photos
- Skills in a graphic "proficiency bar"
- Creative section names ("My Journey," "What I Bring")
- Text embedded in images
- White-text keyword stuffing — modern parsers flag it and it reads as fraud

---

## What to Include vs. Cut

| Include | Cut |
|---|---|
| Last 10–15 years in depth | Jobs older than ~15 years (or one line each) |
| Quantified achievements | Job duties copied from a description |
| Relevant side projects | Unrelated hobbies |
| Degrees | High school (once you have a degree) |
| Active credentials | "References available upon request" |
| Tech you'd be comfortable interviewing on | Every tool you've ever opened |
| Promotions (show as separate lines) | Objective statements |
| Employment gaps, addressed briefly | Photo, age, marital status, full address |

**City + state only** for contact info — never a street address.

---

## Length by Experience

| Experience | Pages |
|---|---|
| 0–3 years | 1 |
| 3–10 years | 1–2 |
| 10+ years | 2 |
| Academic CV / federal | Different rules entirely — this guide doesn't apply |

---

## Pre-Send Checklist

- [ ] Tailored to this specific posting (not the master)
- [ ] Relevant skills and evidence are selected without adding keyword filler
- [ ] Bullets describe a clear contribution, with a result or scope where supported
- [ ] Metrics are retained where useful; no quota forces extra claims or clutter
- [ ] No typos — read it backwards, bottom to top
- [ ] Consistent tense (past for old roles, present for current)
- [ ] Consistent date and punctuation formatting
- [ ] Filename: `Firstname Lastname - Resume - Company.pdf`
- [ ] Exported to the format they requested
- [ ] Opened the export and looked at it before attaching
- [ ] Nothing claimed that isn't true in `source-profile/`

---

## Resume Versions Tracker

| Version | Target Role / Company | Date | Location | Status | Notes |
|---|---|---|---|---|---|
| Senior Technical Animator | CI Games freelance (8413283); probable Jobgether repost | 2026-09-26 | [Resume](applications/2026-09-21-ci-games-senior-technical-animator-freelance/resume.md) | Resume revised; exports stale; location eligibility hold | 35 exact master bullets after the broader depth review; Star Atlas pipelines and cross-DCC rigging tools restored. |
| Senior Technical Artist | Snail Games USA, UE5 (1055366) | 2026-09-26 | [Resume](applications/2026-09-26-snail-games-senior-technical-artist-ue5/resume.md) | Drafted; location decision pending | Broad Unreal pipelines, PCG, character/environment integration and profiling. |
| Lead Technical Artist | Virtuos, Ho Chi Minh City (1955) | 2026-09-26 | [Resume](applications/2026-09-26-virtuos-lead-technical-artist-hcmc/resume.md) | Resume revised; exports stale; not submitted | Revised: Series pipeline/AI guidance, 3D direction and end-to-end games; Riot management/repository; Star Atlas character/vehicle pipelines, cross-DCC rigging tools, up to 30 artists and map leadership. New facts promoted to master first. Approved on-site exception. |
| Technical art / pipeline | Amazon FAR Simulation | 2026-09-20 | [Resume](interviews/2026-09-20-amazon-far-simulation-synthetic-data/resume.md) | Active interview process (Te, 2026-09-26); exported PDF/DOCX 2026-09-20 | 27 master-selected bullets; game content pipelines across characters, environments, animation, weapons and vehicles |
| Technical art / pipeline | EA SPORTS Character Rigging | 2026-09-20 | [Resume](applications/2026-09-20-ea-sports-character-rigging-technology/resume.md) | Drafted, not exported or sent | Rigging, deformation, shared tooling |
| Technical art / pipeline | Side Technical Animator Talent Pool | 2026-09-20 | [Resume](applications/2026-09-20-side-technical-animator-talent-pool-mea/resume.md) | Drafted, not exported or sent | Future talent pool; animation and engine integration |
| Technical Animation Expert — animation systems, rigging & DCC-to-runtime | Tencent IEG — 技术动画专家, Shenzhen (post `2071866597051641856`) | 2026-09-18 | [applications/2026-09-18-tencent-technical-animation-expert-shenzhen/](applications/2026-09-18-tencent-technical-animation-expert-shenzhen/resume.md) | Drafted + **exported 2026-09-18** (2 pp at 9.8 / 0.5) | ★ **Animation-systems IC variant**, split from the 2026-08-17 lead cluster. Summary opens "Technical animation expert" per the level-match rule. Riot Principal opens on the pre-Control-Rig runtime rig, then the Valorant systems, then the Maya ↔ Unreal environment tool for their engine-integration line. Tencent keeps all four bullets (internal-return signal). Engines row leads the animation subset; Performance row kept for their optimization lines; Leadership row cut. **21/21 bullets master-verbatim** (video editing tool bullet left with the master 2026-09-18; ⚠️ export predates that and is stale); first export ran 3 pages at 1085 words, so Bonfire, the Star Atlas direction line, the Blizzard daily toolset, and EA's six-title line were cut. State-machine architecture, Motion Matching, and procedural animation are named gaps, claimed nowhere. |
| Senior Technical Artist — character rigging | 2K / Visual Concepts — Senior Artist, Technical (Rigger), NBA 2K, Novato CA (req `R_118611`, temporary, hourly) | 2026-09-18 | [applications/2026-09-18-2k-visual-concepts-senior-technical-artist-rigger/](applications/2026-09-18-2k-visual-concepts-senior-technical-artist-rigger/resume.md) | Drafted + **exported 2026-09-18** (2 pp at 9.8 / 0.5). Te ruled the temp hourly seat in scope the same day | ★★ **Purest rigging-craft variant on file.** Summary opens "Senior technical artist" per the level-match rule and assembles the master's rigging-systems sentence with the Technical Art row. Riot Principal opens on the **joint-based FACS tool** (their FACS line), then the Valorant rigging systems, sole-rigger support, cinematics, and the runtime rig. Microsoft kept only the RBF clothing bullet; EA keeps Dante's Inferno tools, Godfather II, and the six-title line. **UCap cut on Te's 2026-09-18 correction (he worked with it, did not build it), and the master bullet was rewritten the same day.** Technical Art is the first role row in the skills table; Engines leads with the character subset. **29/29 bullets master-verbatim**; the first export ran 3 pages at 1061 words, so vendor management and the Blizzard daily-toolset line were cut, then three one-line bullets were restored to move an orphaned heading off the foot of page 1. ngSkinTools, PyMel by name, and jiggle joints are unrecorded and claimed nowhere. |
| Technical Artist — tools, pipelines & artist support | ArenaNet — Technical Artist (Contract), remote/Bellevue WA | 2026-09-11 | [applications/2026-09-11-arenanet-technical-artist-contract/](applications/2026-09-11-arenanet-technical-artist-contract/resume.md) | Drafted 🔴 **blocked: below-floor decision ($42.26–$61.28/hr)** ⏰ closes 2026-09-14 10am PT | ★★ Tooling-and-artist-support forward. Riot LoL cut to the Maya toolset + the **60+ artist code repository** (their "code libraries for other technical artists" line); Riot Principal opens on the **Maya ↔ Unreal environment tool**; PCG and Houdini cover both stated pluses. Management-heavy bullets cut deliberately for an IC contract seat. **28/28 bullets master-verbatim.** UMG, Sequencer, and retargeting are named gaps and are claimed nowhere. |
| Technical Artist — Unreal performance & pipelines | Mundfish — Technical Artist, remote | 2026-09-11 | [applications/2026-09-11-mundfish-technical-artist/](applications/2026-09-11-mundfish-technical-artist/resume.md) | Drafted 🟡 comp unpublished, req tagged `#middle` | ★ **First performance-first variant.** Star Atlas leads with pipeline-wide benchmarks, then PCG and Nanite exporters; Tencent leads with the Unreal performance standards; Engines row leads World Partition/Nanite/Chaos/PCG with Performance directly under it. **26/26 bullets master-verbatim.** Lighting and hero-material authoring are named gaps; HLSL/GLSL listed plainly as a language, no shader credit claimed. |
| Senior 3D Visualization & Animation TA | Sony Corporation of America — Culver City (JR-118922) | 2026-08-24 | [applications/2026-08-24-sony-senior-3d-visualization-animation-technical-artist/](applications/2026-08-24-sony-senior-3d-visualization-animation-technical-artist/resume.md) | Drafted 🟡 **ranked low: $140–155k, one-year fixed term** | ★ Facial-and-capture forward. **First variant to carry the joint-based FACS facial tool**, promoted into the master during this intake to answer their blendshape requirement. UCap kept as a full EA bullet and echoed in the summary, since the job is 3D/4D capture of people. **Additional Experience retained on a 2-page build**, unusually, to carry the *One Night With the King* film credit against their photo-real-CG-in-film line. 27/27 bullets master-verbatim. Hair sim, volumetric capture, and 3D human modeling are gaps and are not claimed. |
| Open application — small UE console studio | Section 9 Interactive — Malmö | 2026-08-12 | [applications/2026-08-12-section9-interactive-open-application/](applications/2026-08-12-section9-interactive-open-application/resume.md) | Drafted | Small-team multiplier + Unreal depth lead the summary; Star Atlas reordered UE5-first. No posted JD — tailored against verified company facts (End of Abyss ships 2026-10-01). |
| Senior Tech Artist — Unity demos & pipelines | Unity Technologies — Montreal / Brighton / Copenhagen (JOBREQ-2616167) | 2026-08-10 | [applications/2026-08-10-unity-senior-tech-artist-montreal/](applications/2026-08-10-unity-senior-tech-artist-montreal/resume.md) | Drafted | ★★ Unity-forward: Bonfire's DCC→Unity pipeline and the five prototypes promoted; node-based automation and cross-engine work lead. AI depth carried as a differentiator, not a sidebar. |
| Rigger / Character TA — Maya, Python, Unreal | 1 OAK Thailand / Chakrawiu — Bangkok | 2026-08-10 | [applications/2026-08-10-chakrawiu-1oak-thailand-rigger/](applications/2026-08-10-chakrawiu-1oak-thailand-rigger/resume.md) | Drafted | ★ Pure rigging craft + engine integration. Creature/monster work and DCC exporters lead; profiling block added for the console-performance requirement. |
| Rigger — rigging, skinning & dynamics | Asobo Studio — Bordeaux | 2026-08-10 | [applications/2026-08-10-asobo-studio-rigger-bordeaux/](applications/2026-08-10-asobo-studio-rigger-bordeaux/resume.md) | Drafted 🔴 **blocked: below-floor decision** | Dynamics-forward (cloth, RBF garments) with MotionBuilder surfaced. 3ds Max is a named gap. |
| Sr Technical Artist, Tools & Pipeline | Riot Games — Sydney (REQ-0010078/0009985) | 2026-07-31 | [applications/archive/2026-07-31-riot-games-senior-technical-artist-tools-pipeline-sydney/](applications/archive/2026-07-31-riot-games-senior-technical-artist-tools-pipeline-sydney/resume.md) | **Archived — closed 2026-08-13** (not accepting per Te's apply attempt; packet current, reusable if intake reopens) | ★ Best requirement match on file. Senior IC. Tools/pipeline forward, AI-workflows paragraph. |
| Sr/Lead Technical Animator | Black Shamrock (Virtuos) — Dublin | 2026-07-31 | [applications/2026-07-31-black-shamrock-virtuos-ai-technical-animator/](applications/2026-07-31-black-shamrock-virtuos-ai-technical-animator/resume.md) | Drafted | Rigging craft + ML in one résumé. Tencent pathfinding is the lead. |
| Senior Rigging Artist | Skydance Animation — Madrid | 2026-07-31 | [applications/2026-07-31-skydance-animation-senior-rigging-artist/](applications/2026-07-31-skydance-animation-senior-rigging-artist/resume.md) | Drafted | Feature-animation framing: crowds/Massive, cinematic rigging, film credits surfaced. |
| Technical Artist | Playdead — Copenhagen | 2026-07-31 | [applications/2026-07-31-playdead-experienced-technical-artist/](applications/2026-07-31-playdead-experienced-technical-artist/resume.md) | Drafted | Pipeline + art↔eng bridge forward; env-simulation gap disclosed in letter. |
| Technical Artist | UserWise — Spain (100% remote) | 2026-07-31 | [applications/2026-07-31-userwise-technical-artist/](applications/2026-07-31-userwise-technical-artist/resume.md) | Drafted | Unity/mobile/export-pipeline framing. Lowest priority — VFX gap. |
| Sr Manager, Tech Art Direction | Riot Games — LoL (Singapore) | 2026-07-30 | [applications/archive/2026-07-30-riot-games-senior-manager-tech-art-direction-lol/](applications/archive/2026-07-30-riot-games-senior-manager-tech-art-direction-lol/resume.md) | **Archived — posting dead** | REQ-0009514 removed from Riot's board (verified 2026-08-13). Never sent; packet retained. |
| Manager, Tech Art | Riot Games — R&D (Singapore) | 2026-07-30 | *folder removed by Te 2026-08-12* | **Archived** | Withdrawn by Te. Sibling req now exists in Sydney (job/8001082) if the track reopens. |
| Principal Character TA | 31st Union | 2026-07-30 (regen) | *folder removed 2026-07-31* | **Archived** | Posting closed. Regenerated variant existed briefly; not retained. |
| Senior Rigger | Arkane Lyon | 2026-07-30 (regen) | *folder removed 2026-07-31* | **Archived** | Posting closed. |
| Lead Rigger | Escape Velocity | 2026-07-30 (regen) | [applications/applied/2026-06-19-escape-velocity-lead-rigger/](applications/applied/2026-06-19-escape-velocity-lead-rigger/resume.md) | Regenerated | Leadership promoted above craft. |
| Rigging Artist | AGBO | 2026-07-30 (regen) | *folder removed 2026-07-31* | **Archived** | Posting closed. The film×games framing is worth reusing — see the Skydance variant, which carries it forward. |
| AI Workflow Developer | *(company unknown)* | 2026-07-30 (regen) | [applications/applied/2026-06-21-ai-technical-designer/](applications/applied/2026-06-21-ai-technical-designer/resume.md) | Regenerated | Non-games AI track. LoRA/PyTorch depth added. |

**Note on the regenerated variants:** the five 2026-06 applications were rebuilt from
`source-profile/` on 2026-07-30, not edited. The documents actually submitted at the time
are preserved unchanged in each folder's `submitted/`.

---

## Common Failure Modes

| Symptom | Likely Cause | Fix |
|---|---|---|
| Lots of applications, no responses | Untailored resume, or targeting wrong level | Tailor per role; check level fit |
| Recruiter screens but no technical rounds | Resume oversells relative to depth | Align claims to what you can defend |
| Good conversations, no offers | Interview prep, not resume | See [08-interview-guide.md](08-interview-guide.md) |
| Only hearing from low-comp roles | Positioning too junior | Lead with scope and leadership signals |

---

## Next Steps
1. Complete `source-profile/` — everything downstream depends on it
2. Build `resume-master.md` as the full superset
3. Tailor a variant per application into `applications/`

## September 26 master-depth audit

[Coverage review](resumes/reviews/2026-09-26-master-depth.md): 30 active resumes reviewed; 29 expanded with exact master selections. Steamroller grew from 16 to 33 bullets, including six Star Atlas rigging/pipeline/production bullets. No prior achievements removed. Existing exports are stale after these Markdown revisions; layout must be checked at the next requested export.
