
# Signature Technical Systems

The systems worth discussing in depth — in interviews, in the portfolio, and as resume
anchors. Each is owned by an experience file; this is the index plus the technical detail
that doesn't fit on a resume bullet.

---

## 1. Prompt-Driven Avatar Creator — Series Entertainment (2024–Present)

**Purpose:** Generate avatars from natural-language prompts, running inside Maya,
Blender, *and* HTML.

**Why it's the flagship:** One system targeting three fundamentally different runtimes —
two DCC applications with incompatible Python environments and scene graphs, plus a
browser. That's an architecture problem, not just a tools problem.

**The number:** avatar creation went from **over a week to roughly 5 minutes.**
This is the single strongest metric in Te's entire body of material.

**Reach:** serves **all game teams** at the studio, and was **designed as a
community-facing tool** — built for end users, not only internal artists.

**Model stack:** Stable Diffusion · Flux · Gemini image ("Nano Banana") ·
Tripo · Meshy.ai · Hunyuan3D. Image generation *and* three separate mesh-generation
models — evidence of real comparative model evaluation, not single-vendor dependence.

**Current state (corrected 2026-08-02):** the **local version works**. The hosted web
version is limited because the **API keys are expired** — a funding choice, not a
technical failure; Te isn't spending on keys right now. **A GitHub repo and a URL page
exist** — **[NEED: both links]**. Te feels it "needs work"; that's his bar, not a
blocker — a screen recording of the working local version is fully unblocked and is
the recommended portfolio move.

**[NEED — architecture, for interviews:]**
- Shared core with per-host adapters? Service + thin clients?
- How is DCC ↔ web parity handled — same output, or different fidelity per target?
- Total volume generated to date (Te says unknown).

→ [experience_01.md](experience_01.md)

---

## 2. RBF-Driven Auto-Fit Clothing System — Microsoft Xbox Avatars (2017–2019)

**Purpose:** Automatically fit garments across all 14 Xbox Avatar body proportions.

**Why it matters:** A classic hard deformation problem — garments that read correctly on
14 wildly different body shapes without per-proportion manual authoring. Solved once,
applied at platform scale.

**Coverage:** every garment. **What it replaced:** the manual per-proportion fitting that
was the art team's single biggest bottleneck and top complaint.
**Garment count and user reach: unknown — do not estimate.** See
[experience_05.md](experience_05.md) for the exact defensible phrasing.

→ [experience_05.md](experience_05.md)

---

## 3. League of Legends Rigging & Animation Toolset — Riot Games (2012–2017)

**Purpose:** The original Maya rigging/animation toolset for the LoL champion pipeline.

**Why it matters:** Foundational infrastructure for one of the highest-volume character
pipelines in the industry — LoL has shipped hundreds of champions and thousands of skins.

**The anchor:** **Darius — champion #87 — was the first champion built in the new system.
Every champion released since has shipped through those tools.** Te believes it is still
the foundation today, with the caveat that later TAs could have replaced parts.

**✅ Scope question resolved 2026-08-11.** The thing that was studio-wide is the **central
tools repo platform**, not the rigging system itself. Te's fuller account: a dedicated
Perforce server held all of Riot's DCC and art tools; **every team pulled down the core and
added per-team override functions** — shared core, local override. Te **helped manage the
repo and was one of three main contributors.**

**The two safe claims, kept separate:**
1. **Rigging toolset** — LoL-scoped: *"designed and wrote the base modular rigging system —
   Darius, champion #87, first through it; every champion since has shipped on it."*
2. **Tools platform** — studio-wide: *"the central tech art repo shared across Riot's teams —
   core plus per-team overrides — I helped manage it, one of three main contributors."*

Never merge them into "all teams used my rigging system" — that version is unconfirmed and
checkable by anyone who was there.

→ [experience_06.md](experience_06.md)

---

## 4. Valorant Character & Weapon Rigging Systems — Riot Games (2012–2017)

**Purpose:** Rigging systems and toolset for **all agents and all weapons** through
pre-production into production, as the **sole rigging TA** supporting a team of 6–8.

**These systems survived to launch** — Valorant shipped on this foundation.

→ [experience_06.md](experience_06.md)

---

## 4b. Runtime Weapon & Character Rig, Unreal 4 — Riot Games / *Valorant*

**Purpose:** A **runtime** rig driving parameters for the character and weapons —
**recoil, lean, and most first-person actions.**

**Why it matters:** Te built this **before Control Rig existed**, in Unreal 4. There was
no engine-provided equivalent; he wrote the system. For a first-person shooter, weapon
feel *is* the game, so this is gameplay-adjacent runtime technical art rather than
offline DCC rigging — a rarer and more valuable claim than "rigged characters in Maya,"
and directly relevant to any FPS, Unreal, or runtime-rigging posting.

