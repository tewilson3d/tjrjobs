# What Te Needs to Fill In

**Last processed: 2026-08-01.** Everything you answered has been folded into
`source-profile/`, `resume-master.md`, and `linkedin-template.md`. What remains below is
only what's still open.

Answer these however you like — talk them through with Claude, or edit this file
directly. Claude will write the answers into the right files.

---

## ✅ Dates — settled 2026-08-01

All three are applied across every document.

- **Tencent is now 2020 – 2022**, not 2020–2021. **There is no employment gap** between
  Tencent and Star Atlas, so the "what happened in 2021?" question is gone entirely.
  Star Atlas stays 2022 – 2024.
- **Riot is two roles, not three:** Lead on *League of Legends* **~2012 – 2014**, then
  **Principal ~2014 – 2017** covering cinematics and *Valorant*. Written with the tilde,
  so the promotion arc is visible but the years read as approximate.
- **Overwatch heroes:** Genji *and* Zenyatta, alongside Tracer, Reaper, Soldier: 76,
  Widowmaker, and Reinhardt — 7 of the 8 named.

*One note on the Riot dates: they're the only inferred numbers anywhere in your material.
If you can pin the actual year you moved off League, say so and the tildes come off.*

---

## 🔴 NEW — surfaced by the two JDs processed 2026-08-01

Both postings ask for something `source-profile/` has no record of. **Neither is claimed
on any resume until you confirm**, so these are gaps in the *record*, not necessarily in
your experience — which is exactly why they're worth five minutes.

- [x] ✅ **Profiling tools — folded in 2026-08-03.** Confirmed: **RenderDoc, NVIDIA
      Nsight, Unreal Insights** (only these three get claimed — PIX / Unity Profiler /
      Instruments stay off the documents). Netflix's hardest requirement is closed; that
      letter and resume were rewritten from gap-disclosure to strength.
- [x] ✅ **Performance optimization — folded in 2026-08-03.** Hands-on and whole-game:
      materials/texture optimization, frame-buffer analysis, per-tick cost, long-running
      game-logic profiling. Recorded in
      [source-profile/technical_programming.md](source-profile/technical_programming.md).
- [x] ✅ **Animation Blueprints — folded in 2026-08-03.** Built them; plus **Unreal Motion
      Matching, Lyra, and the Game Animation Sample**, tracking every new animation
      feature hands-on. Unknown Worlds's second qualification now fully met; Black
      Shamrock's motion-matching gap upgraded to hands-on-held. (Neural animation —
      DeepMimic/PFNN — still not claimed anywhere.)

---

## 🔴 OPEN — ComfyUI depth (raised by Te, 2026-08-15; not started by his call)

**The problem:** ComfyUI is one of Te's heaviest daily tools, and across every document
it currently amounts to a product name in a skills row plus "node-based workflows beyond
prompting." That's thin for the Track D / generative-AI applications, where ComfyUI *is*
the job and the reader is someone who will know the difference between using it and
engineering in it. Every other deep skill in `source-profile/` has systems, scale, and a
metric behind it; this one doesn't yet.

**What to build when Te's ready** — a proper ComfyUI section in
[source-profile/technical_programming.md](source-profile/technical_programming.md),
sourced from an interview, not from inference. Questions worth asking:

- **Custom nodes** — has he written any in Python? What did they do, and are any public?
- **Workflow architecture** — how large do his graphs get? Staged/multi-pass generation,
  conditional routing, batch/queue automation, API-mode invocation from other tools?
- **What he wraps it in** — the Avatar Creator, the video tool, and the pixel-art tooling
  are all ComfyUI + Python. How much of the value is the graph vs. the wrapper?
- **Control stack** — ControlNet, IPAdapter, inpainting/outpainting, regional prompting,
  upscaling/refiner passes, seed and consistency strategy across batches.
- **LoRA loop** — training in PyTorch is already recorded; how does the trained model get
  back into a production graph, and how is quality judged?
