# Sheet 3 — Product Alignment (Block C, M.E. Chung + Shiek Wang)

**Sep 9, 3:00–4:00 · session 3 of 6, last of Day 1.** M.E. Chung (founding designer, formerly
Creative Director of the Bungie incubation project) **and** Shiek Wang (Art Director).

**How to use this:** answer out loud before reading the beats. Score 1–4 on: specific ·
structured · shaped to *their* game · humble-confident · under 2 minutes.

---
## ⭐ The two people, and why the room is really one question

**M.E. Chung** — Cyberathlete Professional League community director → Crystal Dynamics (Tomb
Raider core movement) → 2K Marin (BioShock 2 multiplayer) → 343 (Halo 4 social systems) →
Bungie 2011–2024, *"building the shared-world part of Destiny"*, Destiny 2 Social Lead (clans,
Guided Games), then Creative Director of the incubation project — **very likely the creative
lead of this game.** Their clan design ran on the Super Bowl ring analogy: *"the people taking
care of the grass on the field get a ring too."* Community-first, kind, anti-toxicity. Recent
posts about the industry are openly generous. **The studio mission is literally their career.**

**Shiek Wang** — 28 years at Bungie: Halo CE concept artist → Halo 2 Lead 3D & FX → Halo 3/ODST
3D Art Lead → Destiny Character Art Lead → Destiny Art Director → Supervising AD on Marathon →
teamLFG. **He posted this req. He is the AD Te would partner with**, and he is also currently
hiring a 3D Character Art Lead who has done stylized characters. A character artist turned AD:
silhouette, proportion and personality-in-the-model are his native language. He builds a whole
expansion's look from a single image. Works nimble — Photoshop, a small Wacom, paint-overs,
ShotGrid reviews. His words: *"You gotta take care of your peeps before you can tackle a AAA
game"* and *"Don't be slimy, use your real talent and let that speak for itself."*

> **M.E. asks: does he get the fantasy, and will he serve social play, not just combat?**
> **Shiek asks: can he make my look happen on UE5 without me becoming a rendering engineer?**

Both are really asking the same thing: **will this person make our vision real without taking it
over.**

## 🔴 Landmines in this room specifically

- ⛔ **AI-generated imagery is radioactive here.** Marathon shipped through an art-plagiarism
  controversy in 2025 and artist sentiment is raw. Shiek lived it. **Never lead with AI, never
  show generated imagery, and never volunteer the Series work in this session.** If asked, one
  sentence: *"I keep artists as the authors. I use ML in the boring middle — retargeting,
  cleanup, batch variants, QA — never for the drawing."* Then stop. The longer, measured version
  belongs to Kris ([sheet-1-origin-story.md](sheet-1-origin-story.md) § B7).
- ⛔ **Do not posture as an art director.** He is the AD. Te builds the system the AD drives.
- ⛔ **Do not call the game a LoL clone.**
- ⚠️ **Substance Painter is a required skill on this JD** and may surface here. The honest,
  strong framing: production exposure from the tech-art side going back to the Allegorithmic
  era, before Adobe bought them; **"quite a bit" of Designer**, working-user level in Painter;
  **built and managed the team's shared smart-material library** and wrote small tools around
  the workflow. **Tech art enables the Substance workflow; character and environment artists
  author in it.** ⛔ Never claim power user; he does not author hero materials.

---

# M.E. Chung — the fantasy and the social layer

## C1. "What makes a character feel like it belongs to a player?"

**Beats — three things, and tech art has a hand in all of them:**
- **Expression.** Skins, colors, emotes, a signature idle, the way they taunt. That means a
  customization pipeline that does not break the rig, and **shared skeletons so an emote a
  player bought works on the hero they main next season.**
- **Consistency.** The character is the same person in the match, in the hub, in the victory
  screen and in a friend's replay. That is a skeleton and animation-sharing decision *and* a
  look decision: the hub and the arena should render the same face the same way.
- **Small truths.** The idle that changes when they have been standing with a friend; the
  reaction when a teammate saves them. **Cheap if the rig and animation system were built for
  layers and additives from the start, expensive if bolted on.**