**Implementation (detail captured 2026-08-11, via the Hermes prep session):**
- **The problem it solved was workflow ownership, not performance:** designers were
  dependent on animators for every recoil-pattern iteration — often daily changes through
  a serial handoff that context-switched animation and still left design with a slow loop.
- Built **entirely in Unreal with Blueprints**. A **curve described recoil through a 2D
  X/Y space** (left/right, up/down); as it evaluated, its output **drove a joint
  orientation / aim vector**. A **global parameter carried the values into the Animation
  Blueprint's AnimGraph**, where the result was **applied additively over the current pose**.
- Recoil and weapon-lean controls lived **in-engine**, so design tuned and evaluated
  without leaving Unreal. **Recommended early workflow used no authored recoil animation
  at all** — once design settled a pattern, animators authored a matching polish pass.
- **Result: it stayed in production and became the team's primary way of building gun
  recoil patterns.**
- **Today he'd build it on Control Rig** — say so unprompted; it shows currency. His modern
  redesign (articulated 2026-08-11): the UE4 original was *a series of hierarchical
  transforms laid out to derive the effect*; in UE5 the curve drives the **weapon's Control
  Rig, and the weapon drives the arms through IK** — weapon-first, arms follow. Control Rig
  also buys what the original couldn't do cheaply: toggling the layer on/off and directly
  manipulating the arms when needed.
- **Honest boundary — do not speculate past it:** Te does *not* know whether Valorant
  engineering consumed the same curve for authoritative shot/raycast direction or kept
  ballistics separate from the visual rig. Cosmetic first-person recoil can stay
  client-side; the authoritative firing path is engineering's. State what he built,
  recommend the separation as the architecture he'd investigate today.

→ [experience_06.md](experience_06.md)

---

## 4c. Asynchronous Maya ↔ Unreal 4 Environment Tool — Riot Games / *Valorant*

**Purpose:** Bidirectional, round-trip-safe object placement between Maya and Unreal 4.
Built on **Maya's scene assembly** with a **custom Unreal 4 plug-in reading JSON**.
Modify in Maya → update in Unreal; modify in Unreal → update back in Maya.