- **Deployment and reproducibility** — where do the workflows run, who runs them without
  him, how are versions and guardrails handled?
- **A number** — workflows built, teams served, generations run, hours saved. Any one of
  these turns the section from credible into concrete.

**Where it lands once captured:** a dedicated block in `technical_programming.md`, a
strengthened Track D opener in [resume-master.md](resume-master.md), and a real bullet
(not a skills-row mention) on generative-AI variants. Until then, packets keep the
current one-line phrasing — nothing is overclaimed in the meantime.

---

## 🟡 QUICK CHECKS

- [x] **EA studio = Redwood Shores** ✅ confirmed 2026-08-01. Applied everywhere.
- [x] **AI stack complete** ✅ confirmed 2026-08-01. The list in
      [source-profile/technical_programming.md](source-profile/technical_programming.md)
      is final: ComfyUI · Stable Diffusion · Flux · Gemini image · ControlNet ·
      Hugging Face · LTX · WAN · Runway · Tripo · Meshy.ai · Hunyuan3D · Qwen · Move.ai ·
      LoRA training · PyTorch · diffusers · transformers · Claude/GPT APIs.

---

## 🔴 PORTFOLIO — now the highest-leverage work in the whole search

Your answers turned this section from "unknown" into a short, concrete punch list. For
technical art the portfolio routinely outweighs the CV, and four of these are close to
done.

- [ ] **The two personal games built with an engineering friend** *(new 2026-08-13 —
      now claimed in the Unity resume summary)*: engine, titles, playable links,
      timeframe, and what was Te's half vs. the engineer's. Details wanted in
      [source-profile/project_02.md](source-profile/project_02.md). If they're Unity,
      the Unity summary wording upgrades.
- [on website ] **Links to the five HTML5/mobile prototypes.**
      *You asked why and where.* **Why:** every other claim on your resume asks a stranger
      to take your word for it. A playable link is the one thing they can check in ten
      seconds, and for hybrid TA/developer roles "ships games, not just tools" is a claim
      most technical artists can't make at all. **Where:** three places —
      (1) the LinkedIn **Featured** section, which is the highest-traffic real estate you
      own; (2) a `Selected Work` line in the resume contact block for Track C
      applications; (3) named in cover letters where prototyping speed is the ask, which
      Netflix explicitly is.
      **If they're already on tewilson.exe.xyz, the site URL may be enough** — the ask is
      really: is there a direct, obvious path from the homepage to something playable in
      one click? If yes, no separate links needed. If they're buried, that's the fix.
- [ ] **GitHub username / URL.** Confirmed to exist; should be in the contact line.
- [ ] **The gamescom talk** — title, year, and a recording link if one exists. A
      conference talk is a Principal/Director-ladder credibility signal and it is
      currently invisible on every document you have.
- [ ] **Finish tewilson.exe.xyz.** It's the URL on every resume and cover letter.
- [ ] **Finish the demo reel.** It gates rigging-heavy applications.

### ✅ The Avatar Creator — status corrected 2026-08-02

Your note, folded in: **the keys are expired, not lost** — renewing them is a funding
question, not a technical one. The **local version works fine**; only the hosted web
version is limited without paid API keys. **A GitHub repo and a URL page for it exist**
— and your "it needs work" is your own bar, not a reader's.

That last point matters more than you're giving it credit for: **recruiters don't judge
a portfolio piece against your internal standard — they judge it against the other
candidates' portfolios, which mostly don't exist.** A working local demo of
prompt → avatar in Maya/Blender is already above the field.

What this changes about the plan:

- [ ] **The screen recording is now clearly the move, and it's fully unblocked.** The
      local version works — record prompt → avatar there. No keys, no hosting, no spend.
      Free-tier workarounds for the web version can wait indefinitely; don't let that
      engineering problem gate the job search asset.
- [ ] **Send the Avatar Creator GitHub + URL page links** — same ask as the prototypes:
      they go in LinkedIn Featured and AI-track cover letters. "Needs work" is fine;
      a README line saying *"hosted demo currently offline — local install works, video
      below"* is honest and costs nothing.
