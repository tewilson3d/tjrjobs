
# Programming & Technical Tools

> **Listing philosophy:** Te does not list everything he can do. The master list stays
> lean and credible; breadth gets pulled in per-posting during tailoring. A wall of tools
> dilutes signal — 20 years means the answer to "do you know X" is usually yes, and the
> resume shouldn't have to prove it exhaustively.

## Languages

**Core / daily:**
- Python (primary — rigging, animation tooling, pipeline, AI)
- TypeScript / JavaScript
- C#
- C++

**Also fluent:**
- HLSL / GLSL (shaders)
- MEL
- HTML5 / CSS

*Twenty years across engines, DCC apps, and web. Language is not the constraint —
list whichever the posting asks for.*

## DCC Applications

**Star Atlas clarification (Te, 2026-09-26):** designed and managed character/vehicle
rigging tools across Maya, Blender and **3ds Max**. This confirms 3ds Max in that tooling
context; it does not establish a new proficiency ranking across all DCC applications.

**Lead with:** Maya (primary — rigging, animation, tool development, Maya API),
Blender, Houdini, **MotionBuilder**

*Broader DCC and art-tool experience exists across sculpting, texturing, and compositing.
Pull specific tools into a variant when a posting names them; don't carry the full list
by default.*

### Substance Painter / Designer — ✅ resolved 2026-08-11

**Production exposure, from the tech-art side — and it goes back to the Allegorithmic era**
(Te, 2026-08-11: he used Substance **before Adobe bought them**, i.e. pre-2019 — a quiet
credibility marker worth saying, since it dates the experience to real production years, not
recent tourism). **"Quite a bit" of Substance Designer experience** — more than Painter,
which he uses at a working-user level. He **built and managed the team's shared
smart-material library in Painter** (✅ terminology settled 2026-08-11: *smart materials* is
the Painter term — saved layer stacks that re-adapt to a new asset's bakes — shared via the
team library/shelf; reserve *master material* for the Unreal parent-material + instances
concept), and **wrote small tools around the workflow, mostly on the organization side**. **Not a power user and should never be claimed as one** — he does not
author hero materials.

**The correct framing, and it is a strong one:** tech art *enables* the Substance workflow;
character and environment artists author in it. Te can speak Painter and Designer well
enough to build pipeline around them, be useful in a review, and support artists working in
them — plus the performance layer, since material and texture optimization is part of how he
profiles a whole game.

*This retires the "Substance Suite" blocker that had been open since 2026-08-02 and gating
Wargaming, Epic (materials), Riot Sydney, and teamLFG. Those packets were written against
the assumption of a hard gap; **regenerate their Substance language before sending.***

**Photoshop** — standard, long-standing, non-issue when a posting lists it.

### Adobe Creative Cloud + Affinity — ✅ confirmed 2026-08-21 (Te)

**Te: *"many years and super comfortable with the whole Adobe suite as well as the Affinity
suites."*** Both go on documents when a posting lists them, as **suites**, not just Photoshop.