**How it actually worked (mechanism detail added 2026-08-11, Te's own account):**
Te **designed and built the first iteration**. The workflow: the **world builder modeled
everything in Maya**; **each pillar, each crate was then tracked and managed as an individual
object** — per-object identity, not scene-level export. In Unreal, the plug-in **rebuilt and
assembled the scene from those tracked objects**. From there either side could edit — move
any object or stack in Maya *or* in Unreal, save out, and **sync into the other app**.

*Interview value: "each object tracked individually" is the architectural decision the whole
tool hangs on — it's what makes per-object diffing and round-trip-safe sync possible instead
of last-write-wins scene stomping. Lead with that decision when asked how it worked.
"First iteration" is also the honest scope: he designed and built v1, not every version since.*

**Scale:** **essentially every object placement in the environment** — every column,
every box — went through this tool.

**Why it matters — two separate signals:**
1. **It is environment/world-building pipeline work**, which widens Te's demonstrated
   range well beyond character and rigging. Directly relevant to environment-art,
   world-tools, and level-pipeline postings, which the CV previously gave no evidence for.
2. **It is cross-application asynchronous data sync with a custom engine plug-in** — a
   tools-*engineering* claim, not an artist-tooling claim. Bidirectional sync without
   clobbering either side is a genuinely hard problem and worth being asked about.

→ [experience_06.md](experience_06.md)

---

## 5. UCap 80-Joint Facial System — Electronic Arts (2005–2010)

> ⚠️ **Corrected 2026-09-18 (Te): he worked with UCap; he did not build it.** *"It's an
> invention from another person."* This entry is kept as the historical record and as
> conversation context, but **it is no longer a project claim** and does not feed any
> document. Attribution of the 80 joints, the data-transfer pipeline, and the 10-character
> count is open: see [experience_08.md](experience_08.md) § UCap correction.

**Purpose:** Performance-capture facial system with 80 joints plus a data-transfer
pipeline into in-game characters, for *Tiger Woods PGA Tour*.

**Why it matters:** Advanced facial capture work for its era, and a full
capture → in-game data pipeline rather than just a rig. **10 characters/golfers** ran
through it. Built **with engineering**, not solo.

**The lineage:** "UCap" (Universal Capture) originated at **ESC Entertainment** on
*The Matrix* sequels, and came into EA with people from that team. Te worked on the
game-side implementation alongside them. For any facial / performance-capture /
digital-human role this is a checkable pedigree very few candidates have —
see [experience_08.md](experience_08.md).

→ [experience_08.md](experience_08.md)

---

## 6. Unreal Look-Dev Review Tool — Star Atlas (2022–2024)

**Purpose:** Daily asset approval tooling inside Unreal.

**Why it matters:** Production throughput tooling — the unglamorous kind that directors
value because it removes a daily bottleneck across an outsourced pipeline.

**Do not claim a throughput number.** Te: *"it was more about setting standards than
speed."* The value was a **consistent quality bar enforced across 4 outsourced studios**.

→ [experience_02.md](experience_02.md)

---

## 7. Vehicle Rigging Pipeline — Star Atlas (2022–2024)

**Purpose:** Vehicle rigging tools spanning DCC and Unreal for all vehicle assets.

→ [experience_02.md](experience_02.md)

---

## 8. HTML5 / Mobile Game Prototypes (×5) — Series Entertainment (2024–Present)

**Purpose:** Five prototypes in Three.js, Phaser, and Unity (3 shipped), plus custom
pixel-art tooling.

**Why it matters:** Demonstrates you ship *games*, not only tools — relevant for hybrid
technical-artist/developer roles.

**Yes — they are public and playable** (Te, 2026-08-01). **[NEED: the actual links.]**
This is a small ask with an outsized payoff: a playable link in a cover letter or on
LinkedIn is worth more than any additional resume bullet, because it is the one claim a
reader can verify in ten seconds without taking Te's word for anything.

→ [experience_01.md](experience_01.md)

---

## 8b. Current Modular Rigging Toolset — personal, present-day (surfaced 2026-08-11)

In mock-interview practice Te described his **current** rig architecture, distinct from the
historical systems: **the atomic unit is a control component**; components compose upward —
a foot component is a series of control components (grab-and-manipulate handles, or exposed
as sliders), a leg component builds the foot component, and so on — with **a library of
modular functions wrapped in** (constraints, set-driven keys, additive setups). Composition
all the way down, bespoke nowhere.

**[NEED]** Where does this live — the mGear lineage, a personal repo, Series Entertainment work? Is any
of it public/linkable? It came up as "my current designs and toolset," which implies it
exists as artifacts, not just philosophy.

## 9. mGear 3.0 — Open-Source Contributor

**What:** Contributed to the **mGear 3.0 development team**, helping extend the framework
— originally more film-focused — toward **game-development workflows**.

**Why this matters more than it looks:** mGear is one of the most widely-adopted
open-source rigging frameworks in the industry. Contributing to its core development is
peer-recognized credibility that no amount of self-description on a resume can buy. It
also demonstrates exactly the film→games translation instinct that shows up throughout
Te's career.

**This was missing from the master CV entirely** — recovered from prior application
materials. It belongs on every rigging-focused variant and in the LinkedIn Featured
section.

**[NEED:]** Which components or modules did you contribute? Is the work public/linkable
(GitHub PRs, commits)? A link here is worth a great deal.

---

---

## Portfolio & Public Presence

Status as of 2026-08-01 (Te's answers in `FILL-IN.md` §5):

| Asset | Status | Action |
|---|---|---|
| **https://tewilson.exe.xyz/** | Up, **not finished** | Finish it — it's the URL on every document |
| **5 HTML5/mobile prototypes** | **Public and playable** | **[NEED: links]** — cheapest win available |
| **Avatar Creator demo** | **Local works**; web limited (keys expired, unrenewed by choice). GitHub + URL page exist | Record local demo; **[NEED: links]** |
| **GitHub** | Exists | **[NEED: username/URL]** — should be on the resume |
| **Demo reel** | **Almost finished** | Finish; it gates rigging-heavy applications |
| **ArtStation** | None | Optional — the reel and site matter more |
| **Talks** | **A gamescom talk** (League of Legends) | **[NEED: title/year/link]** |

### The Avatar Creator problem

**This is the highest-leverage item in the entire job search, and it is currently
broken.** The reasoning is worth stating plainly:

- Te's whole positioning thesis is *"20 years of character craft **plus** real AI
  engineering."* The Avatar Creator is the only artifact that demonstrates **both halves
  at once.**
- A 60-second video of *prompt → avatar → Maya/Blender/browser* would do more for Track D
  applications than any resume edit in this repo.
- The web version is limited by **expired API keys, unrenewed by choice** — the local version works, so the recording is unblocked.

**Recommendation:** a screen-recorded walkthrough is enough. It does not need to be
live, hosted, or key-dependent for anyone to watch it — which sidesteps the broken state
entirely and can be done in an afternoon.

### The gamescom talk

A **conference talk is a Principal/Director-ladder credibility signal** and it is
currently invisible on the resume, LinkedIn, and every cover letter. Speaking at gamescom
about League of Legends is third-party validation that Te's own documents cannot
manufacture. **[NEED: exact title, year, and a link if a recording exists.]** Once
supplied it belongs in the LinkedIn Featured section, the resume, and the
`04-companies-guide.md` outreach material.

*For technical art, the portfolio often outweighs the resume. Two unfinished assets (site,
reel) and two missing links (prototypes, GitHub) are between Te and a complete package.*