- [ ] Don't spend money on API keys for the search. If an AI-track process gets serious,
      a live demo *in the interview* off the local version beats a hosted page anyway.

---

## 🟢 STILL UNKNOWN — and that's fine

These came back as "unknown" and the documents have been written so they **don't need
them.** Listed only so nobody re-asks:

| Gap | Why it's fine |
|---|---|
| Xbox Avatars user reach | Written as "platform-wide on Xbox." **Don't estimate** — a wrong platform number is what a Microsoft interviewer would catch. |
| RBF garment count | "Every garment" is a complete-coverage claim; it needs no count. |
| Series Entertainment generation volume | The week → 5 minutes metric carries the entry on its own. |
| Star Atlas total vendor artists | "4 vendor studios" is sufficient and specific. |
| Bonfire milestone name | *Arkheron* was long unannounced — check what's public before naming anything. |

---

## PREFERENCES — needed before offers arrive, not before applying

### Comp specifics
- [ ] Final comp at Series Entertainment *(private — for your own math, never disclosed)*
- [ ] Equity preference: RSUs / options / cash-heavy?
- [ ] Minimum acceptable equity
- [ ] Minimum sign-on bonus
- [ ] 401(k) match minimum
- [ ] Target annual bonus %

### Relocation — ✅ answered 2026-08-10

Te: *"I'm willing to relocate"* — offer-dependent, not country-gated. Remote stays the
preference; location is no longer a screen. Nine postings unblocked at once. **What's left
is the practical layer, and it comes up in first calls:**

- [ ] **Are you currently in Thailand?** Living there, moving there, any visa or residency
      status? This is the last piece of the Thailand-track question and it decides how
      "local" gets played in nine conversations — including Chakrawiu, which offers visa
      support for international candidates.
- [ ] Any country you'd rule out despite being open in general?
- [ ] Would you want relocation costs covered, or is that negotiable away for base?
- [ ] Anyone moving with you? (Changes the package you should be asking for.)

### Working conditions
- [ ] Preferred working hours / acceptable overlap window
- [ ] On-call tolerance
- [ ] PTO minimum
- [ ] Health insurance: individual or family?
- [ ] Crunch tolerance — zero, or occasional pre-milestone?
- [ ] Meeting load tolerance
- [ ] Side project / IP assignment policy — how much does this matter?
- [ ] **IC vs. director: which do you actually want day to day?** You're open to both,
      but when two offers land this decides it.
- [ ] What would make you say yes even if comp were merely OK?

> **Note:** Series Entertainment's runway is short, which is a reason to move *deliberately* — not a
> reason to take a low offer. Settle the floor before any offer conversation starts.
> See [09-negotiation-guide.md](09-negotiation-guide.md).

---

## NETWORK — the highest-conversion channel you have

20+ years across seven studios. Referrals convert far better than portals, and a
referral is the most reliable way to get a **remote exception** on a hybrid-posted role.

Brainstorm 30 names, then filter. Don't self-censor on the first pass.

- [ ] **Riot** (2012–2017) — who's still there? Who left and where did they go?
      *(5 direct reports and 60+ artists on your repo is a real starting list.)*
- [ ] **Blizzard** (2010–2012) — who did you report to? You worked across tech art,
      design, animation, and engineering, so this is broader than it looks.
- [ ] **Microsoft / Xbox** (2017–2019)
- [ ] **Tencent TiMi** (2020–2022) — including **the Bonfire artist who moved with you**
- [ ] **EA** (2005–2010) — **including anyone from the ESC / UCap group.** A 20-year-old
      thread, but a distinctive one worth pulling.
- [ ] **Star Atlas** (2022–2024) — plus contacts at the 4 vendor studios
- [ ] **Bonfire** (2019–2020) — they offered you full-time; that's a warm door
- [ ] Anyone at the Tier 1 companies in [04-companies-guide.md](04-companies-guide.md)

