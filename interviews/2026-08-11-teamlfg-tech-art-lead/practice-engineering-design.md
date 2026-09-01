# Practice Drill — Engineering (Dimitri) + Design (Greg)

**Day 2, Sep 10:** Engineering 11:00–12:00 (Dimitri Sid) · Design 1:00–2:00 (Greg Peng)

**How to use this:** read the question, answer it out loud *before* reading the beats. Then
check yourself against them. The beats are what a strong answer contains, not a script —
memorized answers are audible. Score 1–4 on: specific · structured (answer first) · shaped to
their game · humble-confident · under 2 minutes.

---

## ⭐ The one idea both rooms are testing

Javier and Anthony grade craft. **Dimitri and Greg are not technical artists** — they are
testing one thing in twelve different costumes:

> **Does he know where tech art stops and my discipline starts?**

The sentence that answers nearly every question here:

> **"Anything that decides who wins is data. Anything that decides how it looks is animation."**

Say it early, unprompted, in your own words. It is the thing a non-TA most wants to hear a
tech artist say. Your credential for it is **Valorant** — a competitive shooter where the rig
*was* a gameplay contract, plus the runtime rig driving recoil and lean.

---

# BLOCK E — Engineering (Dimitri Sid)

*Ex-Ubisoft (XDefiant TD, Far Cry 4/5), NetEase/FPC, DONTNOD. Gameplay 3C and animation
architecture. Values engineers and artists who understand each other's constraints.*

## E1. "Define the art ↔ engineering contract for skeletal characters on UE5."

**Beats — four parts, name them as four:**
- **Conventions** — asset naming and folders; one skeleton per archetype with additive bones
  allowed under a naming rule; sockets standardized; material slot order fixed; animation
  compression settings per animation type
- **Budgets** — per archetype *and* per LOD: triangles, skinned bones, influences per vertex,
  morph counts, texture sizes, material slots, per-character CPU/GPU cost on a fixed test
  scene. **Budgets are numbers a script can read**, not adjectives
- **Ownership** — TA owns rig, import, skeleton and physics assets, LODs, Control Rig
  authoring, validation. Animation owns AnimBP content, montages, presentation notifies.
  Engineering owns gameplay-authoritative data consumption, movement component, replication,
  and the C++ side of any notify or Control Rig node. **Shared and reviewed together: the
  AnimBP architecture itself**, because a bad linked-layer decision costs both of you
- **Enforcement** — Data Validation on save and in CI; a red validation blocks submit, no
  exceptions including for you

**Your material:** Star Atlas quality and performance benchmarks for a whole pipeline · the
look-dev review tool that enforced one bar across four vendor studios (enforcement by tooling,
not by memo) · the 60+ artist central repo at Riot · DCC exporters for skinned and Nanite assets

**Land this:** *"The point of writing it down is that neither of us has to be in the room for
it to hold."*

---

## E2. "Animation in a networked fighter — what does tech art need to know about replication and rollback?"

⭐ **The question the whole block turns on.** Answer it with your real boundary, not a sweep.

**What you actually hold** (confirmed 2026-09-01, `technical_programming.md`): replicating
parameters that Animation Blueprints depend on · Blueprint replication · turning assets and
components on to replicate over the server.

**What you do not claim:** designing the netcode model, prediction/reconciliation, rollback,
deterministic simulation.

**Beats:**
- Lead with the principle: **gameplay authority never lives inside an animation asset**
- What you've done, plainly: the animation-and-asset side of the replication boundary
- **Montages replicate, but their timing on a remote client is not truth** — so hit
  confirmation, hit-stop, and knockback come from gameplay state and the animation follows
- **Root motion is a replication liability in a fighter** — movement belongs to the movement
  component; extract curves at build time if animators need to author the feel
- If they're on rollback, animation state has to be re-simulable from a snapshot, which
  constrains blend trees and physics-driven secondaries — so keep Control Rig and physics on
  the cosmetic side only
- **Ask back:** *"Which way have you gone — server-authoritative with prediction, or rollback?
  2XKO went fully deterministic, so it's a live question for this genre."*

**Land this:** *"I'd want your architecture doc before I build a single montage."*

