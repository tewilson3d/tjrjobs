# Mock Interview — teamLFG, Tech Art Lead — 2026-08-11

> Rehearsal script. Read the briefing, then run the two mock rounds out loud.
> Every fact here traces to `source-profile/` or a source loaded today.
> Source facts: [job-description.md](job-description.md) · vault `Career/Interviews/TeamLFG Tech Art Lead Interview Book.md`
> **Merged 2026-08-12 from Te's morning vault pass:** the LoL-player-experience story
> requirement (Part 1 + D4b) and the "ask questions you actually want answered" standard
> (Part 1 + Part 6). Both are now answered in place, not just flagged.

---

# PART 1 — THE BRIEFING (read this first, 5 minutes)

## The four things that set today's frame

*(Updated 2026-08-11 with Te's answers — comp, role shape, and Substance all moved.)*

## 🔴 Two standing directives — added by Te, 2026-08-12

**① The player-experience story is required, not optional. Three maxed League accounts.**
This is firsthand proof you understand the *long-term player* experience and its recurring
pain points — not just League's development pipeline. It is a different credential from
"I built the champion toolset," and it's the one that connects tech decisions to what
players actually feel: readability, responsiveness, progression friction, iteration
priorities. **Ground it in one specific pain point, never in playtime.** "I have three
maxed accounts" as a standalone line is a playtime brag; the pain point is the argument.
→ **Scripted in D4b.** Pick your pain point before the call.

**② Your questions for them must be questions you actually want answered.**
Two or three, developed before the call, not selected because they sound senior. The test:
**if their answer wouldn't change how you think about the role or how you'd approach the
work, the question isn't deep enough.** They should reveal something about the project's
beliefs, risks, decision-making, player promise, or why this game needs to exist.
→ **Three drafted in Part 6 § "The three you actually ask."** Confirm they're really yours.

**1. Comp is largely pre-negotiated, and that's good news.** Band is $143k–$215k; **they've
already signaled it lands mid-band**, and Te's legal address is **Redmond, WA**, so the
Seattle quote is the applicable one. **Realistic landing: ~$180k.**
→ **Posture change.** This is no longer "name no number to avoid anchoring low." They've
anchored *for* you, at a number above your $150k floor. **Do not re-open comp today.** If it
comes up: *"I've talked ranges with the recruiter and we're in the right neighborhood — I'd
rather spend our time on the role."* The one thing to protect: **mid-band is a starting
point, not a ceiling.** Nothing you say today should ratify $180k as final — that
conversation happens at offer, with the whole package (bonus, equity/RSU, sign-on, PTO).

**2. The role is IC-first. They told Te the priority explicitly: come in and build out the
whole character rigging pipeline, then start building the tools.** Management is real and in
the JD, but it is **phase two**. → **Rebalance your emphasis.** Don't lead with director
credentials. Lead with *"I build the rigging pipeline, hands on keyboard, and I've done it
from zero four times."* The Tencent-from-scratch and Blizzard-modular-components stories are
your A-material; the four-vendor-studio story is your proof you can scale it later.
⚠️ Te has asked to drill the management questions anyway — they'll still come, just later
in the conversation than the JD's wording suggests.

**3. ✅ Substance is no longer a gap — it's a supportable tech-art answer.** Te has used
Painter in production, **organized and shared smart materials across a team**, and written
small tools around the artist workflow. Not a power user, and doesn't need to be: the tech
art relationship to Substance is *enabling artists*, not authoring hero materials. **The old
"I'm the wrong shape" script is retired** — see the rewritten B1 in Part 4. This also
unblocks Wargaming, Epic, and Riot Sydney repo-wide.

**4. Location: legal address Redmond, WA; currently traveling in Thailand; they don't know
and Te isn't volunteering it.** Redmond is true and it's the answer to "where are you based."
→ **Handling:** don't volunteer, and **don't lie if asked directly** — "I'm US-based out of
Redmond, and I'm traveling at the moment" is true and complete. Keep availability answers in
their timezone terms without narrating why.
⚠️ **One flag, once, then it's your call:** SIE runs background checks at offer, and remote
work location is an I-9/tax/right-to-work question for the employer, not a preference. It's
normal and manageable — but handle it with the recruiter at offer stage rather than letting
it surface as a surprise after signing. Today it's a non-issue.

## Who is actually across the table

### Shiek Wang — hiring manager
Not a technical artist. A career **art director**: Halo concept artist and storyboard
artist (his sketches are in *The Art of Halo*), then Art Director on **Destiny 2**, then
**Supervising Art Director on Marathon**. Moved to teamLFG after Marathon shipped.

**What that means for you.** He will not test your Maya API depth. He is asking one
question in ten different ways: *does this person make the art vision reach the screen, and
will my artists like working with him?* The JD line he almost certainly wrote is
"Work closely with the Art Director to find innovative methods for bringing the team's
artistic vision to screen."

**The gift in his public interview:** asked about his tools, he named ShotGrid, and what he
valued was that it lets the team *"track content version iterations, give feedback, and
maintain alignment across departments."* An art director who volunteers **review and
feedback pipeline** as the tool that matters is telling you exactly what to talk about. He
also said he gave up wanting a giant Cintiq because *"being nimble and mobile"* mattered
more — he values pragmatism over ceremony. **Your Unreal look-dev review tool story is aimed
directly at this man.** Lead it with him, not with rigging math.

### Javier Burgos — Senior Rigging TechArt Lead, **Bungie** (borrowed vetter, NOT a future coworker)
*(Corrected 2026-08-11, per Te's intel from the process.)* **He is still a Bungie employee.**
teamLFG has **no character tech artists at all** — only one environment TA — so nobody there
can evaluate the character side. They're borrowing Javier for exactly one job: **tell Shiek
whether your rigging depth is real.**

Credentials: rigger on the original *Destiny*; **Principal Technical Artist on Marathon**.
Rigging, realtime animation, cinematics, tools. Maya / Python / MEL. Ex-Crystal Dynamics,
Carnegie Mellon.

**What the correction changes:**
- **He has no stake in team politics and no turf to defend.** The old "peer next door" tone
  warning softens — you're not a threat to him, you're an assessment. Collaborative voice
  still applies (it's house style, and he'll still smell arrogance), but the game with him
  is **depth and specificity**, not diplomacy. Correct terminology, real mechanisms,
  honest edges. He certifies craft; give him craft to certify.
- **Leadership material is mostly wasted on him.** Save it for Shiek. With Javier: per-object
  identity, corrective deformation, runtime rigs, modular components, cloth. The signature
  answer (animate with your own rigs) will land harder with him than with anyone.
- **You would be teamLFG's FIRST character tech artist.** The JD's "manage internal Tech
  Artists" means people who don't exist yet. This is Tencent again, literally — zero
  headcount, you define the discipline. Say that plainly to Shiek; it's the strongest
  possible version of the 0-to-1 story and it's simply true.
- His questions may lean Bungie-lineage (proprietary-engine instincts, Destiny-scale
  character counts, live-service content cadence). Your custom-UE4-plug-in and
  champion-volume material answers those directly.

## 🔑 Your Bungie network — added 2026-08-11

Te has worked with four Bungie people. **This is the highest-leverage thing in this
document**, because both interviewers are Bungie lineage.

### Adam Scott — ⭐ still at Bungie. Use this one.
**Principal Character Artist at Bungie.** Refined Bungie's **NPC character art pipeline** —
low/high models, textures, shaders — provided **technical documentation and art direction for
outsourced assets**, and **co-developed tools** for NPC production. Destiny 2 NPCs from launch
through Forsaken, and **Nimbus in Lightfall**. Before Bungie: Senior Character Artist at
Naughty Dog (*The Last of Us*, *Uncharted 4*).

**Why he's the key:**
- **Shiek was Art Director on Destiny 2 while Adam was doing Destiny 2 NPCs.** They almost
  certainly worked together directly, and closely.
- **Javier is a rigger; Adam is a character artist.** Character artist ↔ rigger is the
  tightest working pair in this discipline. Odds are very high they know each other well.
- Adam's own work — outsource documentation, pipeline refinement, co-developing tools — is
  *the same job you're interviewing for*, one seat over.

**🔴 Do this before the call if there's any time at all:** message Adam. *"Interviewing with
Shiek Wang and Javier Burgos at teamLFG today — any read on them / what they care about?"*
Ten minutes of intel from someone who works with both, and it plants your name with a
principal artist they trust. Even if he replies after the interview, it's worth sending.

### Mike Evans — Halo-era Bungie
Multiplayer project lead on **Halo: Combat Evolved**, engineering lead on **Halo 2**; left
Bungie in 2006. **Shiek was doing Halo concept art and storyboards in exactly that window** —
his work is in *The Art of Halo*. This is the rapport card **with Shiek specifically**, and
it's an old-guard credential that lands with anyone from that era.

### Joe Tung — the two-way connection
Executive Producer at Bungie on **Halo and Destiny** → **EVP of League of Legends at Riot** →
co-founder and CEO of Theorycraft Games. He is Bungie royalty *and* ran LoL during the era
your toolset was shipping champions. **Both interviewers' worlds in one person.** Highest
prestige, but he's a CEO elsewhere now — mention only if it's genuinely relevant.

### Chris Carney — the second Bungie→Riot bridge, actually all three worked at riot
**Design Lead at Bungie** across **Halo 2, Halo 3, Halo Reach, and Destiny** — started as an
environment artist (and an architect before games; the "Carney Holes" in Halo 2 and 3
multiplayer are named after him). Then **Lead Level Designer at Riot Games**. Now World
Director at Raid Base.

**He overlapped with Shiek at Bungie substantially** — Shiek was on Halo concept art through
Halo 3 and then Destiny; Carney led design across that whole run.

### Artem Volcheck
No public footprint found. If he's currently at Bungie or teamLFG, say so and it changes the
ranking — otherwise he's a quiet reference rather than a live card.

### 💡 The pattern is better than any single name

**Two of your Bungie contacts went Bungie → Riot: Joe Tung (EVP of League of Legends) and
Chris Carney (Lead Level Designer).** Add Adam Scott and Mike Evans and the picture is that
**your Riot years and Shiek's Bungie years share a social graph** — you've simply been
standing on the other end of it.

That's a much better thing to say than any individual name, because it's a *fit* argument
rather than a credential: you're not a stranger to this lineage, you're the person who was
building the character pipeline at the studio half of them left for. Deploy it once, lightly,
probably as the question in the "did you overlap with any of them?" form.

### ⚠️ How to actually play these — the rule
**Name a person only when they're load-bearing in the answer, always attached to specific
shared work, never as a credential.** "I worked with Adam Scott" as a standalone sentence is
name-dropping and it reads as insecurity. *"When I was doing outsource standards at Star
Atlas I kept thinking about how Adam Scott handled the documentation side of that at
Bungie — is that still how you all run external character work?"* is a colleague talking.

**Best single use:** turn it into a question for Shiek. *"I've worked with Adam Scott and
Mike Evans over the years — did you overlap with either of them?"* That's warm, honest, and
it invites him to place you socially rather than you asserting it.

**Also know:** these people will likely get an informal backchannel call about you. That's
normally an asset — but it means the version of yourself you describe today should be the
version they'd recognize.

## The studio, in their words

- Mission: **"create games where players can find friendship, community, and belonging."**
- **"exceptional action-based gameplay and moment-to-moment game feel."**
- Team-based action game, brand-new **mythic science-fantasy** universe, **comedic,
  lighthearted and whimsical characters**. Inspirations they've named: fighting games,
  platformers, MOBAs, life sims.
- Live service — early playtests, players involved early, years of iteration.
- Vets from **Destiny, Halo, League of Legends, Fortnite, Roblox, Rec Room**.
- Distributed, on-site and remote across US and Canada.

**Two hooks you own outright:** LoL vets in the building may have shipped through the
toolset you wrote. And "comedic, lighthearted, whimsical" is not a stretch for you — you
shipped **The Simpsons Game** and spent five years on **League of Legends**, which is
stylized, readable, personality-forward character work at enormous volume. Say that out
loud; don't let them assume you're a realism-only guy from the Valorant credit.

---

# PART 2 — YOUR 90-SECOND OPEN

*(Rewritten 2026-08-11 after the first live rehearsal pass — animator-first, signature line
in the open, IC-first per the recruiter's framing, no AI in the close.)*

Rehearse until it's 90 seconds and doesn't sound recited.

> "Nice to meet you too. Short version: I started about when you did, as a generalist, and
> fell for characters and animation — **I was an animator for my first five years. That was
> before tech art was really a discipline**, so I was rigging and writing little tools on
> the side because nobody else was going to. **And I still animate with every rig I build —
> that's where the tools come from.**
>
> I went full-time tech art at EA in 2005 — characters and pipelines, plus an 80-joint
> facial capture system that pushed performance data into in-game characters. Blizzard
> pulled me further toward pipeline: modular rigging components and the cloth tools for the
> animation team during Titan. Eight of those characters shipped in Overwatch.
>
> Then Riot, as lead. I designed and wrote the base modular rigging system — Darius was the
> first champion built in it and every champion since has shipped through it. Five direct
> reports, and the central repo was used by 60-plus artists. Then Principal, where I built
> the character and weapon rigging systems Valorant shipped on.
>
> At Tencent I did it from zero — new studio, ten people. I hired the team, built the
> rigging and animation pipeline from nothing, and set the standards. And the thing I'd
> want you to know is I've never stopped being an IC — even as a director I've carried a
> full hands-on workload.
>
> Which is why this one got my attention. Building a character pipeline from nothing, in
> pre-production, before the decisions are made — I've done that four times, and it's the
> part I'm actually good at."

**Then stop talking.** Do not append "and that's why I'm excited about teamLFG" — let them
ask.

**The beat list** (rehearse against this, not the prose):
1. Animator first, before tech art was a discipline
2. **"I still animate with every rig I build — that's where the tools come from"**
3. Three systems with numbers — EA facial (80 joints) · Blizzard→Overwatch (8 shipped) ·
   Riot (Darius #87, 5 reports, 60+ artists)
4. Tencent from zero — **you hired the team**
5. Full IC alongside leadership, always
6. Land on his question: character pipeline from nothing, four times — that's this job

**Cuts from the first live pass (2026-08-11):**
- 🔴 **No AI in the open, and never say "vibe coded" to an art director.** AI is second-half
  material, framed as pipeline throughput, only if asked.
- No "yeah, that's basically it" — the close is beat 6, said like a conclusion.
- ✅ **Riot scope settled (2026-08-11): two separate claims, never merged.** ① Rigging
  toolset, LoL-scoped: "Darius, champion 87, first through it — every champion since." ②
  Tools platform, studio-wide: "the central tech art repo shared across Riot's teams — a
  Perforce-hosted core every team pulled down and extended with their own overrides; I
  helped manage it, one of three main contributors." Bonus callback if it fits: *"same
  philosophy as my rigs — shared core, local override, nobody forks."*

---

# PART 3 — MOCK ROUND A: SHIEK WANG (hiring manager / art direction)

*Answer these out loud. Target 60–90 seconds each. Bold = the beat you must hit.*

### A1. "Tell me about yourself." → the 90-second open above.

### A2. "What does a Tech Art Lead owe an Art Director?"
> "Two things. The first is honesty about cost early enough to matter — if a direction is
> going to cost three times what the schedule has, the useful moment to say so is at concept,
> not at first playable. The second is options instead of refusals. **'No' is almost never
> the right answer; 'here are three versions of yes at different prices' usually is.**
>
> At Star Atlas I worked with art direction across four outsourced studios, and the thing
> that made it work wasn't me reviewing harder — it was building an Unreal look-dev review
> tool that handled the daily approvals. It put every asset in the same lighting, in engine,
> in front of the same eyes every day. That wasn't a speed play, it was a **consistency**
> play — one quality bar across four studios that had never worked together."

*Why this lands: it's his ShotGrid answer, in your own history.*

### A3. "The characters here are comedic and whimsical. Most of your credits look serious."
> "The two biggest stylized character pipelines I've worked on are League of Legends and
> The Simpsons Game, so this is closer to home than the Valorant line on my resume suggests.
>
> **Stylized is harder technically, not easier.** Realism gives you anatomy as ground truth
> — when a deformation is wrong you can look at a human shoulder. Comedic characters break
> the rules on purpose: squash and stretch, exaggerated silhouettes, proportions that aren't
> anatomically possible, and the rig still has to hold up. On League the champion silhouette
> is the gameplay-readability contract at any zoom level, and the rig can't ever violate it.
> I'd expect the same conversation here, plus a fighting-game-adjacent demand for pose
> clarity at speed."

### A4. "How do you make sure tech art doesn't become a bottleneck?"
> "By making sure I'm not the only lane. **The failure mode for a tech art lead is becoming
> the person everyone has to wait for** — and it's a seductive failure, because it feels like
> being needed.
>
> The Xbox Avatars story is the clearest version. Every garment had to be hand-fit to
> fourteen body proportions. That was the art team's number-one complaint and their biggest
> serial dependency. Building the RBF system meant you solve the fit once and it interpolates
> across all fourteen — so the manual pass didn't get faster, it stopped existing. That's the
> shape I look for: don't optimize the queue, delete it."

### ⭐ A4b. THE SIGNATURE ANSWER — "What's your approach to building rigging tools?"
*(Added 2026-08-11. This is the single best thing Te has to say in this interview. It is the
answer to at least five different questions — tool adoption, working with animators, how he
decides what to build, what makes a good TA, and why he's right for a JD that says "delight
animators." **If it hasn't come up by the end of a round, find a way to say it anyway.**)*

> "I animate with the rigs I build. Not a smoke test — I actually animate something with it.
> And every time I hit friction, that's the next tool. That's honestly where basically all
> my rigging and animation tooling has come from over twenty years.
>
> I think it's the difference between tools that get adopted and tools that don't. If you've
> never animated with your own rig, you end up solving the problems you *imagine* animators
> have. I'm solving the one that just annoyed me twenty minutes ago."

**Why it works on this panel specifically:**
- Their JD says the rigs should **"delight animators."** This is the mechanism for that,
  not a promise about it.
- **Javier's specialties are rigging *and realtime animation*.** He will immediately
  recognize this as true, because riggers who animate are rare and he'll know it.
- It retroactively makes the animator-first origin load-bearing — five years of animation
  isn't a former life, it's still the method.
- It quietly answers "why should we believe your tools get used?" without you having to
  claim it.

### A5. "How do you get artists to actually use the tools you build?"
**Lead with A4b above, then add:**
> "You build with them in the room, and you ship documentation and a walkthrough with the
> tool. **A tool nobody adopted isn't a tool, it's a side project.**
>
> Concretely: I've recorded how-to walkthrough videos for tools I built so an artist can
> watch five minutes instead of booking time with me — that scales and it doesn't make anyone
> feel stupid for asking. At Riot the central tech art repo was used by 60-plus artists,
> which only works if the tools are discoverable and the failure modes are obvious. And the
> honest feedback loop matters: if adoption is low, the tool is wrong, not the artists."

### A5b. "How do you introduce new features to the art team?"
*(Added 2026-08-11 — this is a verbatim JD responsibility: "showcasing examples, giving
presentations, and producing relevant documentation." Nothing else in the prep drilled the
presentation half.)*
> "Show, don't announce. When I bring the team something new, it arrives as a working
> example in their content — not a spec document. I'll demo it live, then leave behind two
> things: a short walkthrough video and the docs. The video matters more than people think —
> the fifth person's question gets answered by the video, not by me, and nobody feels dumb
> for asking.
>
> The biggest version of this I've done was at Tencent — getting rigging standards adopted
> across HQ's central game teams, teams I had zero authority over. That's pure
> show-and-persuade: demos, presentations, and documentation good enough that adopting was
> easier than not adopting. I've also taught it formally — I rebuilt the character rig
> pipeline at Cogswell Polytechnical and mentored students through production setups, and
> I've spoken publicly about the League pipeline work."

*[NEED still open: gamescom talk title/year/link — reference it only as "spoken publicly"
unless Te confirms details.]*

### A6. "This is pre-production on a brand-new IP. What do you do in the first 90 days?"
> "**Less building than people expect, and more deciding what not to build yet.**
>
> First, find the shape of the character — how many, how modular, how much they share. The
> rig architecture question in pre-production isn't 'what's the best rig,' it's 'how much
> variation does this game need and how cheaply can it get it.'
>
> Second, get something playable in animators' hands fast, even if it's disposable. First-pass
> rigs are for learning what the game wants to feel like.
>
> Third, write down the standards while the team is small enough that writing them down is
> cheap. I did this at Tencent's Seattle studio — ten people, brand new, nothing existed. The
> standards you set at ten people are the ones you still have at eighty.
>
> What I would *not* do is build the beautiful final modular system in month one. You don't
> know the game yet."

### A7. "Why teamLFG?"
> "Two reasons, one of them slightly self-interested. The mission — games where people find
> friendship and belonging — I've spent twenty years on games that were about that whether
> they said so or not; League is a game people play because their friends play it.
>
> The self-interested one: the window where a tech art lead can actually change the outcome
> is pre-production, and it closes. Joining a shipped live-service game means inheriting
> someone's decisions. **This is the rare posting where the decisions haven't been made yet**,
> and I've done the from-scratch version enough times to know how much it matters."

### A8. "What's your biggest weakness / where do you need support?"
> "Real-time VFX authoring. It's in your nice-to-haves — gameplay VFX and custom shader
> effects. I write shaders, HLSL and GLSL, and I've set the performance standards those
> effects have to live inside, but **I'm not a Niagara VFX artist and I'd be hiring for that
> rather than doing it.** I'd rather tell you that now than have it surface in month three."

---

# PART 4 — MOCK ROUND B: JAVIER BURGOS (peer / deep rigging)

*This is the round that decides it. Answer with specifics, not philosophy.*

### B1. ✅ "The role lists Substance Painter. Talk me through your Substance work."
**Rewritten 2026-08-11 — this is now a confident answer, not a confession.** Answer from the
tech-art side of the tool, which is the side they're actually asking about:
> "I've used Painter in production, but the useful version of the answer is *how* a tech
> artist touches it. My work in it has been enabling the artists rather than authoring hero
> materials — organizing and sharing **smart materials** across the team so nobody was
> rebuilding the same thing three times, and writing small tools around the workflow to take
> the friction out.
>
> My read is that's the shape of it at most studios in this lineage — tech art supports the
> Substance workflow, character and environment artists author in it. I can speak Painter and
> Designer well enough to build pipeline around them and to be useful in a review. **I'm not
> a power user and I wouldn't claim to be** — if you need someone authoring the hero material
> pass, that's a character artist. What I bring is the layer underneath: the material and
> look-dev pipeline, and the performance side — materials and texture optimization are part
> of how I profile a whole game."

**Why this works:** it's true, it declines the overclaim before he can test it, and it
reframes to the layer he's actually hiring for. **Do not apologize in this answer.** The old
"weakest line on my resume" framing is retired — you have production Substance exposure and
a coherent tech-art philosophy about it, which is more than most rigging leads bring.

*Follow-up he may push:* "Could you build a Substance-side tool if we needed one?"
> "Yes — Python and pipeline is the day job, and the tool is the easy part. The part I'd want
> a day with is what the artists actually need it to do, because a Substance tool built
> without watching them work is a tool nobody opens."

### B2. "Walk me through your modular rigging architecture."
> "The clearest example is Blizzard during Titan. The team was building per-character bespoke
> setups, which doesn't survive a roster. I built **modular rigging components** — a
> component-based system where a limb, a spine, a mechanical part is a unit you assemble
> rather than a rig you author from scratch — plus the cloth tools and the animation workflow
> tools around it, and the importers and exporters for the DCC-to-engine path. Eight of the
> characters rigged in that system survived Titan's cancellation and shipped in Overwatch —
> Tracer, Reaper, Soldier: 76, Reinhardt among them.
>
> I did the same shape again at Star Atlas — a modular toolset covering all characters and
> all vehicles, where the vendors executed through the tools and I supported the rigging.
> Fifteen-plus vehicles through that one.
>
> I'm also a contributor to the **mGear 3.0** development team, which is the same problem
> solved in public — and specifically the work of pulling a film-oriented framework toward
> game workflows."

*mGear is your peer credential with this man. Use it.*

### B3. "Feature-quality animation inside real-time constraints — how?"
> "That's the sentence in your JD I recognized, because it's the EA years. I built an
> **80-joint UCap facial system** for Tiger Woods with the data-transfer pipeline that got
> capture data onto in-game characters — ten characters through it. The UCap lineage actually
> comes out of ESC Entertainment, the Matrix team, and came into EA with those people. So the
> film-quality-into-a-game-budget problem is one I learned from the people who invented their
> half of it.
>
> The general answer is that you decide where the budget goes rather than trimming everywhere.
> A face that sells emotion and a body that's cheap beats uniform mediocrity."

### B4. "Tell me about runtime rigging."
*(Upgraded 2026-08-11 with the full mechanism from the Hermes prep session — this is now a
claim → mechanism → receipt answer that survives any follow-up.)*
> "On Valorant, designers were dependent on animators for every recoil-pattern iteration —
> changes were near-daily, through a serial handoff that context-switched the animators and
> still left design with a slow loop. So I built a **parameter-driven runtime rig in Unreal 4,
> before Control Rig existed** — Blueprints, in-engine.
>
> Mechanically: **a curve described recoil through a 2D X/Y space** — left/right, up/down. As
> it evaluated, the output **drove a joint orientation, an aim vector**, and a global parameter
> carried it into the **AnimGraph, applied additively over the current pose**. Recoil and
> weapon-lean controls lived in-engine, so design tuned feel without leaving Unreal — the
> early workflow used **no authored recoil animation at all**; once a pattern settled,
> animation did a matching polish pass on top.
>
> It stayed in production and **became the team's primary way of building gun recoil
> patterns.** Today I'd build the same thing on Control Rig — the invariant problems are the
> same: evaluation order, authored-versus-procedural ownership, and who gets to turn the knobs."

**If he pushes on networking/authority — the honest boundary:**
> "The visual recoil was client-side presentation. Whether engineering consumed the same
> curve for authoritative shot direction or kept ballistics separate — I honestly don't know;
> that was their layer. Architecturally today I'd want them explicitly separated, and that's
> the first thing I'd verify."
*Never speculate past this line. Knowing where your system ended is senior; guessing is not.*

*This is your "moment-to-moment game feel" answer for runtime/FPS questions. For melee
montage feel, use B4b — do not force this story there.*

### B4b. Melee game feel — "snappy response vs. juicy poses: where does the rig live in that fight?"
*(Added 2026-08-11 from live rehearsal — and the framing is Te's own, after he correctly
rejected a coaching attempt to force the Valorant runtime rig in here. **In a melee
montage-driven game that story doesn't apply** — recoil/lean/sway is procedural runtime
handling; a melee attack is an authored montage whose feel lives in the first frames, blend
windows, and cancels. Save the Valorant rig for direct runtime-rigging / FPS questions.)*

> "They do fight, and the first thing I'd say is where feel actually lives: the first frames.
> The classic failure isn't the pose being too juicy — it's too much anticipation in the
> wind-up, so the attack feels disconnected from the input. Unless you're deliberately making
> a Chivalry-style commitment game, the response has to live in that opening window.
>
> Now — where the *rig* lives in that fight: **the rig supports the animators. If an animator
> is fighting the rig, the rig is no good.** My job is that iterating on anticipation is
> cheap — controls that make retiming fast, rigs that never punish exploration — because feel
> gets *found*, not specified. At Riot our prototype loop put a character in game with a run
> and an attack in under four days, gray-model, so design could feel it while it was still
> cheap to change.
>
> And on the feedback line: I give mine as a player — 'this felt disconnected here' — and I
> keep an open dialogue with the animation team. But the ownership of that animation falls on
> the animator, not on me. There's a thin line you don't cross telling craftspeople how to do
> their job. I've been on the other side of it — I was an animator for five years."

**Why this shape wins:** domain-correct (montages, not runtime weapon rigs) · the thesis line
is quotable · the 4-day loop is the receipt · the boundary answer is simultaneously a
leadership answer. **Claim → mechanism → receipt still holds; the receipt here is the
prototype loop, not Valorant.**

### B5. "Hardest technical problem you've solved."
*(Rewritten 2026-08-11 with Te's own mechanism account — lead with the architectural
decision, because that's what makes a rigging lead lean in.)*
> "On Valorant I designed and built the **first iteration** of an asynchronous Maya↔Unreal
> tool. The world builder modeled everything in Maya, and the key decision was that **every
> object — each pillar, each crate — was tracked and managed as an individual object**, not
> baked into a scene export. A **custom Unreal plug-in rebuilt and assembled the scene** from
> those tracked objects, over Maya scene assembly on the other side.
>
> So you could move anything on either side — Maya or Unreal — save, and sync it back the
> other way. **Round-trip safe, because we were diffing objects, not overwriting scenes.**
> Most sync tools quietly solve the two-sources-of-truth problem by making one side lose;
> per-object identity is what let us not do that.
>
> Essentially every placement in Valorant's environments went through it — every column,
> every crate."

**Coaching notes:**
- **Say "first iteration" proudly, don't mumble it.** "I designed and built v1" is the
  architect's credit — a *stronger* claim than implying you built every version forever,
  and it survives fact-checking by anyone who touched later versions.
- **The per-object-identity decision is the hook.** That one sentence is what separates
  "I wrote an exporter" from "I made an architectural call." Land it early in the answer.
- **Close on the scale line** — every column, every crate. That's this story's number.

### B6. "How do you handle performance and memory across PC and console?"
> "Hands-on and whole-game, not per-asset. **RenderDoc** and **NVIDIA Nsight** for GPU frame
> captures, **Unreal Insights** for engine traces. Material and texture optimization,
> frame-buffer analysis, per-tick cost, and long-running game logic — the slow leak that only
> shows up in a two-hour session, which for a live-service game is the session that matters.
>
> On the standards side I set the Unreal quality and performance benchmarks at Tencent's
> Seattle studio and for the whole UE5 art pipeline at Star Atlas, and built the DCC exporters
> for skinned and Nanite assets there."

### B6b. "Tell me about a specific performance or stability problem you chased down."
*(Added 2026-08-11 — B6 covers the approach; this wants ONE named war story and the prep
has none scripted. **[PICK ONE from memory before the call]** — a real incident from the
whole-game profiling work at Star Atlas (UE5 pipeline) or the Tencent standards era.)*

The scaffold to pour it into:
> symptom ("the build was doing X") → capture (**RenderDoc / Nsight / Insights** — name the
> tool you actually used) → cause (the one-sentence diagnosis) → fix → validation ("and we
> knew it was fixed because…")

Rules: one incident, real numbers if you have them, and the tool named must be one of the
three you claim. If the best story is a *long-running* leak, say so — long-session
stability is live-service gold in this room.

### B7. "Have you managed external tech art?"
> "Four external vendor studios at Star Atlas — animation, rigging, and vehicle teams — with
> **no internal direct reports at all.** Everything ran through standards, tooling, and
> influence rather than authority, which I'd argue is the harder version. The look-dev review
> tool existed because that's how you hold one quality bar across four studios that don't
> share a room. And separately I've had direct reports — five, on the League champion and
> skins teams."

### B8. "What would you want to know from us?" → see Part 6.

---

# PART 4.5 — MOCK ROUND C: UNREAL DEEP DIVE
*(Merged 2026-08-11 from the Hermes prep session in the vault Interview Book — the full
Unreal mental map lives there; this is the rehearsal cut. Spoken-answer chain for every
question here: **requirement → architecture → ownership/data flow → debugging/profiling →
tradeoff.**)*

### C1. ⭐ The strongest drill question — run this one aloud at least twice:
> **"Walk me through how you'd architect the Valorant recoil system today in modern Unreal —
> from a weapon-fire event and designer-authored parameters through animation evaluation to
> the final first-person weapon pose. What lives in Blueprint, what moves to C++ or Control
> Rig, and how do you debug and profile it?"**

Answer skeleton:
- **Data:** per-weapon curves/amplitudes/recovery in **Data Assets** — content, not code.
- **Trigger:** fire event → an **Actor Component** owning recoil state (reusable across
  weapons, resets on swap/reload/interrupt).
- **Evaluation:** parameters into the **AnimBP** (state, blending) → **Control Rig** for the
  procedural pose layer, applied additively over authored animation.
- **Ownership rule:** "C++ for stable shared foundations and authoritative paths; Blueprint
  for designer-facing orchestration; don't convert Blueprint to C++ automatically — profile
  first, move what needs performance, contracts, or reuse."
- **Debug list (say two or three, not all):** one-frame delay if the weapon updates after the
  AnimBP evaluates · curve advancing by frame count instead of time/shot index · state not
  resetting on swap · authored and procedural layers double-applying recoil · wrong space
  (local/component/camera).
- **Profile:** representative scene, target hardware, Unreal Insights; the curve math is
  trivial — measure the skeletal work around it, and remember the cost model changes if
  similar work runs on every visible remote character.

### C2. "What belongs in Maya versus Unreal?"
> "Put the work where feedback and ownership are strongest. Maya: deformation, authoring,
> repeatable build tooling. Unreal: gameplay-context procedural behavior and runtime tuning —
> anything design needs to feel *in game*. No ideology — decide by iteration speed,
> determinism, quality, runtime cost."

### C3. "A pose is right in Maya, wrong in gameplay. Go."
> "Reproduce and reduce — one mesh, one animation. Then classify: import/reference pose,
> hierarchy or transforms, retargeting, runtime graph order, skinning, or LOD. Disable the
> runtime layers one at a time until it's authored data versus procedural. Then fix the
> *contract*, not just the asset — and add validation so that class of error can't come back."
*(That last sentence is the lead-level move — everyone else stops at the fix.)*

### C4. "How current are you with UE5's rigging toolset?" — the honest bridge, no apology:
> "I want to distinguish production experience from feature familiarity. I built the Valorant
> runtime rig before Control Rig existed, so the invariant problems — evaluation order,
> parameterized runtime behavior, authored-versus-procedural ownership — are old friends. I
> track the current toolset hands-on — Control Rig, Motion Matching, the Lyra and Game
> Animation samples — but I haven't shipped every newest UE5 feature, and I'd verify exact
> current API behavior before architecting against it."
**Never bluff a node name.** Recognize the invariant problem, then say how you'd verify the
version-specific answer.

---

# PART 4.6 — MOCK ROUND D: TEAM DYNAMICS & EQ
*(Merged 2026-08-11 from the Hermes session. Behavioral spine: **people and stakes → what I
noticed → how I adapted → action → result → reflection.** EQ isn't agreeableness — it's
reading the room, surfacing unspoken constraints, and changing your own approach.)*

### D1. "Someone resisted a tool or pipeline you built. Person, rollout, or design?"
> "My default assumption is the tool is wrong until proven otherwise — watch them work before
> defending anything. On the Maya↔Unreal tool, adoption wasn't automatic; trust was built by
> fixing the friction people actually hit, fast, not by advocating harder. If adoption is
> low, that's data. I don't force adoption to protect sunk work."

### D2. "Feedback that's just 'this doesn't feel good' — what do you do with it?"
> "Treat it as real signal with missing coordinates. Get to the moment: *when* — the wind-up,
> the hit, the recovery? Watch them play. Subjective feedback usually localizes to something
> tunable — anticipation frames, blend time, a cancel window. On Valorant that's exactly why
> the runtime rig existed: 'doesn't feel good' became a knob design could turn that day."

### D3. "A time you changed your mind after hearing a less-senior teammate."
*(Coached 2026-08-11. Te's instinct is a philosophy — "I try to hire people better than me;
brilliant people under me out-idea me all the time." **Good sentence, wrong slot.** A "tell
me about a time" question needs one time; philosophy-as-answer reads as evasion.)*

**The shape — one name, one disagreement, one changed mind:**
> [PICK ONE before the call — you had five reports on LoL you grew into senior and lead
> roles; choose a real instance, even a small one: a control convention they pushed back
> on, a tool UX call they won, a pipeline decision where they were right.]
>
> their idea → what I originally thought → why I changed → what shipped → **then the
> philosophy as the closer:** "…and honestly that's why I try to hire people better than
> me. It happens all the time, and it's supposed to."

The philosophy lands ten times harder as the last sentence of a real story than as a
substitute for one.

### D4. Player focus / "friend experience" — their mission language:
> "Player focus means starting from the behavior we're trying to create, then judging the tech
> by how fast the team can test it. And with a social game I'd look past whether an action
> feels good alone: can teammates *read* it, coordinate around it, recover from mistakes, and
> walk away with a shared story? My job is the feedback loop that keeps creators close to the
> playable result — so those answers come from play, not from taste."
*(Do not claim any old project measured "friend experience." The principle transfers; the
metric is new.)*

### ⭐ D4b. THE PLAYER STORY — three maxed League accounts
*(Added 2026-08-12 per Te's directive ①. **Do not leave the interview without saying this.**
It is the natural follow-on to D4, and it also answers "how do you decide what to build,"
"what makes a technical solution worth doing," and anything about player focus or readability.
Shiek in particular will hear it as evidence you judge tech by what reaches the player.)*

**The shape — four beats, ~45 seconds:**
1. **The credential, stated once and moved past.** *"I should say — I'm not just a person who
   worked on League. I've got three maxed accounts. I've been a player the whole time."*
2. **One specific pain point** you hit repeatedly as a player. Not a design complaint —
   one that a technical-art decision either caused or could fix.
3. **The effect on the experience** — what it cost you as a player, in a concrete moment.
4. **The transfer** — how living with that pain point changes what you prioritize now.

**[PICK ONE before the call — it has to be a pain point you actually lived.]** Candidates,
strongest first:

- **⭐ Readability decay as the skin catalog grows.** As a player you learn a champion's
  abilities by their read, and then a legendary skin changes the VFX and silhouette enough
  that in a teamfight you can't tell what just went off — on a champion you know cold. It's
  the same information, worse delivered. **Why this is the best one here:** teamLFG's own
  stated character-art bar is *"silhouette clarity at distance"* — you'd be describing their
  bar from the receiving end. And the transfer is exact: readability is a *contract* the rig
  and the VFX budget have to hold across every future variant, and it's cheap to hold if
  it's decided in pre-production and expensive to retrofit at year five.
- **The base rig you build in year one decides what year ten can ship.** As a long-term
  player you can feel which champions the newer skins can't fully commit to — the ambition
  outran what the original setup could carry. **The transfer:** this is the single strongest
  argument for spending pre-production time on the modular question, and you have both ends
  of it — you wrote the toolset at champion 87 *and* you've played the roster for a decade.
- **Responsiveness / input-drop feel.** The moments where the input registered but the
  animation made it feel dropped. **The transfer:** straight into B4b — feel lives in the
  first frames, and the rig's job is making anticipation cheap to iterate on.

**The line that makes it land, whichever you pick:**
> "That's the thing about having played it for ten years — I know which of our decisions
> the players are still living with."

⚠️ **Do not turn this into a critique of Riot.** You built part of that pipeline; the story
is "I've seen the long tail of decisions like the ones we're about to make here," not
"here's what my old employer got wrong."

### D6. "How do you mentor and grow tech artists?" *(added 2026-08-11 — JD verbatim: "mentoring and management of internal Tech Artists")*
> "The proof I'd point at: the five tech artists who reported to me on League grew into
> senior and lead roles — promotion outcomes, not vibes. My method is mostly two things.
> First, real ownership early — you grow by holding a system, not by holding tickets, so I
> give people a system and stay close enough to catch them. Second, I make the growth path
> visible: docs, walkthrough videos, and standards exist partly so juniors can self-serve
> their own learning instead of waiting for me to have time.
>
> I've also done it formally — rebuilt the character rig pipeline at Cogswell and mentored
> students through final-production setups. And I try to hire people better than me, which
> makes mentoring a two-way street — half of what I know about modern workflows came up
> from the people I was supposedly growing."

### D7. "How do you keep prototype speed from turning into long-term chaos?" *(tech debt)*
> "By deciding *on purpose* what's throwaway. The Riot rapid-proto loop was gray-model by
> design — half a day of modeling, half a day of rigging, two days of animation. We budgeted
> the throwaway, so nobody mistook it for production and nobody was tempted to ship it.
>
> The rule I use: prototype the riskiest assumption with the smallest system that can answer
> it. Interfaces, validation, ownership — the hardening — only gets built after the approach
> proves valuable. Hardening a guess is how you get chaos with good documentation.
>
> And the receipt that it works: the modular rigging components I built during Titan — a
> project being redefined under our feet — were built clean enough at the *component* level
> that eight of those characters survived the cancellation and shipped in Overwatch. The
> prototype died; the system didn't. That's the balance point I aim for."

### D5. Influence without authority — compact version:
> "I rarely win a decision by arguing harder. Align on the outcome, make each discipline's
> constraints visible in neutral language, and if it's still contested, build the smallest
> prototype that lets us compare behavior instead of opinions. Decide, commit, don't
> relitigate. Receipts: the RBF system replaced a manual process people were used to; the
> Maya↔Unreal tool turned a serial workflow into a trusted path; Tencent standards were
> adopted by teams I had no authority over."

---

# PART 5 — THE HARD ONES

| They ask | You say |
|---|---|
| **"Why did you leave Series.ai?"** | ⭐ **FINAL — drilled 2026-08-11. Three beats: SHORT → PROUD → AGAIN.** ① "Series.ai ran short on runway — the game and 3D teams were let go in June." ② "I'm proud of what I built there — the avatar pipeline took character creation from over a week to about five minutes." ③ "I'd do it again at a studio with the runway to see it through." **The answer may NOT end at "let go" — after that clause you are one-third done talking.** Rehearsal kept truncating there; guard against it. 🔴 Banned: leadership criticism, "pivoting multiple times," "layoffs monthly," "no light at the end of the tunnel," present tense, ending on the layoff. If probed once more: "Standard startup story — the money ran out before the product did. Nothing dramatic." Then stop. |
| **"You've been a Director. Is a Lead role a step down?"** | "Titles have moved around a lot in this discipline. What I care about is whether I'm still building — and the thing that pulled me here is that this role is explicitly Lead *and* IC in early stages. I don't want to stop having my hands in it. The directing years taught me how to set standards and run external teams; I'd rather apply that on a team where I'm also writing tools." |
| **"20+ years — are you going to be bored / are we too small?"** | "I've done ten-person from scratch at Tencent and I liked it more than the big-studio version. Small and undefined is where the decisions are real." |
| **"UE5 shipped title?"** | ⚠️ **Honest line:** "My shipped Unreal title is Valorant, which is UE4 — including a custom C++ plug-in, so engine extension not just content. My UE5 work is Star Atlas: PCG environment pipelines, skinned and Nanite exporters, look-dev tooling, performance standards. If you need someone who has shipped a UE5 title specifically, I'd be honest that I haven't." *(Star Atlas ship status is still an open question in the repo — don't claim it.)* |
| **"Where do you see yourself in five years?"** | "Running a tech art discipline on a game that's live and healthy, having hired the people who are better than me at the parts I'm worst at. Which for this team probably starts with real-time VFX." |
| **"Comp expectations?"** | ✅ **Already handled with the recruiter — don't re-open it.** "We've talked ranges and we're in the right neighborhood. I'd rather spend the time on the role." **Do not name a number, and do not ratify mid-band as final** — the package conversation happens at offer. |
| **"Where are you based / what timezone?"** | "I'm US-based out of **Redmond**, and I'm traveling at the moment." True and complete. Don't volunteer more; don't lie if pushed. Answer availability in *their* hours. |

---

# PART 6 — WHAT YOU ASK THEM

> **The standard, set by Te 2026-08-12.** Everything below numbered 1–16 is a *bank*, not the
> answer. Two or three questions have to be ones you genuinely want answered — about the
> company, the team, and the project — chosen because you're actually uncertain, not because
> they sound senior. Run each candidate through four tests:
> 1. What am I honestly uncertain or curious about here?
> 2. Why would their answer change whether I join, or how I'd lead?
> 3. Does it invite a real story, tension, tradeoff, or belief — rather than a rehearsed answer?
> 4. Could I ask a good follow-up to whatever they say?
>
> One should probe the **project**, one the **team or decision culture**, one the **company's
> long-term commitment**. Territories worth mining if the three below aren't right: what the
> team believes about friendship and belonging that the game must *prove* · the hardest
> unresolved disagreement shaping the game right now · the decision that was most painful to
> reverse · what would keep PlayStation investing for years · how feel-versus-system conflicts
> actually get decided and who owns the call.

## ⭐ The three you actually ask
*(Drafted 2026-08-12 against the standard above, from what's genuinely unresolved for Te in
this specific process. **Read them and confirm they're really your questions** — if one isn't,
replace it using the four tests. Wording is a starting point; say them in your own voice.)*

**① PROJECT — for Shiek. The roster-shape question, asked as a belief rather than a spec.**
> "What does this game have to prove about its characters for it to work? I'm asking because
> the technical answer follows from it — a roster where the characters are variations on a
> shared idea and a roster where each one is its own promise are two completely different
> pipelines, and in pre-production that's the decision that's expensive to change later.
> Where's your instinct on that right now, and how settled is it?"

*Why it's real: this is the single most load-bearing unknown for the first 90 days, and Te
can't plan the modular architecture without it. Follow-up either way: "what would have to
happen for you to change your mind about that?" — his answer tells you how decisions get made
here.*

**② TEAM / DECISION CULTURE — for either, best for Javier. The honest version of "am I alone?"**
> "As I understand it there's no character tech artist in the building right now — one
> environment TA, and you've brought Javier in from Bungie to vet this side. So I'd be the
> first. I've done first-and-only before and I like it, but the thing that decides whether it
> works is the second hire. Is there headcount behind this role, and how do you imagine the
> discipline growing — internal team, external partners, or both?"

*Why it's real: it's the actual difference between the Tencent version of this job (built a
team) and the Star Atlas version (four vendors, zero reports) — Te has done both and they are
different jobs. Also demonstrates he understood the org situation without being told.
Follow-up: "who does the character tech artist go to when they're stuck, before there's a
team?"*

**③ COMMITMENT — for Shiek. The one that comes from Te's own year.**
> "I'll be straight about where this question comes from: my last studio ran out of runway
> before the product ran out of road, and I'd rather ask than assume. teamLFG is new, it's
> a new IP, and it's inside PlayStation. What does the studio have to show, and by when, for
> the investment to keep coming? I'm not asking whether it's safe — I'm asking what we'd be
> working toward proving."

*Why it's real: Series.ai is the honest reason he cares, and naming that makes the question
land as candor rather than as due diligence. It also quietly reframes the Series.ai exit from
a liability into the source of a serious question — the interviewer hears someone who's been
through it and is thinking about the team's actual position.*
⚠️ **Tone discipline:** ask it curious, not anxious, and do not editorialize about Series.ai
past the one clause. If he gives a thin answer, take it gracefully and move on — pressing
twice makes it read as fear.

---

## The bank

**For Shiek (art direction / vision):**
1. "When you picture the character pipeline a year from now, what's the thing you're most
   afraid it won't be able to do?"
2. "How much variation does the roster need? Are these characters sharing a skeleton and a
   modular kit, or is each one bespoke?" *(This is the single most load-bearing technical
   question in pre-production and it signals you're already thinking about their problem.)*
3. "Marathon and Destiny are both heavily art-directed and technically demanding. What did
   you learn there about the art-and-tech relationship that you want to do differently here?"

**For Javier (borrowed craft vetter — updated 2026-08-11):**
4. "What's the engine and DCC reality on the ground at teamLFG — vanilla UE5, or is there
   Bungie-lineage tooling and thinking coming over with the team?"
5. "What did Marathon teach you about rigging for a live-service cadence that you wish
   you'd known at the start?"
6. "Since they've asked you to vet the character side — what do *you* think the first
   character tech artist in that building needs to get right in year one?" *(Ask this. It
   respects his actual role in the process, it gets you his honest read on the gig, and his
   answer tells you what he's reporting back to Shiek.)*

**Best of the Hermes bank (vault Interview Book has all ten — these four earn their slot):**
7. "How far along is the current rigging and runtime-animation architecture — are you looking
   for someone to **replace assumptions, harden a prototype, or scale something already
   proving itself**?" *(Instantly tells you what the first 90 days actually are.)*
8. "How are technical-art responsibilities divided between teamLFG and the broader
   Bungie/PlayStation organization?" *(Directly relevant — your other interviewer is borrowed
   from Bungie, so the answer explains the org you'd really operate in.)*
9. "What engine version and custom technology constraints shape the character pipeline?"
10. "When playtest feedback about feel is subjective or conflicting, how does the team turn
    it into a decision?" *(Shiek-bait, in the best way — it's his review-pipeline instinct.)*

**Added from the coverage audit (2026-08-11):**
11. "What's the biggest tech art bottleneck **right now**?"
12. "What are the key performance targets for the project?"
13. "How do art direction and tech art collaborate day to day here?" *(Shiek — invites him
    to describe the working relationship you'd be in.)*
14. "What does success look like for this role in the first 90 days?"
❌ **Don't ask "how much is hands-on vs. leadership?"** — the recruiter already told you
(IC-first, rigging pipeline then tools). Asking it live signals you weren't listening.

**Process / logistics:**
15. "What does the rest of the process look like, and is there an art or tech test?"
    *(Bungie-lineage studios commonly run paid art tests for senior roles — expect one.)*
16. "Is US Remote durable for this role, or is there a Bellevue gravity over time?"

---

# PART 7 — RAPID-FIRE NUMBERS DRILL

Say each out loud once before the call. All confirmed.

- Avatar creation: **over a week → about 5 minutes**
- **Darius, champion #87** — first champion in the new toolset; every champion since
- **5 direct reports** · **60+ artists** on the central tech art repo
- **8 characters** rigged during Titan shipped in Overwatch — Tracer, Reaper, Soldier: 76, Reinhardt
- **All 14** Xbox Avatar proportions, **every garment**, one RBF system
- **4 external vendor studios**, one quality bar, **zero internal reports**
- **15+ vehicles** · **80-joint** UCap facial system, **10 characters** through it
- **~10-person** studio stood up from zero at Tencent TiMi Seattle
- **5** prototypes built, **3 shipped** · **6** titles shipped at EA
- Valorant: **all agents, all weapons**, sole rigging TA supporting a team of **6–8**

**Voice check before you dial in:** built · developed · handled · managed · supported ·
partnered with · worked with · fostered. **Never "owned."** You are a multiplier and a core
part of the team, not the team's landlord — and today one of your two interviewers is the
senior rigging lead of the studio this team came out of.

---

# PART 8 — OPEN ITEMS (not blocking today)

- [ ] 🔴 **Substance answer** — the scripted version in B1 assumes the gap is real. Correct it if not.
- [ ] Portfolio: site unfinished, reel almost done, prototype and GitHub links still missing.
      If they ask for a reel, be straight that it's days away rather than sending a weak one.
- [ ] Origin of this process (recruiter? referral?) is still unrecorded — worth asking so the
      tracker is accurate.
- [ ] **Debrief within an hour of hanging up** — questions asked, what landed, what you
      fumbled. Template in [08-interview-guide.md](../../08-interview-guide.md) § Debrief Log.
