# Sheet 4 — Rigging & Tech Art (Block D, Javier Burgos + Anthony Partridge)

**Sep 10, 10:00–11:00 · session 4 of 6, first of Day 2.**
Bungie, borrowed to grade craft.**

**How to use this:** answer out loud before reading the beats. Score 1–4 on: specific ·
structured · shaped to their game · humble-confident · under 2 minutes. **In this room, add a
fifth axis: did you talk about your own hands?**

Companion files: [sheet-1-origin-story.md](sheet-1-origin-story.md) (Blocks A + B) ·
[sheet-3-product-alignment.md](sheet-3-product-alignment.md) (Block C) ·
[sheet-5-engineering.md](sheet-5-engineering.md) (Blocks E + F)

---

## ⭐ The one room that grades craft

Every other session tests judgment, boundaries, or fit. **This one tests whether he can rig.**

**Javier Burgos** — Senior Rigging TechArt Lead at Bungie, 18 years: Associate TA → TA →
Senior → Staff → Lead. *Halo 3: ODST*, *Halo: Reach* (rigger), *Destiny* and every expansion,
*Destiny 2* + *Forsaken*, then Principal TA / Senior Technical Art Lead on *Marathon*. Crystal
Dynamics before that (*Tomb Raider: Underworld*). CMU. His own skill list reads: *"Rigging,
Realtime Animation, Cinematics, Tools Development, Engine tinkering, Motion Capture, Managing,
Leading, Closing, Collaborating, Landing flaming planes."* He ran a technical-art workshop for
Colombian studios with Bungie's CTO and reposted every laid-off Bungie rigger looking for work.
**Mentoring and giving back matter to him.**

> **His mental model is Bungie's GDC 2015 *Tools-Based Rigging in Destiny*:** an
> object-oriented Python/PyMEL Maya toolset covering characters, combatants, cinematics,
> vehicles, weapons and props. Modular, tools-based, engineered rigs, on an engine he had to
> bend. **Speak that idiom and he recognizes a peer.**

**Anthony Partridge** — Animation Lead at Bungie. Technical Animator on *Destiny* (PS3/PS4:
keyframe, mocap cleanup, new animation features with programming and design) → Senior Technical
Animator 2016–20 (prototyped animation systems, tech support for animators, manager) →
Animation Lead since 2020, Senior Animation Lead on *Marathon*. Before Bungie: Airtight Games
2006–12, *Dark Void* and *Quantum Conundrum* on UE3, **building and modifying rigs and animation
trees inside Unreal.** No posts, small network — a craftsperson.

> **Anthony is the customer.** He is testing the *animator's experience* of Te's rigs: control
> speed, pickers, space switching, IK/FK, pose libraries, how fast a first-pass rig appears, how
> you version rigs without breaking animation — **and whether you fight or serve animation
> direction.**

## 🔴 Landmines in this room specifically

- ⛔ **Never say "my team did it."** They want his hands. Every answer here is first person.
- ⛔ **Do not hand-wave Unreal specifics.** Two 18-year rigging and animation leads will hear it.
- ⛔ **Do not treat rigging as solved, and never dismiss keyframe craft.**
- ⛔ **Any hint that AI will "do the animation" ends this room.** Do not raise AI at all.
- ⚠️ **Bungie sensitivity.** Both still work there, both lived through June 2026, and a snippet
  from Aug 25, 2026 says PlayStation is absorbing Bungie — his employer may be being folded in
  this week. **Be generous, brief, and never analytical about it.**
- ⭐ **Rapport that is real and checkable: mGear 3.0 contributor.** Te contributed to the mGear
  3.0 development team, helping extend a film-focused framework toward game workflows. **That is
  the peer credential with Javier specifically**, and it is exactly the modular, tools-based
  lineage he thinks in.

## 🔴 Before this room — the unevidenced Unreal cluster

The binder's answers below use these as though held. `source-profile/` does not evidence them:

| Item | Status |
|---|---|
| **IK Rig / IK Retargeter** | 🔴 unevidenced — and it appears in the binder's D1 and D4 answers as load-bearing |
| **Skeletal Editor** · **Nanite skeletal** | 🔴 unevidenced |
| **Mutable** | 🔴 unevidenced (also C6, E6) |
| **ML Deformer** | 🔴 unevidenced (also C6) |
| Retargeting in general | ✅ **Held** — the LoL toolset era; state it as retargeting, not as a named 5.x feature |

**[NEED — Te]: which of those five have you actually touched?** This is master open question #4
and it decides whether four answers in this block are claims or plans. **The honest posture is
always available and it costs nothing in this room** — Javier respects "I've read it, I haven't
shipped it" far more than a bluff he can test in one follow-up.

**What IS confirmed and load-bearing here:** AnimBP and Blueprints "super familiar" including
state machines, montages, blend spaces · Motion Matching, Lyra, the Game Animation Sample ·
Control Rig · Anim Dynamics, Rigid Bodies, Cloth · Nanite · PCG · World Partition · Chaos ·
C++ that creates and drives Blueprints · GAS · AngelScript · Maya API · Qt/PySide · MEL ·
MotionBuilder · **UE4 and UE5, continuously 2017–2024 across four employers.**

---

# Javier — architecture and craft

## D1. "Concept to playable in Unreal: walk me through your rig build, step by step."

⭐ **Expect a whiteboard. This is the anchor question of the block and it should be the most
practiced answer he owns.**

**Beats — nine stages, named as stages:**
- **Concept and proxy.** Tech art is in the concept review. As soon as there is a silhouette,
  agree proportions and archetype — biped, big-biped, small, quadruped, whatever the odd one is
  — **because the archetype decides the skeleton.** A proxy mesh gets a proxy rig within a day
  so animation can block.
- **Guides.** The rigger places a guide skeleton on the model: a light, editable layout, not the
  rig, carrying proportions plus a config — which modules, how many spine joints, bendy limbs or
  not, what the face approach is.
- **Build.** A tool assembles the rig from modules — root, spine, neck/head, limbs, hands, face,
  props — each owning its controls, deformation joints and space-switch options. **Repeatable:
  change the guides, rebuild in minutes, and animation survives because the control names and
  the deformation skeleton are stable.**