⚠️ **Refresh before Sep 10** (five things, not a curriculum): replicated variables vs
RepNotify · `SetIsReplicated` on components · server-authoritative vs cosmetic animation
state · why montage timing on a remote client isn't truth · root motion as a fighter liability.

---

## E3. "How would you work with a new graphics engineer on stylized rendering — who owns what?"

**Beats:**
- **You own the artist-facing look system:** master materials, light rig, post-process settings
  as a style, outlines as authored, review scenes, the style guide, content-side performance
  (LODs, texture budgets, shader complexity per asset), and the validation that keeps assets
  inside the look
- **They own the renderer:** custom shading models or engine-source changes, Substrate
  strategy, Lumen and shadow decisions at engine level, TSR tuning, scalability buckets, GPU
  profiling, the frame budget as a whole
- **Together:** a two-week evaluation of the paths — material-level, post-process, 5.8's
  Substrate Toon, custom shading model — on a fixed test scene at the game camera, with real
  PS5 numbers. Write the decision down with the AD
- Offer to **hand that hire a clear brief on day one**, since the open req is a list of things
  nobody owns yet

🔴 **Say the limit plainly:** you are not a rendering engineer. You build the stylized master
material, the look-dev kit, the post stack, and you can read a GPU capture — you don't write
shading models in engine source. That seam is exactly where their open graphics req sits.

---

## E4. "Python vs C++ vs Blueprint for tools — where's the line?"

**Beats:**
- **Python** for anything editor-time touching many assets: import, batch ops, validation,
  naming, reports, Perforce integration. Same language as the Maya side, so one team owns one
  pipeline
- **Blueprint** (Editor Utility Widgets, editor scripting) for the artist-facing front end —
  buttons, panels, previews. Thin, calling into Python or C++ for the work
- **C++** for runtime — a custom notify, a Control Rig node, an animation node — and editor
  code where Python's performance or threading isn't enough. **That code lives in your review
  process, on your standards, even when I write the first draft**

**Your material:** Python primary, 20 years · C++ tooling for Maya and Unreal (Maya API, the
custom UE plug-in inside the Maya↔Unreal environment tool) · **C++ that creates and drives
Blueprints** · C# tooling at Microsoft and Star Atlas (evidence you work in a typed language
with a review process) · AngelScript inside Unreal

**Land this:** *"No gameplay logic in Blueprint that ships without engineering's blessing, and
no tool that only works on my machine."*

---

## E5. "Build health — Perforce, Horde, UGS. What's your experience and what would you set up?"

🔴 **GAP — [NEED, Te]: Horde and UnrealGameSync — administered, used as a consumer, or
neither?** Answer this and the beats below become claimable; until then, the honest posture is
the answer.

**Beats:**
- **Be straight about depth first.** Perforce is twenty years. If Horde/UGS is consumer-level,
  say so and say you'd learn the admin side with their build engineer rather than pretend
- **What you'd set up for content:** Perforce streams with a clear art-branch policy ·
  UnrealGameSync so artists run precompiled editor binaries and never build the engine ·
  submit triggers for naming and file-type rules · Horde jobs that matter to content: Data
  Validation across the project on every change, an import-every-character-from-source job
  nightly, a nightly PS5 and PC cook that fails loudly, and a perf capture on a fixed
  ten-hero test map with a trend line
- **Dashboards artists actually look at:** is the build green, which asset broke it, who owns it

🔴 **[NEED, Te]: did any of your validation tooling ever run automatically on a build machine,
or was it local / at-publish only?** This changes whether "validation in CI" is a claim or a plan.

**Land this:** *"A red validation blocks submit, no exceptions, including for me."*

---

## E6. "Memory budget for 10 heroes plus hub avatars on PS5 — how do you approach it?"

**Beats:**
- **Start from what the platform actually gives you** — a fixed slice after the OS, smaller
  than people expect — and split it into buckets with owners: world, characters, VFX, UI,
  audio, streaming pool, headroom. Characters get a number and the roster fits it
