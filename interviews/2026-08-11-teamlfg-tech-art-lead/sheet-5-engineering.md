# Sheet 5 — Engineering (Block E, Dimitri Sid)

**Sep 10, 11:00–12:00 · session 5 of 6.** Dimitri Sid — Sr Gameplay Engineering Lead,
ex-Ubisoft (XDefiant TD, Far Cry 4/5), NetEase/FPC, DONTNOD.

**How to use this:** answer out loud before reading the beats, score 1–4 on: specific ·
structured (answer first) · shaped to their game · humble-confident · under 2 minutes.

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


---

# PART TWO — Teardown drills (built 2026-09-02)

*From the three UE 5.8 live-project teardown artifacts. Boundaries and read-method*
*caveats for all teardown material: [sheet-4-rigging-tech-art.md](sheet-4-rigging-tech-art.md) § Boundaries.*

The twin-stick teardown is the material: Blueprint architecture, communication patterns,
and a bug hunt with verified root causes.

### E-T1. "How should Blueprints talk to each other? Casts, interfaces, dispatchers?"

**Strong answer contains:**
- The teardown's architecture as the worked example: **one Blueprint Interface, five
  events, zero hard class references** — projectile never casts to NPC, NPC never casts to
  player, UI casts to nothing. Damage, score, ammo, interaction all cross actor boundaries
  by message.
- The honest cost: interface calls **don't validate their payloads** and unimplemented
  calls fail silently — which is exactly how the knockback bug shipped (E-T2).
- When he'd reach for each: interfaces for cross-type messages, dispatchers for
  one-to-many notification, casts when the dependency is real and intended.

### E-T2. "QA says knockback doesn't work, but the hit effect plays fine. Diagnose it."

**Strong answer contains:**
- The reasoning chain: effect plays → the event **is** arriving → so the failure is in the
  payload or the consumer math. Inspect the send site: the knockback **direction parameter
  is never set**. Impulse = `KnockbackStrength (2500) × (0,0,0)`. The time-dilation effect
  firing is what masked it — the hit *looked* like it worked.
- The process point Dimitri will care about: unvalidated interface payloads are contract
  bugs; the fix is an assert/ensure on consume, or a payload builder that can't emit a
  zero vector. One sentence on prevention, not just the find.

### E-T3. "Where does enemy behaviour live in a modern UE project, and where do people look for it?"

**Strong answer contains:**
- The trap he verified: the AIController is **completely empty** — it exists to host a
  **StateTree**. All behaviour is `ST_TwinStickNPC` (MoveTo → Wait 1s → loop) plus a custom
  task (`STTask_GetPlayer`) resolving the player every frame.
- StateTree vs Behavior Tree in one line each, and when a per-frame poll task is fine
  versus when perception/events earn their keep.

### E-T4. "Who should destroy an actor?"

**Strong answer contains:**
- The teardown's counter-example: the pickup sends `Interaction` and **relies on the
  receiver to destroy it**; its own destroy path only runs for non-player overlaps.
  Inverted lifetime ownership — works today, breaks the day someone reorders the
  receiver's graph.
- The rule: the actor that owns the lifetime owns the `DestroyActor`. Senders notify;
  owners clean up.

### E-T5. "What's your read on where game state should live?"

**Strong answer contains:**
- The project's answer, endorsed: **GameMode as single authority** — score, streak, alive
  count. The spawner asks it for permission; the UI renders what it pushes; nothing else
  stores state.
- The one-sentence extension that shows range: in multiplayer that split becomes
  GameMode (server-only authority) vs GameState/PlayerState (replicated view) — same
  principle, different objects.

### E-T6. "What's the worst bug you found this week, and why that one?"

**Strong answer contains:**
- The Game Animation Sample traversal bug, picked for its **failure asymmetry**:
  `PerformTraversalAction` sets movement mode to Flying and disables collision against the
  obstacle, but only the montage's `OnCompleted` pin restores either — **`OnInterrupted` is
  wired to nothing.** Any interrupted traversal strands the character flying with collision
  off.
- The engineering lesson Dimitri will recognize: montage callbacks are a contract, and
  cleanup that only lives on the happy path is a latent bug even when it "works." The fix is
  routing both pins (or better, scoped cleanup that can't be skipped).

### E-T7. "How do you catch dead code and unreachable data in Blueprint projects?"

**Strong answer contains:**
- Three specimens from one project, each needing a different detector: **Sprint can never
  engage** (both branches of `GetDesiredGait()`'s sprint check return the Run literal, so
  SprintSpeeds 700/700/700 is unreachable data) · **crouch is an empty stub** (the input
  event exists and is bound, exec wired to nothing, while CrouchSpeeds, a stance enum, and a
  chooser column all wait for it) · **aim latches strafe on** (sets the flag on press, never
  restores on release — asymmetric input state).
- The point: none of these throw, log, or fail a test. They're found by reading reachability
  and symmetry — which is what a TA's validation tooling should automate (ties to D-T8).

---


---

# Still open — Block E

| # | Question | Blocks |
|---|---|---|
| 1 | Horde / UnrealGameSync — administered, consumer, or neither? | E5 |
| 2 | Did any validation tooling run in CI, or local/at-publish only? | E5, E1 |
| 3 | A real console memory war story with a number | E6 |
| 4 | Mutable · ML Deformer · IK Rig/Retargeter · Skeletal Editor · Nanite skeletal — which are actually held? | E6, and sheet 4 |

**Study before Sep 10:** the five replication items in E2 · UE 5.8 Substrate Toon trade-offs
and the stylization decision tree (E3).
