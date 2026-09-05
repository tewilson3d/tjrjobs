# Sheet 6 — Design + Design Implementation (Block F, Greg Peng)

**Sep 10, 1:00–2:00 · session 6 of 6, the closer.** Greg Peng — Sandbox Gameplay Director,
ex-Ready At Dawn / Bungie weapons.

**How to use this:** answer out loud before reading the beats, score 1–4 on: specific ·
structured (answer first) · shaped to their game · humble-confident · under 2 minutes.

**The one idea this room is testing** (same as Dimitri's): *does he know where tech art stops
and my discipline starts?* The sentence that answers nearly every question here — say it
early, unprompted, in your own words:

> **"Anything that decides who wins is data. Anything that decides how it looks is animation."**

Your credential for it is **Valorant**: a competitive shooter where the rig *was* a gameplay
contract, plus the runtime rig driving recoil and lean.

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

# PART TWO — Teardown drills (built 2026-09-02)

*From the three UE 5.8 live-project teardown artifacts. Boundaries and read-method*
*caveats for all teardown material: [sheet-4-rigging-tech-art.md](sheet-4-rigging-tech-art.md) § Boundaries.*

Greg is sandbox/weapons. The tuning table is the material: every number has a feel
consequence, and Te read them from the live project rather than a design doc.

### F-T1. "Read me this tuning table like a designer."

Player 600 vs NPC 200 · cap 20 · 3 per wave / 5s · projectile 2500 for 2s, restitution 0.6.
**Strong answer contains:**
- The feel each ratio buys: 3× speed means **kiting is always available**, so pressure
  comes from count (cap 20), not from any individual enemy. Wave cadence is steady, never
  bursty. Effective weapon range is speed × lifetime, not a distance check.
- The designer's follow-up he should volunteer: which single number he'd move first to
  raise pressure, and what it costs (e.g. NPC speed up → kiting stops being free → the
  no-attack contact-damage model suddenly matters).

### F-T2. "The streak system: what behaviour does it actually incentivize?"

**Strong answer contains:**
- The math as found: score = streak × 1, streak +1 per 5 kills, cap 5, **decay 1 level per
  3 quiet seconds**. So the system pays continuous aggression and punishes repositioning
  breaks longer than 3s — on a map where bullets ricochet, that's a deliberate push toward
  staying in the fight.
- The single piece of state-driven UI: the number turns `#FF5A00` at max streak, the only
  decoration in the HUD. Minimal, legible, and he can say why that restraint is right.

### F-T3. "Dash follows movement input, not aim. Bug or feature?"

**Strong answer contains:**
- The mechanical fact: dash impulse uses the move axis, so dash-away-while-firing works and
  dash-toward-cursor doesn't. No cooldown, so it's spammable — by design or by omission.
- The senior move: don't rule from the armchair. State the two intents it could serve,
  then the playtest that decides (does retreat-dash feel like mastery or like the default?),
  then note that *if* it stays, the missing cooldown is the actual tuning surface.

### F-T4. "Bullets bounce off walls and only die on enemies. Keep it or fix it?"

**Strong answer contains:**
- What it creates: free ricochet kills, projectiles returning to sender, and a weapon whose
  effective range is temporal (2s) rather than spatial.
- The implementation seam he can cite: destruction lives only on the NPC-hit path, so
  "fixing" it is one branch — the decision is design, not engineering cost.
- Ties cleanly to his Valorant runtime-rig story if the room goes toward first-person gunfeel
  ([source-profile/experience_06.md](../../source-profile/experience_06.md) § B2).

---


---

# Still open — Block F

| # | Question | Blocks |
|---|---|---|
| 5 | Have you built authoring tools for gameplay *timing*, or is that transfer from rigging? | F1, F3 |
| 6 | The "feel not look" story — Valorant runtime rig, or something else? | F6 |

**Study before Sep 10:** Greg's GDC 2022 talk (F4).