- **Per-character cost model:** skeletal mesh and LODs, textures (the big one — four 2K
  textures with mips is ~20MB before you've done anything clever), animation data compressed,
  physics asset, morph targets, materials and instances
- **Worst case is what matters:** a full team fight with ultimates, plus everyone's skins,
  which are different textures
- **The levers:** texture budgets set from what the MOBA camera can actually see (a hero 200
  pixels tall doesn't need 4K) · shared archetype textures with atlasing or Mutable baking ·
  animation compression per type · streaming so only equipped skins are resident · aggressive
  LOD screen sizes because the camera is high
- **The hub is a different problem:** many more bodies, lower fidelity each, heavy
  customization — its own budget, its own LOD policy, a baked-customization path so forty
  avatars don't mean forty material sets
- **Measure from week one:** a memory report per character generated at import, tracked in CI,
  with a red line

**Your material:** material and texture budgets · LOD and per-platform targets · whole-game
profiling with RenderDoc, Nsight, Unreal Insights

🔴 **[NEED, Te]: a real memory war story with a number — EA-era console or Tencent mobile?**
This answer is generic without one.

---

# BLOCK F — Design + Design Implementation (Greg Peng)

*Ex-Ready At Dawn (God of War, The Order: 1886 weapon tuning, recoil, hit reactions), Bungie
2015–24 (weapons feature lead, designed the Forsaken bow, Principal on Incubation + Marathon).
Sandbox Gameplay Director. GDC 2022: "Design Sandbox: Analog vs Digital Systems."*

## F1. "A designer sketches a stretchy grab-and-bonk verb on Monday. How is it playable Tuesday?"

**Beats — walk the clock, it's more convincing than a principle:**
- **Monday 10am:** read the sketch with the designer and ask **what the playtest needs to
  learn** — does the grab read, is the bonk funny, does the range feel fair. That decides how
  rough you can be
- **Monday noon:** the move exists **as data** — a frame-data asset with startup, active,
  recovery windows and a grab shape — on the archetype's prototype hero, using placeholder
  animation from the shared set. Gameplay can hit and grab with a capsule before any art exists
- **Monday afternoon:** an animator blocks the grab and bonk on the template rig, which already
  stretches because it was built for it. Notifies hooked for the visual: a stretch curve on
  Control Rig, a placeholder Niagara bonk, a camera shake. Publish and import are scripted, so
  it's in the build in minutes each time
- **Tuesday morning:** playable behind a prototype flag so the main build isn't at risk, with
  frame data tunable live by the designer **without re-exporting animation**
- **What's rough on purpose:** no polish, placeholder VFX, no skin support, no audio.
  **What is not rough: the frame data** — the question is about feel and fairness, and the
  hitbox has to be honest for the answer to mean anything

**Your material:** scripted publish→import (the Maya↔Unreal environment tool is your proof
you build round-trip automation) · template-rig thinking · Riot's champion cadence

---

## F2. "How do rigs and animation serve readability at the MOBA camera?"

**Beats:**
- **Built for the camera you have, not the turntable.** At a high camera a character is a small
  shape making a big gesture
- So the rig makes **big gestures easy**: exaggerated anticipation poses, bendy limbs that
  overshoot, a spine that can arch into a silhouette
- **Read on the top-down axes** — shoulders, head, weapon or hands. Feet matter less than you'd
  think from the front
- **Timing:** hold key poses longer than a cinematic animator would; hit-stop freezes the
  readable pose; recovery reads as *vulnerable* from above
- **Secondary motion is dangerous at this angle** — it becomes noise. Physics and follow-through
  get limits; team color and clean silhouette do the identification work
- **The only test that counts is the game camera at target resolution** — every rig and
  animation review happens in that scene, not Maya's perspective view. That's a kit you'd set
  up in week one

**Your material:** Valorant readability and low-spec discipline · the look-dev review tool
(reviewing at the real camera is the same instinct)

---

## F3. "Hit-stop, knockback curves, recovery frames — what does tech art own there?"

⭐ **The single best question in this block for you.** It is the boundary question in its
purest form.

**Beats — the ownership map, said as a map:**
- **Design owns the numbers. Animation owns the picture. Tech art owns the machinery that keeps
  them agreeing.**
- **Hit-stop:** design sets duration per move in the frame-data asset; animation decides what
  the freeze looks like; **tech art builds the Control Rig or additive that does the shake
  without touching gameplay state**, plus the notify plumbing triggered *from the gameplay
  event, not from the animation*
- **Knockback:** launch angle and damage scaling are gameplay data (Smash-like: base knockback
  plus growth by percentage). Tech art provides the tumble and lean blend spaces **driven by
  real velocity**, and a tuning view where a designer can scrub a knockback and watch the
  animation react
- **Recovery:** design decides how many frames; animation makes them look vulnerable; tech art
  **validates that the animation's recovery region matches the data** and that the actionable
  frame is honest

**Land this:** *"When a playtest says the bonk feels weak, each of us knows which knob is ours,
and nobody reaches for someone else's."*

---

## F4. "Analog vs digital — where does expressiveness live in a rig?"

⭐ **This is Greg's own GDC 2022 thesis.** Use his frame; it signals you did the reading.
**Worth actually watching the talk before Sep 10.**

**Beats:**
- **Digital = the rules:** frame windows, hitboxes, states, who wins
- **Analog = everything continuous** that makes those rules feel like a character: squash,
  overshoot, lean, weight, the curve of an anticipation
- **The rig's job is to let animators push analog as far as they want without ever touching
  digital.** Deformation, secondary motion, procedural follow-through, face — all free, all
  exaggerated, all cosmetic. The digital layer stays locked to the skeleton and the data:
  **the hurtbox capsule doesn't stretch when the arm does; the active window doesn't move
  because the animator held a pose longer**
- **Concretely:** a stretchy grab where the arm extends two body-lengths is analog — the hitbox
  is a capsule on a bone moving on a curve the designer owns. A hit-react that tumbles
  differently at 30% and 150% is analog reacting to a digital number. A taunt cancellable on
  frame twelve is digital, and the animation is built so frame twelve *reads* as ready

**Land this:** *"That's also where comedy lives — exaggerating the analog while the digital
stays fair is why a cartoon punch can be both hilarious and tournament-legal."*

---

## F5. "How do you sit in a playtest debrief? What do you look for?"

**Beats:**
- **Watch the players, not the build.** Where their eyes go; what they say out loud when
  confused — *"what hit me?", "was I stunned?", "which one is mine?"* — and **where they laugh**,
  because that tells you the comedy is reading
- Note every moment **animation or VFX lied**: a hit that connected on a frame that didn't sell
  it, a knockback that read as a stumble, a pose that disappeared into the ground
- **Log with timestamps against the capture**, tagged by kind — rig, animation, VFX, camera,
  look — and bring **proposals with a cost on each**: this one's a notify fix, that one's a rig
  change touching four heroes, this one is design's call
- Fixes that touch the pipeline **become validation rules** so you don't re-learn them
- **Keep your mouth shut about what's fun.** That's the room's call; yours is whether they
  could see it

---

## F6. "What have you shipped that made the game feel better, not look better?"

🔴 **GAP — this one is yours and the binder leaves it blank.** It's Greg's closing question and
the highest-value answer in the block.

⭐ **Strongest candidate from your record: the Valorant runtime rig.** A runtime rig in UE4
driving **recoil, lean, and most first-person actions**, written before Control Rig existed
because the engine offered no equivalent — on a game where **weapon feel is the game**. That is
feel, not look, in a competitive shooter. Tell it as: what players felt before, what you built,
what they felt after.

**[NEED, Te]: is that the story you want, and what's the before/after in concrete terms?**
Alternatives if you'd rather: a tooling story (a frame-data or pose tool that let designers
iterate hit reactions N times a day instead of once), or a pipeline story (retarget + additive
giving every character a hit-react per direction without new animation).

**Close with one sentence tying it to a fighter:** feel is timing plus honesty, and tech art
owns the machinery for both.

---

# Still open — fill while drilling

| # | Question | Blocks |
|---|---|---|
| 1 | Horde / UnrealGameSync — administered, consumer, or neither? | E5 |
| 2 | Did any validation tooling run in CI, or local/at-publish only? | E5, E1 |
| 3 | A real console memory war story with a number | E6 |
| 4 | Mutable · ML Deformer · IK Rig/Retargeter · Skeletal Editor · Nanite skeletal — which are actually held? | E6, and block D |
| 5 | Have you built authoring tools for gameplay *timing*, or is that transfer from rigging? | F1, F3 |
| 6 | The "feel not look" story — Valorant runtime rig, or something else? | F6 |

**Study before Sep 10:** the five replication items in E2 · Greg's GDC 2022 talk (F4) · UE 5.8
Substrate Toon trade-offs and the stylization decision tree (E3).