- **Deformation.** A clean FK deformation skeleton under the controls: no scale tricks Unreal
  cannot accept, no negative scale, nothing constrained at runtime. Skinning starts from a
  proximity or geodesic solve and is hand-finished on hero areas. Correctives on the poses that
  will break. Face as joints for the game read, morphs for close-ups.
- **Publish.** A validation pass that **refuses** bad rigs: naming, hierarchy, influence counts,
  unweighted verts, scale, unit and axis conventions, bone counts per LOD. Then export with
  skeleton, LODs, morph targets and metadata.
- **Import.** A scripted path in Unreal — skeleton assignment on the archetype skeleton, physics
  asset, LOD screen sizes, sockets, material slots, AnimBP linked — **zero manual steps.**
- **Retargeting** from the archetype's shared animation set so the character walks and emotes on
  day one. *(Say "retargeting"; only name IK Rig / IK Retargeter if the [NEED] above comes back
  yes.)*
- **Control Rig** for runtime procedural — foot IK, look-at, follow-through — authored once per
  archetype.
- **Versioning.** Rig versions tagged; animation files record which rig version they were made
  on; a batch tool re-publishes animation when a change is compatible and flags it when it is
  not. **The rule: nobody re-animates because a rigger changed something.**

**Your material:** the **initial LoL rigging and animation Maya toolset** (Darius, champion #87,
first built in it; every champion since shipped through it) · **modular rigging components at
Blizzard**, a component-based system rather than per-character bespoke setups, plus the cloth
tooling · **the complete rigging and animation pipeline toolset at Tencent Kaiju, built from
zero** · **the modular rigging toolset at Star Atlas supporting all characters and vehicles**,
plus the **DCC exporters for skinned and Nanite Unreal assets** · **mGear 3.0.**

🔴 **[NEED — Te]: what was your module system called, and one thing you'd never do again?** The
binder asks for both and the record holds neither. Javier will ask some version of this.

**Land this:** *"The rig is built by a tool, not by hand, because the second time you rebuild it
is the reason the first one was worth writing."*

## D2. "The model changed after 200 animations exist. What happens?"

**Beats — calm and procedural, because the model always changes:**
- **The control rig and the deformation skeleton are separate**, and the skeleton is what
  animation was authored against.
- **Proportion or surface change, same skeleton:** adjust the guides, rebuild in minutes, skin
  the new mesh with the old weights transferred as a starting point, re-publish the two hundred
  animations by batch overnight. **Validation diffs before and after** — bone counts, curve
  ranges, anything that drifted.
- **Change that adds joints** (a tail, a prop): the skeleton grows additively, Unreal handles
  extra bones on a compatible skeleton, the batch re-publish adds tracks with defaults, and
  animators only touch the shots that need the new part to act.
- **Change that removes or moves joints — the expensive case:** the tool says so, lists the
  animations affected, and the group decides whether to bake through a retarget or re-author a
  subset. **That is a scheduling conversation, not a rigging surprise.**

🔴 **[NEED — Te]: the war story.** The time this went badly *before* the tooling existed, and the
number after. Javier has lived this on Destiny and he is listening for whether Te has.

## D3. "How do you keep a skin from changing a hitbox?"

⭐ **Te's Valorant credential is the strongest possible answer here: a competitive shooter where
the rig *was* a gameplay contract.**

**Beats:**
- **By making sure a skin cannot touch the thing the hitbox is built from.** Hitboxes and
  hurtboxes live on the skeleton — capsules or shapes attached to bones, authored per move as
  gameplay data — **never derived from the rendered mesh.**
- A skin is a mesh and materials on the same skeleton with the same physics asset; **the skin
  pipeline validates that the skeleton hierarchy, physics asset and socket set are identical to
  the base.**
- **Silhouette rules for skins are written down with the AD** — how far a shape may leave the
  base hurtbox — and validated by a script comparing the skin's bounds against the base at a set
  of key poses.
- **Animation does not change with a skin.** Skins share the base animation set; a bespoke skin
  animation goes through the same frame-data review as a base move.
- **The line:** *"Fairness is a pipeline property, not a policy memo."*

**Your material:** the Valorant character and weapon rigging systems covering all agents and all
weapons, built through pre-production and production, **as the sole rigging technical artist**
supporting a 6–8 person animation and modeling team — and the systems shipped. Riot does a
version of the skin-silhouette check for champion skins, which he watched from inside.

⚠️ **"Sole" is true here and only here.** It is the one place in the career where that word
applies; never attach it to another employer.

## D4. "Shared skeleton or per-character? Defend it for a 20-hero roster with customization."

**Beats — neither, and the answer is a rule about what shares:**
- **A small family of archetype skeletons** — for a comedic roster, expect three or four:
  standard biped, heavy biped, small/creature, and one odd one. **Chosen by looking at the
  twenty concepts before the first rig is built.**
- **What shares:** the social hub, emotes, customization, and the retargeted "everyone" animation
  set. That needs compatible skeletons so an emote works across the roster and a hat sits on
  every head. In Unreal: one skeleton asset per archetype, additive bones allowed for a
  character's extras under a naming rule, sockets and naming identical.
- **What is bespoke: combat.** Every hero's move list is its own animation, authored to its own
  proportions, because that is where feel and frame data live. **Sharing there saves nothing and
  costs everything.**
- **Customization:** a shared archetype makes baked customization straightforward — slots defined
  on the archetype skeleton, so a cosmetic is authored once per archetype, not once per hero.
- **The stakes:** *"The cost of getting this wrong is measured in years, which is why it's a
  week-one decision and one I'd want design in the room for."*

**Your material:** the League champion and skins line is exactly this problem at scale ·
Blizzard's modular components · Star Atlas archetypes spanning characters *and* vehicles · the
Riot central repo philosophy — **shared core, per-team override, nobody forks** — which is the
same architecture argument in a different domain.

🔴 Name **Mutable** only if the [NEED] above comes back yes. "Our own baking" is always safe.

## D5. "Mocap in a stylized fighter — yes, no, how?"

**Beats — keyframe for the fight, mocap where it is cheap to be alive:**
- **Combat animation in a platform fighter is frame data with a drawing on it** — startup,
  active, recovery, exaggerated poses, hit-stop. **Mocap fights all of that.** Keyframe animators
  are the craft, and the tooling should make them fast: pose libraries, mirroring, strong
  pickers, a rig that can go off-model.
