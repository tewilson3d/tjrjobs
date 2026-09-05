# Sheet 2 — Production / Leadership (Block B, Kris Muller)

**Sep 9, 1:30–2:30 · session 2 of 6.** Kris Muller — EP, ex-Bungie Production Director,
ex-Disney Imagineering R&D.

**How to use this:** answer out loud before reading the beats, score 1–4 on: specific ·
structured (answer first) · shaped to their studio · humble-confident · under 2 minutes.

🔴 **The fact corrections in [sheet-1-origin-story.md](sheet-1-origin-story.md) bind this
session too** — read them before this room.

---
# BLOCK B — Production / Leadership (Kris Muller)

*EP, teamLFG, she/her. Bungie Production Director 2021–2026, scope grew to Audio, Narrative and
Cinematics — all rig- and pipeline-dependent. Before that ~9 years at Walt Disney Imagineering
R&D, teams up to 40 across software, research, ME/EE, creative; vendor scoping and contract
negotiation. Before that she was a working environment and lighting artist.*

**Her own language:** *"translating ambitious, blue-sky creative visions into clear, actionable
roadmaps"* · *"analyze asset costs, uncover seven-figure savings, and define when to leverage
outsource or co-dev partners"* · *"clear communication rhythms, structured decision frameworks."*

> **She is an org designer and a cost-of-content person who used to make the assets herself.**
> She will not be impressed by craft and she will not be fooled by process vocabulary.