- **Close on their game:** the hub avatar and the combat hero should share as much as possible,
  so every expression a player earns shows up everywhere they are.

**Your material:** ⭐ **Riot's skins economy was the belonging economy, and he built the pipeline
under it** — Lead Character TA for the champion *and skins* teams, the original Maya rigging and
animation toolset, Darius (#87) the first champion through it and every champion since. Plus
**three maxed League accounts**: a decade-plus as a long-term player of a game he also built
pipeline for.

⚠️ **The player credential only works attached to a pain point.** Stated alone it is a playtime
brag. Attach it to something a long-term player actually feels — an emote that does not read at
distance, a skin that changes how a champion reads in a fight — and it becomes an argument.
⛔ **Never use it to critique Riot.** He helped build that pipeline.

**Land this:** *"Belonging is a pipeline property. If the skeleton isn't shared, the emote a
player paid for stops working the season they switch heroes, and that's a broken promise."*

## C2. "How does tech art help two friends have a hilarious moment?"

⭐ **This is the mission question in disguise. Do not answer it with "we'll add funny
animations."**

**Beats — comedy is timing, clarity, and surprise from systems combining:**
- **Timing.** Hit-stop, squash, overshoot and recovery must be tunable by designers and
  animators **without re-exporting** — the rig and animation system expose them as data. *"A
  bonk that lands on frame six every time is funnier than one that drifts."*
- **Clarity.** Both friends have to see the same thing. Silhouettes that read from the high
  camera, reactions big enough to be a shared moment, VFX that says what happened rather than
  decorating it.
- **Surprise from systems.** Physics-driven ragdoll blends, a stretchy grab that works on any
  character because the skeletons are compatible, emotes interruptible by getting hit. That is
  rig contracts and AnimBP architecture, decided early.
- **The hub specifically:** emotes and avatar verbs that work across the whole roster, so the
  joke lands no matter who your friend is playing.

**Your material:** ⭐ **squash and stretch was native to the League champion rigs**, including a
**stretchy-arm setup built at the minimum viable bone count** to get a stretching limb inside
the game's budget — the cartoon feature and the performance ceiling solved as one problem.
**Blizzard's Titan/Overwatch rigs were full squash-and-stretch and the animators came from
feature animation**, so the rig system had to meet a feature-animation bar inside game
constraints. And *The Simpsons Game* at EA: comedic, cartoon, shipped.

⚠️ Do not let the Valorant credit imply realism-only. **The comedic range is real and it spans
three studios.**

🔴 **[NEED — Te]: one systemic-moment example**, even from a personal prototype. M.E. will want a
story, not only a framework. The **dual-stick Smash TV prototype and the kaiju game** he has been
building since July are legitimate answers if something emergent happened in them.

## C3. "Tell me about a design idea you got into a game through tooling."

🔴 **GAP — this must be his real story and the binder leaves it as a template.**

**The shape:** the idea → why tooling was the path → what shipped → what he would change.

**Strongest candidates from the record, his to choose:**
- ⭐ **The Riot rapid-prototyping cadence.** A deliberate fixed budget — modeling half a day to a
  day, rigging half a day, animation two days — so a new character had a run and an attack in
  game in **roughly 3.5–4 days**, gray-model on purpose. **Design and the art director could
  play the character while the real asset work proceeded in parallel.** That is precisely
  "getting design ideas into the game through tooling," it is institutional, and it is the best
  possible answer for a studio that builds through playtests.
- **Tencent monster pathfinding.** Partnered with engineering on monster pathfinding to define
  movement and game feel — an art/engineering hybrid contribution where the tech artist shaped a
  design outcome.
- **The Maya↔Unreal environment tool** at Riot: bidirectional, round-trip safe, and it placed
  essentially every object in the environment. A world-building idea made testable.

**[NEED — Te]: which one, and the iteration number.** *"The version that shipped was the fourth
one, which nobody would have found by hand"* only works with a real N.

**Land this:** *"My tools exist so a sketch on Monday is playable on Tuesday, and the person with
the idea is the one who gets to test it."*

## C4. "How do you disagree with a creative director?"

⚠️ **Shiek is sitting right there.** This answer is being auditioned, not just evaluated.

**Beats — early, in private, with evidence and options:**
- **Early**, because a wrong direction compounds through every character.
- **In private**, because a creative director's job is holding a vision under pressure, and
  public argument makes people defend instead of think.
- **With evidence** — a prototype, a capture at the game camera, a cost estimate — because taste
  against taste is a coin flip and **prototypes end arguments.**
- **With options**, because *"no" is not a plan*; three ways to get the feeling you want, each
  with a cost, is.
- **Then commit.** The team hears the decision and the reasoning from him, not a shrug. If new
  evidence appears — a playtest, a perf capture — he brings it back once, cleanly, and lets the
  director decide again.
- **The line that wins the room:** *"whether a character is funny is the director's call;
  whether it costs three milliseconds is mine."*

🔴 **[NEED — Te]: the real case.** Same gap as B8. **It must end in commitment, not vindication.**

---

# Shiek Wang — the look

## C5. "Describe the look you'd build for a whimsical comedic hero game on UE5, and how you keep it at 60 on PS5."

⭐ **The differentiator question of the entire loop.** Per the binder's own read: nobody at the
studio currently owns "make the AD's stylized look real on UE5." This answer is the job offer.

**Beats — start from his image, not from a technique:**
- **His image first.** Whatever the one painting is that the look is built from, the first job is
  to name its rules: how flat the base colors are, how many tones the shadow has and what color
  it turns, how much rim, whether edges are lines or value breaks, how the ground recedes so
  characters pop from the high camera. **Those rules become the kit; every technique decision
  follows from them.** *(He built Rise of Iron's whole look from a single image — this is his
  own method handed back to him.)*
- **Then the decision tree, with costs, honestly:**
  - **Material-level stylization on the deferred renderer** — ramped lighting driven by the main
    light, artist-controlled tint, rim and terminator softness; environments on a stylized-PBR
    master with painterly textures and a controlled light rig. Cheapest, most robust, works
    today, no Lumen dependency. **This is where he would start, because it ships.**
  - **Post-process cel over the GBuffer** — fast to prototype, but it quantizes final pixels, so
    fog, translucency, reflections and bloom fight it. A mood test, not a foundation.
  - **UE 5.8's Substrate Toon Shader** — new, experimental, no outlines built in, Substrate
    itself still beta. Worth a two-week evaluation. **He would not bet a project on a
    version-one feature.**
  - **A custom shading model in engine source** — the Hi-Fi RUSH route. Maximum control,
    permanent maintenance on every engine upgrade. A joint decision with the graphics engineer,
    taken only if the material route cannot reach the image.
- **Outlines:** inverted-hull overlay material for characters, thin depth/normal edge detection
  in post for the world, **both tuned against TSR** so lines do not smear.
- **Perf:** 60 on PS5 is 16.6ms and he would budget as if it were 14. No Lumen GI dependency in
  the core look; virtual shadow maps from one main light; dynamic resolution with TSR; a fixed
  ten-hero test map captured nightly. **Character budgets set from what the camera can actually
  see — at MOBA distance that is far less than a Marathon hero.**
- **What Shiek gets:** a look-dev kit — master materials, light rig, a review map **at the game
  camera and target resolution**, and a written style guide — *"so 'stylized' becomes something
  the whole team can drive, with your paint-over as the source of truth."* And him and Shiek in
  a room with a capture every day for the first month.

**Your material:** HLSL/GLSL held · the **Unreal look-dev review tool** that enforced one
consistent quality bar across four vendor studios on daily approvals · whole-game profiling with
**RenderDoc, NVIDIA Nsight and Unreal Insights**, draw-call and per-tick work, material and
texture budgets, LOD and per-platform targets · Valorant's readability-and-low-spec discipline ·
Overwatch as the canonical stylized hero game he has rigging lineage in.

🔴 **Say the limit plainly, once:** he is not a rendering engineer, does not write shading models
in engine source, and that seam is exactly where their open Graphics Engineer req sits. He wants
to be the person who hands that hire a clear brief on day one. **Volunteering the boundary is
what makes the rest of the answer trustworthy.**

## C6. "How does a rig preserve appeal on a stretchy comedic character?"

⭐ **His strongest answer in the block. He has done this exact thing twice, at two studios.**

**Beats — appeal lives in shape, and a rig either protects the shape or fights it:**
- **In Maya:** a control rig built for exaggeration — bendy spline limbs, squash-and-stretch on
  spine and limbs with volume preservation, clean non-uniform scaling that Unreal actually
  accepts (uniform-ish, never negative, no shear), **correctives on the extreme poses animators
  will absolutely hit**, and a face that can go off-model on purpose: joints for the body-level
  read at game camera, blendshapes for the big expressions in close-ups and the victory screen.
- **In the export:** the deformation skeleton is simple and stable — an FK skeleton with the
  fancy controls on top — **so what the engine sees is boring and reliable.**
- **At runtime:** Control Rig for procedural follow-through and overshoot **that never changes
  the hitbox**; physics on the secondary bits (ears, tails, that ridiculous hat) with limits so
  they add life without adding noise.
- **The appeal principle:** the silhouette reads first, the face reads second, the details never.
  **The rig should make the animators' biggest pose their easiest pose.**

**Your material:** ⭐ **League champion rigs had squash and stretch natively, including a
stretchy-arm setup at the minimum viable bone count to fit the budget** — that is this question,
answered in production, under a performance ceiling · **Titan/Overwatch full squash-and-stretch
rigs built to a feature-animation bar** because the animators came from feature animation ·
**modular rigging components and cloth tooling** at Blizzard · **the custom joint-based facial
tool that mimics a blendshape FACS system using joints** (Riot cinematics era) · Anim Dynamics,
Rigid Bodies and Cloth in Unreal.

🔴 **ML Deformer is in the binder's version of this answer and is NOT in the record.** Do not
claim it. If it comes up, the honest and correct position is that at MOBA distance it is the
wrong tool anyway. Same for **Mutable** — open question #4 in the master list.

**Land this:** *"Squash and stretch isn't a feature I add. It's the constraint I build the
skeleton around, because retrofitting it costs you the whole roster."*

## C7. "What do you need from me as AD?"

**Beats — five things, said as five:**
- **The image**, and the words for its rules. *"I'll turn those into materials and a style guide,
  but the source of truth is yours."*
- **Time** — a short daily review for the first month, with captures at the game camera, because
  look work is a conversation, not a delivery.
- **Decisions written down.** Outlines or no outlines, three-tone or two-tone: he writes it,
  Shiek blesses it, the team reads it there.
- **Cover on cost.** *"Sometimes I'll say a thing is beautiful and three milliseconds. I need you
  to hear that as me protecting the look on console, not as me saying no to art."*
- **Early access** — tech art in concept and character reviews before models exist. *"Half the
  rigging and performance problems I've ever fixed were decided in a concept sketch."*
- **What he gives back:** a look system the whole team can drive, and a partner who paints over
  with him rather than sending a spec.

**Your material:** ⭐ **Shiek's ShotGrid tell** — he has publicly named review, feedback and
cross-department alignment as what he values in tooling. **The Unreal look-dev review tool is
aimed straight at that**, and it was built to enforce one bar across four studios on daily
approvals. Mention it here, in his language.

**Rapport, if there is room:** he moved from 28 years of realism to whimsy on purpose. **Ask him
why.**

## C8. "Show me something."

**A five-minute screen-share, in this order:**
1. **Thirty seconds of rigs deforming** — the reel — narrated for what it proves: appeal under
   extreme poses, speed for the animator, clean export.
2. **One slide: the rig architecture** for a stylized fighter roster — archetype skeletons,
   template build, validation, import.
3. **One slide or a thirty-second capture: the look decision tree**, with a quick material-level
   test at a high camera *if it looks good.* **If the test isn't good, show the tree only.**
4. **One slide: the 90-day plan.**

**Then stop and ask:** *"Which of these is furthest from where you are today?"* and let him talk.
**The demo is a door, not a monologue.**

⚠️ **Only show a look test he would have been proud of at Riot. A mediocre capture costs more
than no capture.**

🔴 **Dependency:** the 60–90s reel and the 8–10 slide mini-deck are deliverables that do not
exist yet. They are listed in [round-2-panel.md](round-2-panel.md) § The deliverables.

---

# Both — the two joint questions

## C9. "What would you change about League's look if you could?"

⚠️ **Careful. He built that pipeline. Frame it as what the era cost, never as a shot at Riot.**

**Beats:**
- **Era consistency.** Champions from different years look like they are from different games,
  which is why the champion-update program exists — base meshes, shared shading and rig
  conventions applied retroactively. **Here that should be a foundation, not a rescue.**
- **Clarity under load.** Teamfights are noisy; Riot has done real work on VFX readability, but
  it is fighting inherited assets. **A style guide with a VFX language written before the roster
  exists is the cheap version of that.**
- **The gap between splash art and the in-game model.** Players fall in love with the
  illustration and play the low-poly. *"A stylized real-time look that is actually the same
  drawing the concept artist made is the promise of a UE5 project like yours."*
- **What he would keep:** the painterly, lighting-baked-into-texture instinct. Cheap, readable
  at distance, ages well.

**Your material:** he is a long-term League player as well as a builder of its pipeline — the
critique is a player's and a maker's at once, which is why it can be honest without being cheap.

## C10. "Which games nail readability?"

**Beats — a handful, each with the specific reason, at least one at their camera angle, and one
failure:**
- **Overwatch** — silhouettes identifiable at fifty meters, a color language per role,
  first-person animation that tells you what your own hands are doing.
- **VALORANT** — the opposite discipline: everything decided against a performance budget and a
  competitive-integrity rule, so nothing on screen lies to you, on any PC. ⭐ **His own work.**
- **Smash Ultimate** — percentages and knockback read because of hit-stop, big shapes, and a
  camera that frames the punchline.
- **Hi-Fi RUSH** — proof a toon look holds 60 and stays legible in chaos.
- **At their camera:** Deadlock and Predecessor show how much the ground plane and team color
  do, and where VFX noise starts to hide the fight.
- **Where it fails: Marvel Rivals** — gorgeous and often unreadable in a team fight. *"That's
  the trap for a hero game with a lot of heart: the more each ability wants to be spectacular,
  the more the style guide has to say no."*

## Ask them

**M.E.:**
1. What is the emotional target for a match — what should two friends feel at the end of a loss?
2. Which part of the fantasy is hardest to get onto the screen today?
3. How do playtesters describe the characters, and what do you wish they said?

**Shiek:**
1. What is the one image the game's look is built from?
2. Where does the current prototype betray the target look most — lighting, materials,
   animation, or camera?
3. What did you learn on Marathon's art pipeline that you want here, and what do you never want
   again?

---

# Still open — Block C

| # | Question | Where it bites |
|---|---|---|
| 1 | A systemic "hilarious moment" example, even from a personal prototype | C2 |
| 2 | The design-idea-through-tooling story, with an iteration number | C3 |
| 3 | The disagreement story that ends in commitment | C4, B8 |
| 4 | **R1 debrief** — what Shiek asked on Aug 11, and whether Substance came up and what was said | The whole room; the loop answer must match R1 |
| 5 | Mutable and ML Deformer — actually held, or not? | C6, D-block, E6 |
| 6 | The reel and the mini-deck do not exist yet | C8 |

**Study before Sep 9:** Shiek's TGDF 2022 talk and his Rise of Iron art interview · M.E.'s clan
and Guided Games interviews · the UE 5.8 Substrate Toon trade-offs and the stylization decision
tree · GDC 2024 *3D Toon Rendering in Hi-Fi RUSH*.