- **Mocap earns its place** in the social hub — idles, walks, conversation gestures, emotes with
  a performer's timing — and in cinematics or lobby sequences. Also as reference and blocking
  for the keyframe team.
- **The pipeline:** capture, solve, clean in MotionBuilder or Maya, retarget onto the archetype
  rig with a script that handles proportion differences, then into Unreal through the same
  publish path with the same validation as everything else.
- **The one rule:** *"Nothing mocapped goes into a combat move without an animator owning its
  frame data."*

**Your material:** ⭐ **EA's UCap facial system — 80 facial joints across 10 characters, with a
data-transfer pipeline into in-game characters, built with engineering** alongside the people
who brought Universal Capture to games from *The Matrix* (ESC Entertainment). **That is a
performance-capture lineage claim almost nobody in the room can match**, and it is checkable.
Plus MotionBuilder held, and substantial motion-capture and facial-capture experience going back
to EA.

⚠️ **Do not invent story points around mocap.** Generic claims are authorized; a fabricated
anecdote in this room is unrecoverable. ⚠️ **Say "built with engineering" on UCap** — solo credit
on a system that technical invites a walk-back.

⭐ **This is also the answer that flatters Anthony's craft without flattering him** — Te is the
tech artist arguing *for* keyframe animators in a fighter.

## D6. "What does your Python framework look like? What would you build first here?"

**Beats — a studio package, not a folder of scripts:**
- **Architecture:** a core library with what every tool needs — naming, paths, config, logging,
  Perforce — then a Maya layer for rig building, skinning, publish and animation export, and an
  Unreal layer using the editor Python API for import, asset setup and validation. **Modules are
  data-driven: a rig is a config, an import is a recipe.**
- **Deployment:** tools are versioned, tested and deployed the way code is — reviewed, tagged,
  pushed from source control — **so nobody is on a different version.**
- **Testing:** unit tests for the library, plus a build-every-rig-and-import-every-character job.
- **First two things here, in order:** **the validator** — the thing that refuses bad rigs and
  bad imports, because it protects everything else and it is what makes vendors possible — and
  **the boring path**: publish in Maya to playable in Unreal with zero manual steps. *"Neither
  is glamorous. Both are where the eleven months of pain usually live."*

**Your material:** ⭐ **the Riot central tech-art code repo** — a dedicated Perforce server
hosting all of Riot's DCC and art tools, used by **60+ artists across the company**, with an
**inheritance architecture: every team pulled down the core and added per-team override
functions.** Te helped manage it and was **one of three main contributors.** That is Javier's
exact idiom — the Destiny toolset problem, solved at a different company — and it is the single
best answer to "what does your framework look like." Plus **Maya API, Qt/PySide, MEL**, C++
tooling for Maya and Unreal, and **mGear 3.0.**

⚠️ **Say the repo claim and the Darius/toolset claim as two separate things.** Do not merge them
into "all teams used my rigging system."

🔴 **[NEED — Te]: what is "Squid Validator"?** A LinkedIn snippet mentions it. **If it is a real
validation tool he built, it is the single most on-target artifact in this entire loop** — this
question is where it goes, and a 30-second clip of it would land harder than any answer.

🔴 **[NEED — Te]: did any of your validation tooling ever run automatically on a build machine,
or was it local / at-publish only?** Master open question #2. It decides whether "validation in
CI" is a claim or a plan, here and in E1/E5.

---

# Anthony — the animator's experience

## D7. "What does a good picker / space-switch / pose workflow look like?"

**Beats — animator-centric, and the rig should feel like a game controller:**
- **Picker:** one-click selection of any control, per character, **generated from the rig so it
  is never out of date.** Tabs for body, face, props; a mirror button that actually mirrors.
- **Space switching:** parent, world, head, hand, prop — **with matching, so switching never pops
  the pose** — plus a bake-space tool for when a shot is done. IK/FK matching both directions,
  same no-pop rule.
- **Poses:** a shared pose library with thumbnails, mirroring and blending, so a hit reaction or
  a taunt starts from a known pose instead of a T-pose.
- **Speed:** the rig plays back at real frame rate with the mesh visible, with a low-fidelity
  toggle for when it does not. *"If an animator has to scrub at 12 fps, the rig is failing
  them."*

**Your material:** the LoL rigging and animation toolset served the champion and skins teams
daily; the Blizzard toolset served an 8–12 person animation and art team in the Titan era, where
**the animators came from feature animation** and the bar was set accordingly.

🔴 **[NEED — Te]: your own picker and pose-tool story.** The record says "rigging and animation
toolset" without naming what was in it. **Do not assume a picker existed — confirm it.** Riot
still maintains a Maya animation picker today, so if his toolset included one, saying so is a
direct shared reference with Anthony.

## D8. "Notifies for hit frames — how do you structure them?"

**Beats — authority in data, presentation in notifies, and one tool that keeps them honest:**
- **Frame data** — startup, active, recovery, hurtbox shapes, launch — **lives in a data asset
  per move, owned by design, read by gameplay code on the server.** That is what makes the game
  fair and what makes a skin harmless.
- **Notifies and notify states carry everything you see and hear:** VFX, audio, camera shake,
  hit-stop visuals, trail on/off. **Animation owns those, in the montage.**
- **The tool:** an authoring view showing the frame-data windows over the animation timeline, so
  a designer and an animator look at the same picture. **Validation checks that the active window
  sits inside the animation's length, that a notify state named "active" matches the data
  asset's window, and that both exist for every move. Any drift fails the publish.**
- **The failure mode being designed against:** a hit that connects on a frame the animation does
  not sell, or a skin whose animation is a frame off.

**Your material:** AnimBP fluency including state machines, montages and blend spaces; Control
Rig; C++ that creates and drives Blueprints, which is what a custom notify or Control Rig node
requires.

🔴 **[NEED — Te]: have you built authoring tools for gameplay *timing*, or is this transfer from
rigging craft?** Master open question #5. **Both answers are fine and only one of them is
honest** — if it is transfer, say so: *"I've built the authoring tools; I haven't built one for
frame data specifically, and here's how I'd approach it."*

**Land this:** *"Anything that decides who wins is data. Anything that decides how it looks is
animation."* ⭐ Same sentence carries Blocks E and F on Day 2 — say it here first and it is
established for the rest of the day.

## D9. "Root motion vs in-place for knockback?"