*Goes into the Network Inventory in [10-outreach-guide.md](10-outreach-guide.md).*

---

## Suggested Order

1. **Prototype + GitHub links** (10 min) — cheapest credibility you can buy
2. **The gamescom talk details** (10 min) — a talk is a ladder signal you're not using
3. **Avatar Creator screen recording** (an afternoon) — highest ROI in the repo
4. **Network** — before mass-applying
5. **Preferences** — before offers land

*Nothing here blocks applying anymore. The dates are settled and the source profile is
current — the remaining items all make a strong package stronger.*

---

## If you don't know a number

Estimate honestly and say so — "~40 champions" beats no number, and a defensible
approximation is normal on a resume. What you must never do is invent a number you
can't stand behind in an interview.

If you genuinely can't estimate, use **scope** instead of scale:
*"across three disciplines and two studios"* still beats a bare verb.

---

## Answered 2026-08-10 — folded into the source profile

- **AI coding assistants: yes — Claude Code and Codex.** Recorded in
  [source-profile/technical_programming.md](source-profile/technical_programming.md).
  This was invisible on every document until now, and reqs have started asking for it by
  name. **Put it on every AI-forward application** — it's a different claim from the
  AI-product work at Series Entertainment, and both belong.
- **Tool how-to videos: yes, some** — *"not a ton, but I can do it."* Recorded in
  [source-profile/02_core_capabilities.md](source-profile/02_core_capabilities.md) under
  Documentation & Enablement. **Framing rule: claim it as tool documentation and
  enablement, never as end-to-end video production** (planning, editing, voiceover,
  finishing as a craft). The two are different jobs and the distinction has to hold.
- **French: none.** Relevant to Quebec and France postings. The Asobo letter names it
  directly and stays in English.
- **Relocation: open, offer-dependent.** See the Relocation block above.

---

## Answered 2026-08-01 — archived

<details>
<summary>Everything below is already folded into the source profile. Kept for reference.</summary>

**Location** — removed from all resumes and cover letters at your request. LinkedIn's
profile location field is the one deliberate exception (it's a recruiter search filter;
blank drops you out of results).

**Website** — now `https://tewilson.exe.xyz/` everywhere.

**Blizzard / Overwatch** — modular rigging components, animation workflow tools,
importers/exporters, cloth tools and setup · 8 characters survived Titan into Overwatch ·
8–12 artists used the tooling · worked across tech art, design, animation, engineering.

**League of Legends** — Darius (#87) first champion in the new system, every champion
since · 5 direct reports · 60+ artists on the central repo · believed still in use.

**Avatar Creator** — over a week → ~5 minutes · all game teams, community-facing by
design · Stable Diffusion, Flux, Gemini image, Tripo, Meshy.ai, Hunyuan3D.

**RBF clothing** — every garment · replaced the artists' single biggest bottleneck ·
program eventually killed.

**Star Atlas** — 4 vendor studios · 15+ vehicle assets · look-dev tool was about
standards, not speed · no internal direct reports.

**Tencent TiMi** — 4 creatures · 2 teams adopted the standards · ~25-person brand-new
studio under J3 · project cancelled, unannounced.

**Valorant** — all agents and weapons · team of 6–8 · **systems survived to launch** ·
**runtime rig in UE4 (pre-Control Rig) driving recoil, lean, first-person actions** ·
**asynchronous bidirectional Maya↔Unreal environment tool** with Maya scene assembly and
a custom UE4 plug-in reading JSON, placing essentially every object in the environment.

**Bonfire** — 5-person team · Unity tools got content into the game · shipped a milestone ·
contract role, offered full-time, left with another artist to help stand up Tencent Seattle.

**EA** — 10 golfers through UCap · built with engineering, not solo · IC throughout ·
Redwood Shores · UCap lineage traces to ESC Entertainment (*The Matrix*).

**Series Entertainment departure** — startup running out of runway. Neutral, clean answer prepared
in [source-profile/experience_01.md](source-profile/experience_01.md).

</details>