**Landmines:** vague process answers · sounding allergic to structure (*"I just build cool
tools"*) · overpromising AI savings without measurement.

**Bring to this session:** the one-page 90-day plan (printed) and the staffing model.

## B1. "You're the only tech artist. Give me your first 90 days."

⭐ **The question she came for. It should be the most rehearsed answer in the loop.**

**Beats — three phases, each with an output:**
- **Weeks 1–2, audit and contract.** Play the build, sit in playtests, read one character from
  Maya to Unreal end to end: how many rigs exist, how they were built, how they get in, what
  breaks. Write the rig/animation contract with the animation lead and gameplay engineering —
  skeleton policy, naming, sockets, LOD counts, bone budgets, who owns AnimBPs and notifies —
  and get it signed off. **Output: a one-page state-of-the-pipeline memo with the top five
  risks, and a roadmap draft for her.**
- **Weeks 3–6, the template rig and the boring path.** A modular rig template for the primary
  archetype, built by tool, with guides so a new character is hours not days. A publish step
  with validation that refuses to export junk. A zero-manual-steps import into Unreal.
  **Output: one existing hero rebuilt on the template and a second built fresh, both playable.**
- **Weeks 7–12, the look-dev kit and the outsourcing kit.** With Shiek and the graphics
  engineer if hired: master materials, light rig, review map at the game camera and target
  resolution, written style guide. In parallel the vendor kit. **Output: a staffing plan — who
  he hires second and when.**
- **Definition of done for the quarter:** *"a new character goes from concept sign-off to
  running in the game in two weeks, with no hand-fixing in between."*

**Your material:** Tencent — stood up a brand-new studio's technical art practice from zero,
~25 people, no existing standards or pipeline · Star Atlas — DCC and Unreal tooling from zero
for a fully remote team · Riot — the initial LoL rigging and animation Maya toolset, **Darius,
champion #87, was the first champion built in it and every champion since has shipped through
it.**

**Land this:** *"The first thing I build is never a tool. It's the contract."*

## B2. "Roadmap through alpha, beta and ship. What do you cut first?"

**Beats — milestones as capabilities, not a tools wish-list:**
- **Alpha: the character factory works.** Template rigs per archetype, validated publish,
  automatic import, a shared animation set for the hub via retargeting, frame-data authoring
  that survives a skin swap, a nightly perf baseline on a fixed test map.
- **Beta: the look is locked and cheap.** Look-dev kit adopted by every asset, style validation
  in the pipeline, outlines and post finalized, hub customization pipeline, console at target
  frame rate with headroom, vendors delivering skins on the kit.
- **Ship: a live cadence.** Skin production is a checklist, not a project. Validation catches
  regressions before submit. Rig and animation versioning lets a hero change without
  re-animating.
- **The cut order, said as an order:** bespoke cinematic rigging first (Sequencer with game rigs
  is fine early), then facial complexity beyond what the camera sees, then procedural
  environment tooling, then any engine-level rendering work not proven necessary at 60.
- **What never gets cut: validation, and the perf capture.**

**Your material:** Star Atlas — set quality and performance benchmarks for an entire art
pipeline · Riot — the live champion and skins cadence, which is what "ship" means here.

**Land this:** *"I'd rather cut a feature than cut the thing that tells us the feature broke
something."*

## B3. "Internal vs external: what goes to vendors, when, and how do you keep quality?"

⭐ **Her Bungie job included co-dev strategy and seven-figure asset-cost analysis. This is her
home turf, and it is also the JD's "overseeing external Tech Art work."**

**Beats:**
- **What goes out:** well-specified repeatable work — skin variants on an existing rig, LOD
  generation and cleanup, texture and material conformance, retargeted hub-animation cleanup,
  environment modules once the kit exists.
- **What stays in:** anything that defines the contract — the template rig, the first character
  of each archetype, gameplay-critical animation with frame data, and the look-dev kit itself.
  *"You don't outsource the thing that tells you whether outsourced work is right."*
- **When:** after the kit exists and after one pilot batch. Send a single skin with the full
  kit, review it as if internal, **fix the kit, not just the asset**, then scale.
- **The kit contents, listed:** rig template and skeleton, naming and folder rules, texture and
  poly budgets, style guide with dos and don'ts, a reference asset, the validation scripts they
  run before delivery, and acceptance criteria written as checks, not adjectives.
- **Keeping quality:** validation on both sides, a weekly review with the AD's paint-overs, a
  turnaround SLA, and a defect log that feeds back into the kit.

**Your material:** ⭐ **Star Atlas — four external vendor studios across animation, rigging and
vehicles, with zero internal reports.** Say the shape deliberately: *"my entire span of control
was external — the leverage was standards and tooling, not authority."* For a Director-shaped
listener that is a stronger story than a headcount. Plus the **Unreal look-dev review tool that
enforced one consistent quality bar across all four studios on daily asset approvals**, and
Riot, where the skins machine worked because the base meshes and rules were rock-solid.

⚠️ **Do not claim a speed or throughput number for the look-dev tool.** Te's own framing:
*"it was more about setting standards than speed."* Consistency across distributed vendors is
the claim, and it is the harder one.

🔴 **[NEED — Te]: a vendor number.** Throughput or rejection rate, before and after the kit. The
binder asks for one and the record holds none. Kris is the one person in the loop who will
notice its absence.

## B4. "A director wants a brand-new rig feature two weeks before a playtest. Walk me through it."

**Beats:**
- **First, ask what the playtest needs to learn.** The feature is usually a proxy for a
  question. If the question is *"does this stretchy grab read?"*, he does not need the shipping
  rig feature, he needs a version good enough to test the read.
- **Then three options with costs, in the open, with the director and producer in the same
  thread:** cheap (prototype on a duplicate rig, animation-side only, not merged into the main
  skeleton, two days) · medium (the feature on the template with validation, which risks every
  character using it) · not-for-this-playtest, with a date. Recommend the cheap one.
- **Protect the build:** the prototype goes behind a branch or a data toggle; the validated
  pipeline does not move two weeks before a test.
- **Afterwards, if it worked, do it properly on the template.**
- **Name the failure mode:** *"saying yes quietly, hacking the main rig, and paying for it for a
  year."*

**Your material:** ⭐ **the Riot rapid-prototyping cadence** — a deliberate fixed budget to get a
character playable fast: modeling half a day to a day, rigging half a day, animation two days,
so a run and an attack were in game in **roughly 3.5–4 days**. Gray-model on purpose. Design and
the art director could *play* the character while the real asset work continued in parallel.
That is this exact instinct, already institutionalized once.

🔴 **[NEED — Te]: a real instance of the two-weeks-out ask.** The cadence proves the philosophy;
a specific "a director asked, I offered three options, here is what we did" proves the judgment.

## B5. "How do you estimate the cost of a character? How would you reduce it by 30%?"

**Beats:**
- **The model:** discipline-days by stage — concept, model, rig, animation set, VFX, audio,
  skins — with **the animation set as the dominant term in a fighter**, because every hero has
  a bespoke move list. Rigging and integration are where tech art either saves or wastes
  everyone else's time.
- **The 30% comes from removing waste, not from artists working faster:** template rig built by
  tool (rig build days → hours, and re-rigging after a model change stops being a project) ·
  base-mesh and shared-skeleton policy (skins and hub animation reuse instead of re-author) ·
  validation at publish (the three-day-late broken-export loop disappears) · frame-data
  authoring tools (designers tune windows without re-exporting animation) · automated LODs,
  physics assets and import (zero manual integration steps).
- **Then measure it:** pick two heroes, track days per stage before and after, report the delta
  to her. She will hear that as the answer.

**Your material:** the 3.5–4 day playable-character cadence from Riot is a real, defensible
number for the cheap end of the curve. Riot's own published figure for a full champion rework
(~9 months, 15–20 people) is **public data, usable as public data** — never as his own.

🔴 **[NEED — Te]: one measured before/after of your own.** Rig rebuild time or skin throughput
before and after tooling. This is open question #3 in the master list and it appears in three
different blocks.

## B6. "How do you run a remote or hybrid discipline day to day?"

**Beats:**
- **Async by default, a few fixed live moments, everything written down.**
- **Rhythms:** a weekly 30-minute tech-art sync with animation, design and engineering leads,
  agenda and recorded decisions · twice-weekly open office hours where anyone brings a broken
  thing · dailies with the AD for look work, because look decisions need a shared screen.
- **Written:** a pipeline doc that is the source of truth, changelogs for every tool release, a
  decision log so other time zones do not re-litigate. Tools ship through code review.
- **Visible:** a board of what tech art is doing and why, and a known-issues page the whole
  studio can read. *"The worst thing a remote tech-art team can be is invisible; the second
  worst is a black box that's always almost done."*

**Your material:** fully remote at Star Atlas and Series, hybrid at Riot and Tencent. Cross-org
standards work with Tencent HQ was remote coordination across a language and time-zone gap. The
JD's "clear technical documentation, simplify complex topics" maps to his **how-to walkthrough
videos for his own tools.**

🔴 **[NEED — Te]: one concrete rhythm you're proud of**, with its name and cadence.

## B7. "Where would you use AI, and how would you measure whether it helped?"

⚠️ **Read the room by room.** Kris lists AI/ML in her own Imagineering breadth and will
understand a grounded, measured answer. **Shiek and M.E., two hours later, are the opposite** —
see [sheet-3-product-alignment.md](sheet-3-product-alignment.md). Same principle both times,
different weight. **Never lead with AI in any session.**

**Beats:**
- **The principle in one line: in the boring middle, never in the drawing.**
- **Concretely:** mocap cleanup and retarget QA, batch generation of texture and material
  variants from artist-made sources, search over the studio's own asset library, first-draft
  documentation, code assistants for tools development.
- **Where he would not:** concept, models, animation performance, or anything that becomes a
  shipped player-facing asset without an artist authoring it and a disclosure policy.
- **Measuring, which is the half she cares about:** time studies. Pick a task, measure
  artist-hours with and without over a sprint, count the corrections, report both. *"If the tool
  saves an hour and costs forty minutes of fixing, it's not a win, and I'll say so."*
- **Policy:** follow Sony's guidance and the team's comfort, track provenance, and know that
  Steam requires disclosure of shipped AI-generated content.
- **Close by putting it in its place:** *"Artists are the authors. The reason to hire me is
  rigs, pipelines and the look, not AI."*

**Your material:** Series Entertainment — the prompt-driven Avatar Creator that cut avatar
creation **from over a week to roughly five minutes**, running in Maya, Blender and the browser;
AI production pipelines for narrative, art, character and marketing teams; comparative
evaluation across Stable Diffusion, Flux, Gemini image and three separate mesh-generation
models. The honest lesson he actually holds: which parts of ML give artists time back and which
do not.

⛔ **Never say**, here or anywhere: that Claude generated a base GAS blueprint in his personal
work. Recorded in `source-profile/` as permanently off-limits.

## B8. "Tell me about a time you built or reorganized a team. And a time you shipped something you disagreed with."

**Beats — building:**
- ⭐ **Tencent Kaiju is the story.** Essentially the **second hire** at Tencent's new Seattle
  studio under TiMi. **Helped hire four directors** — art, technical, environment art, character
  art. **Sat in on every hire in the studio, engineering and art alike.** Co-authored the
  studio's values with the Art and Technical Directors. Owned the whole tech-art initiative, the
  art pipeline and performance from day one. The studio grew to ~25. **He brought in people he
  had worked with before, some of them ex-Bungie** — worth saying in this room.
- **The sequence he would repeat:** write the pipeline first so hires arrive into a system; hire
  a generalist rigger second because rigs are the bottleneck; a shader/VFX-leaning TA third once
  the look is defined.
- **Riot is the direct-report story:** 5 direct reports on the champion and skins teams, grown
  into senior and lead roles.

⛔ **Never say "I grew the function to N people."** It is the binder's line and it is not true.

🔴 **[NEED — Te]: the honest what-I'd-do-differently.** Hiring a specialist too early?
Under-investing in documentation? The answer is weaker without one, and Kris is listening for it.

**Beats — disagreeing:**
- Made the case with a prototype and a cost · the director chose the other path for reasons that
  were legitimately theirs · **he committed** — built their version as well as he would have
  built his, and told his team why · *"Strong ideas, loosely held."*
- **The self-aware close:** what he watches for in himself is arguing past the decision; what he
  watches for in a team is people who sandbag what they did not vote for.

🔴 **[NEED — Te]: the real disagreement case.** A rig feature, a pipeline shortcut, or a look
decision. **The story must end in commitment, not vindication.** This is the same gap as C4.

## Ask her (Kris)

1. What does the production rhythm look like today — sprints, milestones, playtest cadence —
   and where does tech art most often become the critical path?
2. What is the co-dev strategy for art, and what has worked or hurt so far?
3. What would make you say in six months that hiring this role was clearly right?

---


---

# Still open — Block B

| # | Question | Where it bites |
|---|---|---|
| 5 | A vendor throughput or rejection number, before and after a kit | B3 |
| 6 | A real "director asked two weeks out" instance | B4 |
| 7 | One measured rig-rebuild or skin-throughput before/after | B5, and B2 |
| 8 | One concrete remote rhythm, named | B6 |
| 9 | The team-building lesson he would do differently | B8 |
| 10 | The disagreement story that ends in commitment | B8, C4 |

**Deliverable this session depends on:** the printed one-page 90-day plan and staffing model
for Kris.