- **Adobe Creative Cloud** — the full suite, many years. When a JD says "Adobe Creative Cloud"
  (EA's Principal TA Tools req does, verbatim), match their wording rather than narrowing to
  Photoshop
- **Affinity suite** (Photo, Designer, Publisher) — held and comfortable. **New to
  `source-profile/` as of 2026-08-21**; it had never been recorded, so every prior document
  understated him here

⚠️ This is a **breadth** claim, not a specialist one. He is a technical artist who is fluent
across the 2D suites, not a graphic designer. Do not turn it into a lead.

## Game Engines

**Unreal Engine** — deep, and worth naming subsystems explicitly since postings screen on them:
• **Animation Blueprints and Blueprints** — ✅ **reconfirmed and strengthened 2026-08-22 (Te):
  *"I'm super familiar with Animation Blueprints and Blueprints."*** Originally recorded
  2026-08-03 as "built them"; now stated as general fluency across both. Plus **Motion
  Matching**, the **Lyra** sample project, and the **Game Animation Sample** — Te tracks every
  new Unreal animation feature hands-on.
  ⚠️ **Do not under-claim this.** A 2026-08-19 pass wrongly recorded AnimBP authoring as
  "not evidenced" and demoted five NetEase/Tencent gameplay-animation reqs on that basis;
  corrected 2026-08-21/22. **AnimBP, state machines, montages, blend spaces, and Blueprints
  are claimable.** What remains genuinely thinner is **owning a 3C module** (character,
  camera, control) as a named job responsibility.
• **Control Rig**
• **Anim Dynamics, Rigid Bodies, Cloth** (secondary motion / dynamics)
• **PCG** (procedural content generation)
• **Nanite** — built DCC exporters for skinned and Nanite assets at Star Atlas (UE5);
  ✅ **reconfirmed 2026-08-22** as general working experience, not only the exporter work
• **World Partition** ✅ **added 2026-08-22 (Te)** — UE5's open-world **streaming** system.
  ⭐ **This is load-bearing for open-world reqs**: postings that ask for *"LOD, HLOD, and
  asset-streaming solutions"* are describing World Partition and Nanite by their generic
  names. Prior packets recorded streaming as "not evidenced" and understated him
• **Chaos** ✅ **added 2026-08-22 (Te)** — worked with and used it. **On documents, just say
  "Chaos."** No example, no qualifier (Te, 2026-08-22: *"we don't have to highlight or give an
  example of every single thing, we can just say Chaos"*).
  ⚠️ The **Chaos Cloth** distinction from 2026-08-19 still holds, but it is an **interview**
  item, not a document one: if asked specifically about shipping cloth in Chaos, the honest
  answer is hands-on but never on a shipped title. Do not pre-empt that question with a caveat
  on the resume
• **C++ creating and manipulating Blueprints** ✅ **added 2026-08-22 (Te)** — engine-side C++
  that authors and drives Blueprint systems, not just standalone plug-in code.
  🔴 **Drift warning (2026-08-23, Te caught it):** a prior version of this entry said "backed
  by the custom Unreal C++ plug-in shipped on Valorant" — **that framing is fabricated
  compression.** The real, master-endorsed claim is the **Maya↔Unreal environment tool** whose
  custom UE4 plug-in reads JSON for object placement (resume-master.md, experience_06.md,
  project_01.md). **The plug-in is never a standalone "shipped on Valorant" credit, and never
  "extends engine behaviour."** State it only as part of the environment tool
• **Gameplay Ability System (GAS)** ✅ **added 2026-08-24 (Te).** Real level: **leveraged
  core GAS blueprints authored by engineers and built his own abilities on top of them**;
  has also authored them personally in unshipped work. List it plain ("Gameplay Ability
  System (GAS)") per the name-it-and-stop rule; the depth sentence above is the interview
  answer. ⛔ **Te explicitly does not want stated anywhere:** that Claude was used to
  generate a base GAS blueprint in his personal work. Never surfaces on a document or in
  an answer; recorded here only so no future session re-asks
• **AngelScript** ✅ **added 2026-08-24 (Te)** — used **inside Unreal** on a build where
  engineers had merged the AngelScript fork into their branch. Real level: **edited,
  manipulated, and created new child variants** of script classes that designers and
  engineers originated; "nothing super complex, but quite a bit of experience with it."
  Te considers the where irrelevant, so no employer attribution. List plain; do not claim
  setting up the integration or complex systems authorship
• **Replication / networked animation** ✅ **added 2026-09-01 (Te).** Real level, in his words:
  *"making sure that certain features or parameters inside animation blueprints were
  replicated. Also blueprints, and turning assets on so they are replicated over the server."*
  So: **he has worked the animation-and-asset side of the replication boundary** — ensuring the
  variables an AnimBP consumes actually replicate, Blueprint replication, and setting
  assets/components to replicate.
  ⛔ **What he does NOT claim:** designing the netcode model, prediction/reconciliation,
  rollback, or deterministic simulation. He is not the person who architects it.
  ⭐ **Why this is the strong answer, not a weak one:** a gameplay engineering lead is not
  testing whether a tech artist can write netcode — they are testing whether he will put
  gameplay authority inside an animation asset. Naming the boundary *is* passing. Standing
  phrasing: *"I've worked the animation side of replication — making sure the parameters an
  AnimBP depends on actually replicate, and getting assets set up to replicate. I'm not the
  person who designs the netcode model, and I'd want your architecture doc before I build a
  montage."*
  ⚠️ **Te wants to refresh this before 2026-09-10** (teamLFG Engineering block, Dimitri Sid).
  Refresh targets: replicated variables vs RepNotify, `SetIsReplicated` on components,
  server-authoritative vs cosmetic animation state, why montage timing on a remote client is
  not truth, and root motion as a replication liability in a fighter.

• **MetaHuman**
• Look-dev tooling

### Per-role Unreal subset guidance (Te, 2026-08-24)

The master's Track B carries the full Unreal list; variants surface the subset that fits
the role. Te's stated logic, using World Partition as the example: *"if it's a general TA
role, obviously World Partition applies. It applies to environment roles and just general
roles. It doesn't necessarily apply to characters, but it also doesn't hurt."*

| Role shape | Surface |
|---|---|
| General TA | Blueprints, AnimBP, World Partition, Nanite, profiling, GAS, AngelScript — broad is fine |
| Environment / performance | World Partition, Nanite, Chaos, profiling, PCG |
| Character / rigging / animation | AnimBP, Control Rig, GAS, Anim Dynamics, Cloth; World Partition optional ("doesn't hurt") |
| Scripting-flavoured postings | Blueprints, AngelScript, C++ plug-in development |

When a posting fits none of these cleanly, ask Te which items matter — his note on the
master requests exactly that.

### Unreal version depth — UE4 *and* UE5

**Te knows Unreal 5 as well as Unreal 4** (confirmed 2026-07-31). State this plainly when a
posting screens on a version; don't let "UE5" postings read as a gap.

**Unreal work spans 2017–2024, continuously, across four employers:**

| Employer | Years | Unreal work |
|---|---|---|
| Riot — *Valorant* | 2012–2017 | **UE4.** Character and weapon rigging systems for all agents and weapons; **a runtime rig driving recoil/lean/first-person actions, written before Control Rig existed**; and an **asynchronous Maya↔Unreal environment tool with a custom UE4 plug-in** reading JSON. **These systems shipped.** |
| Microsoft | 2017–2019 | Ran the game-content creation pipeline across DCC **and Unreal tooling** for first-party developer support |
| Tencent TiMi | 2020–2022 | Set **Unreal quality and performance standards** for the studio |
| Star Atlas | 2022–2024 | **UE5** — procedural environment pipelines (PCG), modular rigging toolset for characters and vehicles, **DCC exporters for skinned and Nanite assets**, Unreal look-dev review tool |

**✅ Valorant is now a shipped-title Unreal credit.** Te confirmed (2026-08-01) that the
rigging systems he built **survived to launch** — Valorant shipped on his foundation.
Retire "left before launch" wherever it still appears. Combined with the **custom UE4
C++ plug-in** he wrote for the environment tool, Te's Unreal claim is now *engine
extension*, not just *content authoring in an Unreal project* — a materially stronger
statement for tools-engineering postings.

**Unreal depth beyond rigging** — worth naming explicitly, because it was invisible until
now:
• **Custom UE4 plug-in development** (C++, JSON-driven, DCC sync)
• **Runtime rigging predating Control Rig** — he built what the engine didn't provide
• **Environment / object-placement pipeline**, not only character work

**[NEED — this matters for postings requiring "a shipped UE5 title":]**
- **Did Star Atlas ship while Te was there?** This is the only entry that is both UE5
  *and* potentially shippable in that window. Several postings state a shipped UE5 title
  as a hard requirement, so the answer decides whether they're applicable. *(Valorant now
  covers "shipped Unreal title," but it is UE4, not UE5.)*
- Was the Tencent TiMi project UE4 or UE5? *(It was cancelled and unannounced — so it
  cannot serve as a shipped-title credit either way.)*

**Unity** — artist tools, game prototypes, C#
**Three.js** — web/real-time · **Phaser** — HTML5

## Profiling & Performance — hands-on (confirmed 2026-08-03)

Previously recorded only as *setting* standards; Te confirmed the hands-on layer:

• **RenderDoc** and **NVIDIA Nsight** — GPU frame captures
• **Unreal Insights** — engine traces
• Material and texture optimization; frame-buffer analysis
• **Draw-call optimization** ✅ added 2026-08-22 (Te: *"tons of performance evaluation, draw
  calls, game logic running in general"*)
• Per-tick performance work and **long-running game-logic profiling**
• *"Lots of experience profiling the entire game"* — whole-game, not per-asset

**Claim only these three tools by name** — PIX, Unity Profiler, and Xcode Instruments
were not confirmed.

⚠️ **Do not narrow this to "asset-side profiling."** A 2026-08-22 pass described his profiling
as asset-side only and used it to hold back a req whose core ask was **state-machine
performance optimisation across DrawCall, memory, and CPU**. That was wrong on the record
already written here: **whole-game, game-logic, per-tick, and draw-call work are all claimable.**
The pairing that makes him unusual is **profiling depth plus the animation-systems knowledge to
know what to cut** — most candidates have one side.

## Simulation & Deformation

• Ragdoll and cloth simulation
• Body and facial deformation
• Skinning and weight painting
• Procedural rig components
• Runtime performance optimization for characters

## Tools & Frameworks

• Qt / PySide — artist-facing tool UIs
• Maya API — including **custom physics solvers written in plug-in format** (Te,
  2026-09-02: *"I've also built custom physics solvers inside of Maya so in a plug-in
  format"*). **[NEED: which solver(s), what they simulated, which studio/era, any numbers]**
• **mGear** — contributor to the mGear 3.0 development team
• **Perforce** and **Git** — version control
• **Jira / Confluence** — task tracking and documentation

## AI / ML — hands-on

This is the differentiator. Note the depth: not just *using* generative tools, but
**training models and building with the Python ML stack directly.**

**Generative image / diffusion:**
• ComfyUI — designs and productionizes node-based workflows for production teams
  ⚠️ **This one line is doing too much work.** ComfyUI is one of Te's heaviest daily
  tools and the centerpiece skill for Track D applications, but the record holds only
  this summary. A proper section — custom nodes, graph architecture, control stack,
  deployment, and a volume number — is queued in
  [FILL-IN.md](../FILL-IN.md) § "ComfyUI depth" (raised by Te 2026-08-15, deliberately
  not started yet). Build it from an interview with Te, never by inference.
• **Stable Diffusion** · **Flux** · **Gemini image ("Nano Banana")**
• ControlNet — structural conditioning
• **Hugging Face**

**Video generation:**
• **LTX** · **WAN** · **Runway**

**3D / mesh generation — "all the 3D mesh-gen models" (Te's words):**
• **Tripo** · **Meshy.ai** · **Hunyuan3D** (Tencent)

**Other models / platforms evaluated and used in production:**
• **Qwen** · **Move.ai**

*(Constant model evaluation is part of the job — finding which are worth turning into
reliable documented tools the team uses daily.)*

**Why the breadth is the claim:** running Stable Diffusion *and* Flux *and* Gemini image,
plus **three separate mesh-generation models**, plus video models, is evidence of real
comparative evaluation — knowing which model to reach for and why. That judgment is what
an AI R&D lead is actually hired for, and it is far more credible than naming one model.
The 3D mesh-generation depth in particular is unusual: most people claiming generative-AI
experience have never gone past 2D.

**Model training:**
• **LoRA training and fine-tuning** — custom models for style and character consistency
• **Video LoRAs** — Te trains these too (confirmed 2026-08-16); previously unrecorded.
  Claim them by name on generative roles; "LoRAs and video LoRAs" is the phrasing he uses.
  **[NEED — Te]:** which trainer/stack (kohya? diffusion-pipe? something in-house), which
  base video models, and what they were for.

> ⚠️ **Phrasing rule (Te, 2026-08-16): never write "trains LoRAs in PyTorch" in prose.**
> He says it "sounds wrong" — practitioners say *"I've trained LoRAs and video LoRAs."*
> PyTorch/diffusers stay in the skills list where a tool list belongs; they do not go in a
> summary sentence next to LoRA. Same for cover letters.

**LLM integration:**
• Claude and GPT APIs — the engine behind prompt-driven tooling

**AI-assisted development — confirmed 2026-08-10:**
• **Claude Code** and **Codex** — agentic coding assistants, used as a normal part of how
  Te writes code

*This was invisible on every document until now and it matters more than it looks.
Postings have started asking for it by name — Unity's Technical Content Marketing req asks
twice ("write or **vibe code** C#", "you **actively use AI tools** to prototype, build,
automate"). It is also a different claim from everything above it in this section: the rest
is Te building AI **products**; this is Te using AI to build **anything**. Both belong on an
AI-forward application, and only one of them was on the résumé before.*

**ML stack:**
• **PyTorch** · **diffusers** · **transformers**

*Positioning note: most technical artists who claim AI experience mean "I've used
Midjourney" or at best "I've built a ComfyUI graph." Training LoRAs and working in
PyTorch/diffusers directly is a materially different claim — it moves the profile from
AI **user** to AI **engineer**, and it's what makes Track D (AI R&D / generative content
leadership) genuinely viable rather than aspirational.*

## AI Workflows

Experience using AI to:

• Build production pipelines for narrative, art, character, and marketing teams
• Generate avatars from prompts across multiple DCC targets (Maya, Blender, HTML)
• Generate video layouts and imagery for marketing and production
• Train custom models for consistent style and character output
• Accelerate content creation for working art teams

**✅ The speedup number — confirmed 2026-08-01:**

> **Avatar creation went from over a week to roughly 5 minutes.**

This was the single most valuable number missing from the resume and it now exists. Use
it on every AI-adjacent application. See [experience_01.md](experience_01.md).

## Web / Real-Time

• Three.js · Phaser · HTML5 · TypeScript
• Custom pixel-art tooling