**Beats:**
- **Knockback is gameplay's, so in-place.** In a competitive team game the trajectory has to be
  deterministic and server-authoritative — the arc, the angle, the ring-out **are the game.**
  Root motion would put that inside an animation asset and in replication's hands.
- **Gameplay owns the launch; the animation reacts:** an in-place hit-react reading the velocity
  — blend spaces or Control Rig driving lean and tumble from the actual movement — with an
  additive layer for the character's personality and a recovery timed by frame data.
- **Root motion is still fine where the movement *is* the animation and it is local and
  cosmetic:** a taunt that steps forward, a hub interaction, a cinematic.
- **For authored attacks that carry the character, a hybrid:** gameplay drives the capsule with a
  curve **extracted from the animation at build time**, so the animator authors the feel and the
  server still owns the numbers.

**Your material:** the **Valorant runtime rig in UE4 driving recoil, lean and most first-person
actions**, written before Control Rig existed — the credential that says he has already lived on
the runtime side of this boundary, on a game where weapon feel *is* the game. Plus the honest
replication boundary: he has worked the animation-and-asset side (making sure the parameters an
AnimBP depends on replicate, Blueprint replication, setting assets to replicate over the server)
and **does not claim to design the netcode model.**

## D10. "How fast is a first-pass rig for a prototype?"

⭐ **The binder leaves this blank as "your honest number today." He already has the number, and
it is excellent.**

**Beats:**
- **With a template, hours. Without one, days — which is why the template is the first thing he
  builds.**
- **A first pass from a proxy or blocked model:** guides placed in half an hour, build in
  minutes, proximity skinning good enough to see the pose, export and import by script,
  retargeted from the archetype's animation set so it walks, jumps and gets hit before lunch.
- **What it deliberately lacks:** hand-finished weights, correctives, a face beyond a jaw and
  eyes, props.
- **Why it matters:** a designer can put a new hero idea in a playtest the same day and an
  animator can start blocking without waiting for the model. **The final rig replaces it without
  anyone re-doing work, because the deformation skeleton is the same from day one.**

**Your material:** ⭐ **the Riot rapid-prototyping cadence, as an institutionalized schedule:
modeling half a day to a day, rigging half a day, animation two days — a run and an attack, in
game, in roughly 3.5–4 days.** Gray-model quality on purpose; the point was a playable answer,
not a finished one, so design and the AD could *play* the character while real asset work
continued in parallel. **Give the whole cadence, not just the rigging half day** — the number
that impresses is the 3.5–4 days to playable, and it is the best single story in the profile for
a playtest-driven studio.

## D11. "How do you take feedback that says your rig is slow, or wrong?"

**Beats — gratefully, and then with a profiler:**
- **The rig is a product and the animator is the customer.** *"It's slow" is a bug report, not an
  insult.*
- **Sit with them and watch.** Half the time "slow" means something specific: the face rig
  evaluating while they animate the body, a deformer that should be a toggle, a picker missing
  the control they use most. Maya's profiler tells him the rest.
- **A fix with a date, and a low-fidelity mode in the meantime** so they are not blocked.
- **Close the loop:** the change goes in the changelog, they hear it from him, and he asks
  whether it is actually better.
- **"Wrong" is the same process with a paint-over instead of a profiler.** *"I'd rather an
  animator tell me the rig fights their pose than quietly work around it for a year."*

**Your material:** whole-game profiling depth (RenderDoc, Nsight, Unreal Insights, per-tick and
long-running game-logic work) is unusual for a rigger and it means "slow" gets measured, not
argued. Blizzard's animators came from feature animation and set the bar; Riot's champion team
was 5 direct reports he grew into senior and lead roles.

🔴 **[NEED — Te]: one time you were wrong about your own rig, and what you changed.** Anthony is
listening for whether Te serves animation direction or fights it, and this is the question where
that shows.

## D12. "Give me one deformation bug that shipped, and what you changed."

🔴 **GAP — this one is entirely his, and it is the highest-value answer in the block. Javier will
ask some form of it.**

**The shape a Bungie rigging lead wants:**
1. **The bug**, specifically — a shoulder collapse at an extreme pose in a shipped skin, a scale
   pop when a space switched, a corrective firing on the wrong axis on one LOD.
2. **Why it shipped** — the honest root cause. Nobody looked at LOD2 at that pose; the skin's
   weights were transferred and never validated; the corrective was authored on the base and not
   re-checked on the variant.
3. **What changed** — the validation or review step that now catches it: a pose-battery render
   for every LOD on every skin at publish, a weight diff against the base with a threshold, a
   checklist item that is now a script. **And the number: it never recurred across N skins.**

**The lesson to say out loud:** *"I don't trust review to catch what a script can catch. Humans
review appeal; scripts review everything else."*

**[NEED — Te]: the real bug.** Twenty years of shipped characters across EA, Blizzard, Riot,
Tencent and Star Atlas means this story exists. **Without it, this answer is a framework, and
Javier will notice the difference immediately.**

## Ask them

**Javier:**
1. What did the rig/animation contract look like at Bungie, and what would you change for a
   stylized fighter on Unreal?
2. How much of Destiny's rigging toolset was portable to Marathon, and what did the engine change
   cost you?
3. What does animation need from tech art in the first 90 days here that isn't in the job
   description?

**Anthony:**
1. What do animators complain about most in Unreal today?
2. Keyframe vs mocap for a comedic fighter — where did Destiny and Marathon land, and what would
   you do here?
3. What does "feature-quality character animation within real-time constraints" mean to you, in
   bones and frames?

---

# Still open — Block D

| # | Question | Where it bites |
|---|---|---|
| 1 | **IK Rig / IK Retargeter · Skeletal Editor · Nanite skeletal · Mutable · ML Deformer — which are actually held?** | D1, D4, and C6 / E6 |
| 2 | The module system's name, and one thing you'd never do again | D1 |
| 3 | The model-changed-after-200-animations war story, with the number after | D2 |
| 4 | **Squid Validator — what is it?** | D6, and it may be the loop's best artifact |
| 5 | Did validation tooling ever run in CI, or local / at-publish only? | D6, E1, E5 |
| 6 | Your own picker and pose-library story — did the LoL toolset include one? | D7 |
| 7 | Have you built authoring tools for gameplay *timing*? | D8, F1, F3 |
| 8 | One time you were wrong about your own rig | D11 |
| 9 | **The deformation bug that shipped, and the validation added after** | D12 |

**Bring to this room:** 2–3 war stories with numbers, per Javier's dossier — rig rebuild time
before and after tooling, skin retarget throughput, and the deformation bug. **Two of the three
are still [NEED].**

**Study before Sep 10:** Bungie's GDC 2015 *Tools-Based Rigging in Destiny* (Javier's lineage and
vocabulary) · Riot's GDC 2017 *Creating LoL Champions* and GDC 2024 *Technical Art as a Service*
· the five Unreal items in the table above, at least far enough to say honestly what he has and
has not used.

---

# PART TWO — Teardown drills (built 2026-09-02)

**Source material: three live-project teardowns Te produced 2026-09-02**, read out of a running
UE 5.8 editor over MCP:

- [Mannequin Animation Teardown](https://claude.ai/code/artifact/3ed5353c-1e7d-4357-a37d-86ded11c60c1) —
  ABP_Unarmed, two state machines, CR_Mannequin_FootIK, the blendspace dead zone
- [Twin-Stick Gameplay Teardown](https://claude.ai/code/artifact/b19a7a7b-645d-4db8-a522-3be20d13bc6a) —
  13 Blueprints, BPI_Twinstick interface, StateTree AI, nine verified defects
- [Inside the Game Animation Sample](https://claude.ai/code/artifact/0e061ab2-b8f1-4957-9f95-5fe408783071) —
  Motion Matching: ABP_SandboxCharacter, 4 schemas, 32 databases, choosers, traversal, four
  verified defects. **The currency proof: stock ABP vs Motion Matching is the same job a
  generation apart, and he has both open in the editor.**

**How to use this:** same drill as the other practice files — answer out loud before reading
the beats, score 1–4 on specific · structured · shaped to their game · humble-confident ·
under 2 minutes. These questions differ from the other files in one way: **every answer can
end on a concrete example you inspected this week**, which is the strongest possible form of
"talk about your own hands."

**The meta-story these teardowns carry** (usable in Blocks B, D, and E): Te audited a live
Unreal project by driving the editor with agent tooling over MCP — graph structure, CDO
defaults, transition rules, component bindings, all pulled from the running editor and
verified, nothing modified. That is the AI-framing proof in action: *the tool did the
reading; the judgment calls — what's a bug, what's dead weight, what predates current
practice — are his.* One sentence, then back to craft.

---

## Block D — Rigging & Tech Art (Javier Burgos + Anthony Partridge, Sep 10, 10:00)

These two graded rigging at Bungie for 18 years. The mannequin teardown is the drill
material because it is exactly the artifact a senior TA produces when handed an unfamiliar
rig: read it, map it, find what's broken, know what's current.

### D-T1. "Walk me through how you'd structure a locomotion AnimBP."

**Strong answer contains:**
- The shape from the teardown: inner locomotion state machine (Idle · Walk/Run) → **Save
  Cached Pose** → outer machine (Locomotion · Jump · Fall · Land) consuming the cache → slot
  → foot IK → output.
- *Why* the cached pose: the inner machine evaluates once and is consumed by reference,
  instead of nesting graphs — cheaper and debuggable.
- Close with where he'd deviate: thread-safe update from day one, inertialization as the
  default blend (see D-T4/D-T5).

### D-T2. "Deliberate jump and walking off a ledge both mean IsFalling goes true. How do you play different animations for them?"

**Strong answer contains:**
- Transition **priority plus a discriminating condition**: Jump at priority 1 requires
  `IsFalling && Velocity.Z > 100` (an upward launch); Fall Loop at priority 2 tests bare
  `IsFalling`. A jump wins the race; a ledge walk-off fails the Z test and falls through.
- The trap he found: two exits at the **same** priority resolve by declaration order —
  fine until someone adds a third. Naming that failure mode is what reads as senior.

### D-T3. "An animator reports the character moonwalks when retreating while aiming. Go."

**Strong answer contains:**
- A diagnosis path, not a guess: check what feeds the blendspace axes. In the teardown,
  `GroundSpeed = VectorLengthXY(Velocity) / 600` — a **magnitude, never signed** — feeds the
  Forward axis. Y lives in 0–1, so all six samples authored below the midline (Walk_Bwd,
  three Jog_Bwd, two rear diagonals) are unreachable. Retreat plays the forward jog.
- Why it shipped unnoticed: the orient-to-movement character never moves backward relative
  to facing; only the strafing character exposes it.
- The fix: feed Y a **signed** value, `dot(ActorForward, normalize(Velocity)) * speedRatio`.
  The samples are already authored; only the wiring is missing.
- This is the single best story in the bank: symptom → instrument → root cause → one-line
  fix → why testing missed it.

### D-T4. "Standard blends or inertialization? When and why?"

**Strong answer contains:**
- The teardown found all eight transitions on `TLT_StandardBlend`, no inertialization
  anywhere — fine as authored, but predates current practice.
- The mechanics: a standard blend cross-fades **two evaluating poses** (double cost, and an
  interrupted transition restarts ugly); inertialization blends **from pose velocity**, one
  evaluation, graceful interruption, less foot-slide.
- The migration is cheap: flip the transition's Logic Type, add an Inertialization node.

### D-T5. "Your AnimBP update runs on the game thread. Does that matter?"

**Strong answer contains:**
- At one character, no. At crowd counts, yes: `Event Blueprint Update Animation` serializes
  on the game thread; the modern pattern is **Blueprint Thread Safe Update Animation plus
  Property Access**, unlocking worker-thread evaluation.
- For a graph the size of the teardown's it's a near-mechanical port — which is the answer's
  point: he knows the cost, the fix, and that it's cheap enough to just do.

### D-T6. "Where does foot IK belong — in the AnimGraph or a post-process AnimBP?"

**Strong answer contains:**
- The teardown's setup: Control Rig node **inline as the last AnimGraph node**, no
  post-process ABP on either mesh. Works, but the IK doesn't apply to anything else driving
  those meshes (Sequencer, other ABPs) — a post-process ABP would.
- The gate he found and liked: `ShouldDoIKTrace` wired to **NOT(IsFalling)**, alpha hard 1.0.
  Tracing switches off the frame you leave the ground; the gate is the boolean, not a blend.
  Tradeoff to name: a hard gate can pop on the transition frame where a short alpha blend
  wouldn't.

### D-T7. "How would you bring a set of weapon animations into this without one AnimBP per loadout?"

**Strong answer contains:**
- The teardown found ~30 orphaned Pistol/Rifle sequences — imported, zero referencers, no
  consumer. That is precisely the **Linked Anim Layer** case: one base graph per character,
  an Anim Layer Interface, weapon layers linked at runtime.
- Bonus depth: contrast with the montage route (the one montage in the project is itself
  orphaned, and `DefaultSlot` is plumbed but silent — correct placement, zero users).

### D-T8. "What would your rig/asset validation actually check?"

Their JD-adjacent question — Javier's Destiny toolset lived and died by validation.
**Strong answer contains, drawn from real finds:**
- Unreachable blendspace samples (six of seventeen dead).
- Orphaned assets with zero referencers (the weapon sets, CR_Mannequin_Procedural).
- Naming hygiene that breaks tools: the `"L Leg IK Mode "` variable with a **literal
  trailing space** — harmless until something matches on name.
- Coupled constants: `RunningSpeed` (600) silently mirrors `MaxWalkSpeed` — retune one
  without the other and normalization breaks. A validator should assert the linkage.
- The principle: validate the things a human reviewer can't see in a viewport.

---

## Block D supplement — Motion Matching (Game Animation Sample)

The binder's currency risk (console-shipping recency, "has he kept up") dies in this section.
Motion Matching is the modern answer to the state machines Javier graded for 18 years, and Te
can compare both implementations from the same week of hands-on reading. **The frame for every
answer here: "the stock mannequin ABP and the Game Animation Sample do the same job a
generation apart — here's what actually changed."**

### D-M1. "State machines or Motion Matching — how do you decide, and what changes?"

**Strong answer contains:**
- The headline from the teardown: `ABP_SandboxCharacter` has **31 graphs and zero state
  machine nodes**. Selection became search: predicted trajectory → chooser picks databases →
  motion matching returns a pose → everything after is correction (lean additive, aim offset,
  dead blending, offset root, leg IK).
- The tradeoff in numbers: one 17-sample blendspace became **~600 clips across 32 databases**.
  Motion Matching buys quality with content volume and memory; a four-state character doesn't
  earn it.
- Close on the stock-ABP comparison table: same job, generation apart — he can rattle off the
  per-row differences because he read both this week.

### D-M2. "What is a Pose Search schema actually doing?"

**Strong answer contains:**
- A schema is the **cost function** — which bones and trajectory samples are compared, and
  their weights. Four schemas in the sample are four different definitions of "similar":
  Stop weights trajectory **4×** so matching locks onto the deceleration curve; Jump is the
  only schema that **keeps Z** because it needs the vertical arc; Traversal samples the
  `attach` (ledge contact) bone at weight **15**, an order of magnitude above everything —
  matching is dominated by where the hands land.
- The detail that reads as real hands-on: **none of the schemas enable mirroring** — the
  library ships explicit left/right clip pairs instead.

### D-M3. "How does the character steer smoothly toward where it's going?"

**Strong answer contains:**
- `GetDesiredFacing()` is the predicted trajectory sampled **0.5s ahead** — the character
  turns toward where it *will be*, not where it is. Trajectory is 30 history + 15 prediction
  samples at 0.1s, a 1.5s lookahead, collision-projected onto the floor.
- The structural insight from the teardown: orientation warping and steering run **inside the
  blend stack, per candidate clip**, before blending — so corrections never fight the blend.
  A second steering pass exists only for databases tagged `TurnInPlace`.

### D-M4. "How would you LOD motion matching content?"

**Strong answer contains:**
- The sample's answer: a chooser reading a cvar routes to Dense or Sparse database tables of
  identical structure. The reduction is **not uniform**: pivots go 136 → 42 clips (whole turn
  families dropped) while loops barely change (16 → 14), and everything outside locomotion
  points at the same Dense assets in both sets.
- The principle: LOD buys back **fine directional coverage**, not locomotion fidelity — cut
  the combinatorial library, keep the core loops.

### D-M5. "Is the Game Animation Sample the reference implementation you'd copy?"

**Strong answer contains:**
- The finding that proves he read it rather than watched a talk: **it is not thread-safe.**
  `BlueprintThreadSafeUpdateAnimation` is unimplemented; the whole pipeline, including
  trajectory generation with world traces, runs on the game thread — Epic's flagship sample
  skips the pattern Epic recommends elsewhere.
- The judgment: copy the architecture, not the homework — port the update to thread-safe +
  Property Access before shipping it at scale. (Pairs with D-T5; together they show he knows
  the pattern *and* checked whether the reference follows it.)

### D-M6. "Walk me through the traversal system."

**Strong answer contains:**
- Jump is a **fallback, not a jump button**: ground jump probes for mantle/vault/hurdle
  first (trace scales 75→350cm with speed), classifies by front ledge / back ledge / back
  floor, and only falls through to `Jump()` when the probe fails.
- The division of labour worth quoting: **the chooser filters only on action type and
  returns an array; motion matching picks the clip** within it on pose and trajectory cost.
  Category by rules, selection by search.
- The warping pipeline: an anim modifier bakes a `Distance_From_Ledge` curve onto every
  traversal montage offline; at runtime it places the motion-warping targets. Offline
  baking making runtime warping cheap is a pattern from his own pipelines.

### D-M7. "Where does 'state' live when there's no state machine?"

**Strong answer contains:**
- In **predicates computed from the trajectory**, nowhere else: IsMoving, IsStarting
  (future speed ≥ current + 100), IsPivoting (≥60° orient / ≥40° strafe), ShouldTurnInPlace
  (≥50° yaw drift at the moving→idle edge), landing split at |Vz| = 700.
- Value providers are **pure functions bound via Property Access** — blend time, interrupt
  mode, offset-root half-lives all context-dependent. State didn't disappear; it moved from
  nodes into data the search and the pins consume.

---

# PART THREE — Where Epic is taking rigging (added 2026-09-02)

**Source:** *"Build It in Engine: Modern Rigging with Control Rig & Dataflow"* — Unreal Fest
Chicago 2026, Chase Cooper and Jim Van Allen (https://www.youtube.com/watch?v=wmC4S3Woj5I),
plus the UE 5.8 release notes and Dataflow/Modular Control Rig/ControlRigDynamics docs.

**Why this section exists:** Javier's mental model is Bungie's GDC 2015 *Tools-Based Rigging
in Destiny* — an object-oriented Python toolset that *constructs* rigs procedurally. Dataflow
is that exact philosophy moving into the engine: skeleton, binding, and skin weights becoming
**procedural graph outputs instead of frozen Maya exports**. Te has spent twenty years
building the Maya version of this idea. That is the frame for every answer here: *"this is
the pipeline architecture I've always built, changing address."*

**The one-sentence thesis, in Te's mouth:** Epic is turning rigging from an imported asset
into a procedural in-engine system — and Dataflow is the bigger story than Control Rig,
because it makes the thing *feeding* Control Rig (skeleton, weights, geometry relationships)
procedural.

### D-C1. "What's your read on where Epic is taking rigging?"

**Strong answer contains:**
- The pipeline inversion, stated crisply: the traditional flow (Maya: skeleton → skin →
  clean weights → rig → FBX → engine) versus the emerging one (mesh → **Dataflow** generates
  skeleton and weights → **Control Rig** as the behavior layer → **Control Rig Dynamics**
  for secondary motion, all in-engine).
- The architectural point: skeleton + weights stop being immutable imported data and become
  **regenerable outputs of a recipe** — the rigging recipe becomes the asset, the way his
  Maya toolsets already treat guides as the asset and rigs as build products.
- The Houdini framing: Dataflow is occupying the role a Houdini procedural graph occupies,
  not the role of a Maya skeleton editor.

### D-C2. "Would you rig in-engine today?"

**Strong answer contains:**
- A clean **no for hero characters, yes for prototyping** — with the receipts: Modular
  Control Rig is documented Experimental, several Dataflow skin-weight nodes are
  Experimental, and ControlRigDynamics lives under `/Plugins/Experimental/`. A mature Maya
  pipeline still wins a hero rig on quality and iteration speed.
- The senior nuance: "experimental" is a reason to **prototype now, not adopt now** — the
  studio that has the Dataflow recipe working when it goes production-ready owns a real
  advantage, and prototyping it costs one TA-week, not a pipeline bet.
- One caution he can volunteer: 5.8's runtime Dataflow evaluation does **not** mean
  runtime autorigging — the skeletal-authoring workflows are still editor/asset workflows.

### D-C3. "Where does procedural skeleton and weight generation actually pay off?"

**Strong answer contains:**
- **Families of assets, not one-off heroes** — and he has shipped this exact answer twice:
  the Microsoft **RBF clothing system that auto-fit every garment across all 14 Xbox Avatar
  proportions** (N assets, one procedural recipe, killed the art team's biggest bottleneck),
  and the Series **Avatar Creator** (generated meshes that need rigging nobody hand-authored).
  Dataflow's target list — creatures, trees, crowds, generated assets — is the same problem
  class.
- The math that sells it: hand-skinning is O(N) in meshes; a recipe is O(1) plus corrections.
  His Avatar Creator took avatar creation from **over a week to roughly 5 minutes** — that's
  what "the recipe is the asset" buys.

### D-C4. "Modular Control Rig versus how you build modular rigs in Maya?"

**Strong answer contains:**
- The mapping: Modular Control Rig's assemble-from-modules model (arm, leg, spine, tail →
  complete rig) is the same architecture as his **Blizzard modular rigging components**, the
  **Star Atlas modular toolset covering all characters and vehicles**, and mGear's guide
  system (he contributed to **mGear 3.0**). He can compare module contracts, connection
  points, and where monolithic graphs break down, from having owned both styles.
- The combination that matters: procedural skeleton (Dataflow) + procedural rig assembly
  (Modular CR) = a real **autorigging framework** in-engine — the thing his Maya frameworks
  do, natively where the game runs.

### D-C5. "Secondary motion: AnimBP physics nodes or Control Rig Dynamics?"

**Strong answer contains:**
- Today's answer from his claimed stack: Anim Dynamics, Rigid Bodies, and Cloth in the
  AnimBP, tuned per budget — that's what ships.
- The direction: ControlRigDynamics attaches **simulation primitives to rig elements**
  (particles, colliders, constraints, cone limits, force fields, damping, simulation-space
  controls) so a tail, ears, antenna, or cable is rigged, constrained, and simulated in one
  authoring environment instead of split across rig and AnimBP.
- The judgment call: authoring locality is a real win for animator iteration; the open
  questions are runtime cost and the Experimental flag — same prototype-don't-adopt posture
  as D-C2.

### D-C6. "What would you prototype in your first 90 days here?"

**Strong answer contains:**
- A concrete offer shaped to their studio: a one-week spike on **Dataflow → generated
  skeleton → auto weights → Modular Control Rig** against one of their stylized characters
  or props, measured against the Maya path on time-to-first-pose — exactly the fixed-budget
  prototyping cadence from his Riot years (rig in half a day, playable in four).
- Why them specifically: a small team with **no character TA yet** benefits most from
  recipes over head-count — every procedural stage is capacity they don't have to hire.
- *(Cross-links B1's 90-day plan and D6's "what would you build first here.")*

## Control Rig depth — from Epic's 5.6 Rigging Workshop

**Second source (added same day):** Epic's five-day *"Rigging in UE: Control Rig Workshop"*
(5.6-era, on the Epic Developer Community) — Day 1 fundamentals/James Burton · Day 2 limbs/
Ferris Webby · **Day 3 spline spine/Jeremie Passerin** · **Day 4 Deep Dive Modular Rigging/
Matt Ringot** · Day 5 advanced (deformers, pose drivers, physics, Python) · Q&A.

⭐ **The hook nobody else in the room has: Day 3's instructor, Jeremie Passerin, is the
creator of mGear — the Maya framework Te contributed to on the 3.0 team.** Epic hired the
modular-rigging philosophy Te already works in. One sentence, delivered casually, and the
"can he do this in Unreal?" question inverts: the Unreal curriculum is teaching his school.

### D-C7. "Explain Control Rig's evaluation model to a Maya rigger."

**Strong answer contains:**
- The translation he can make credibly in both directions: Maya thinks
  `control → constraints/nodes → joint` in a dependency graph; Control Rig is an **explicit
  evaluation model** — Construction Event builds the hierarchy, **Forward Solve** runs
  controls → bones every frame, **Backward Solve** runs bones → controls.
- Why Backward Solve earns its keep: it's what makes baking animation onto controls,
  retargeting onto a rig, and layering edits over mocap tractable — the direction Maya
  riggers rarely author explicitly.
- The habit shift that matters at production scale: functions, arrays, and loops over
  hierarchy items instead of per-joint wiring — `BuildLimb(upper, mid, end, side, axes)`
  as a graph function, which is exactly how he writes Maya autoriggers in Python.

### D-C8. "Walk me through a production limb in Control Rig."

**Strong answer contains:**
- The architecture, not the IK lesson: one reusable limb function parameterized by side and
  axes, driving FK/IK with pole vectors, **twist extraction and distribution**, mirrored
  left/right from the same logic instead of four hand-built chains.
- The battle-scar detail that reads as real: twist behavior is version-sensitive — the
  workshop's own Day 2 material produces wrong twist offsets when followed on a newer
  engine version, which is why rig construction logic needs validation, not faith.
  (Loops back to D-T8's validator answer.)

### D-C9. "How would you rig a variable-length spine, tail, or tentacle in Control Rig?"

**Strong answer contains:**
- The Day 3 pattern, which is proper procedural construction: collect control transforms →
  **Spline From Points** → loop over the bone array setting each transform from the spline
  at its normalized ratio. Bone count becomes a parameter, not a rebuild — the same rig
  logic serves a 4-bone stylized spine and a 40-bone tentacle.
- Why this matters for *their* game: stylized creatures and exaggerated proportions are
  where fixed-count rigs die; ratio-driven distribution is how one system covers the roster.
- His grounding: this is the pattern his modular Maya toolsets use for variable chains —
  Control Rig is the same idea with the evaluation model made explicit.

### D-C10. "What makes a rig a framework instead of a one-off?"

**Strong answer contains:**
- The Day 4 (Matt Ringot) answer: **modules that carry their own metadata** — side, type,
  color, hierarchy relationships, set during Construction — so the system reads
  `Module.Side = Left` instead of parsing `L_` name prefixes. The rig describes itself;
  tools stop guessing.
- His twenty-year receipt: naming-convention parsing is exactly the fragility his Maya
  frameworks evolved away from, and the trailing-space variable find (D-T8) is what
  happens when tools match on names.
- The studio-library vision he can sketch: Studio_Arm / Studio_Spine / Studio_Tail /
  Studio_Weapon modules as an Unreal-native mGear-style component library — assembled per
  character, versioned as a kit, usable by a vendor. (For a studio with no character TA,
  the kit *is* the discipline.)

### D-C11. "Where does deformation live in modern Unreal?"

**Strong answer contains:**
- The layer cake as of 5.6+: skinning is no longer the final word — **pose drivers,
  corrective morphs (sculptable in the Skeletal Mesh Editor), deformer graphs, and
  Control Rig Physics** stack on top, the way skinCluster + correctives + deformers stack
  in Maya.
- The personal anchor: pose-driven correction is RBF territory, and his Microsoft RBF
  clothing system is a shipped, quantified pose-driven deformation story — same math, new
  host.
- Physics in the rig (5.6 experimental, extended in 5.8 as ControlRigDynamics per D-C5):
  tails, ears, belts, and accessory chains authored where the rig lives instead of split
  into a separate system.

### D-C12. Study plan before Sep 10 (not a question — the watch order)

Given seven days and his background, **don't watch 10+ hours linearly**:
1. **Day 4 (Modular Rigging) — everything.** Highest-value hour for this room and for D-C10.
2. **Day 5 (Advanced) — everything**, priority: deformers → pose drivers → physics → Python.
3. **Day 3 (spline spine) — watch closely**; it's the procedural-construction pattern.
4. **Day 2 — at 1.5–2×** for function architecture, axes, mirroring, twist only.
5. **Day 1 — selectively**: Construction Event · Forward/Backward Solve · functions. Skip
   editor navigation.
The 5.6 workshop is the prerequisite architecture for the 5.8 Dataflow direction (D-C1–D-C5):
first the rig became procedural, now the skeleton and weights feeding it are following.

---


## 🔴 Boundaries for this bank

- **The teardowns are of Epic's UE 5.8 content** (Mannequins, Variant_TwinStick, the Game
  Animation Sample). The claim is *"I audited and diagnosed this"* — never *"I built this."*
  The findings and the method are his; the projects are Epic's.
- **The MCP/agent-tooling story stays one sentence** unless asked. In Javier's room the
  headline is the rigging judgment, not the tooling; the four Bungie-adjacent interviewers
  just lived through June 2026 and the AI line must stay *"the tool read, I judged."*
- Read-method caveats to volunteer if pressed on exact wiring, same honesty rule as the
  Chaos Cloth caveat: StateTree internals were read visually (no text export) · in the Game
  Animation Sample, per-pin Property Access bindings and chooser per-row results aren't
  reflection-readable, so some attachments are signature-matched or inferred from filter
  columns, with numbers cross-checked against raw node data.
- **Motion Matching claims stay inside the record**: `technical_programming.md` already
  supports Motion Matching / Lyra / Game Animation Sample familiarity, and this teardown
  deepens it — but shipping a Motion Matching title is not claimed anywhere. "I've torn it
  down to the schema weights" is the true, strong version.
- **Part Three is talk-and-docs knowledge, not hands-on** — Dataflow does not appear in
  `source-profile/` and no Dataflow claim goes in any document or answer beyond "I've
  studied the direction and here's my read." The honest strong version is the D-C6 offer:
  *"I'd prototype it in week one."* If Te runs the prototype before Sep 10, that changes —
  record it in `source-profile/` first, then upgrade the answers. Node names and
  experimental flags in Part Three come from the talk summary and Epic's docs;
  **spot-verify in the open 5.8 editor before quoting specifics in the room.**
  Control Rig itself IS hands-on in the record (master: Animation Blueprints, Control Rig,
  runtime rigging) — D-C7 through D-C11 are answered from real experience plus the
  workshop's architecture; only Dataflow and the not-yet-watched workshop days stay at
  "studied" level. Workshop facts (day/instructor assignments, the 5.6→5.7 twist bug, the
  Jeremie Passerin Day 3 attribution) came in via a secondhand summary — the mGear
  connection is safe (his own contribution is first-hand), but **skim the actual Day 3/4
  videos before claiming anything specific about their content in the room.**
