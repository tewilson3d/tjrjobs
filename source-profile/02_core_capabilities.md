
# Core Capabilities

## Character & Creature Technical Art

• Character, creature, and monster rigging (games + cinematics)
• Facial rigging — **FACS-based and feature-animation-style systems; custom joint-based
  tool mimicking blendshape/FACS behavior (Riot cinematics era)**; historically also
  worked with the UCap performance-capture system at EA *(worked with, not built: Te,
  2026-09-18, see [experience_08.md](experience_08.md))*
• Weapon rigging systems
• Vehicle rigging across DCC and Unreal
• RBF-driven deformation systems (auto-fit clothing across 14 avatar proportions)
• Skinning, deformation, and corrective systems
• Rig standardization across distributed/central teams

## Garment & Apparel Technology — a 20-year through-line

Named by Te, 2026-08-16: *"in the gaming industry we have to make clothing and fashion and
all the technicality of that — and with AI it's retrofitting clothes onto avatars."* The
record backs this fully; it has just never been assembled in one place, which is why
fashion/apparel-facing applications read weaker than they should. **Four verbs, four eras,
all sourced:**

| Verb | Where | Evidence |
|---|---|---|
| **Simulate** | Blizzard, 2010–2012 | Cloth tools, cloth setup, and cloth simulation for the 8–12 person character team during Titan→Overwatch ([experience_07](experience_07.md)) |
| **Ship at cosmetics cadence** | Riot, 2012–2014 | Led tech art for the champion **and skins** teams — skins are cosmetic outfits, released continuously on a live-service schedule ([experience_06](experience_06.md)) |
| **Fit to bodies** | Microsoft, 2017–2019 | RBF system auto-fitting **every garment across all 14 Xbox Avatar body proportions**, replacing manual per-proportion fitting ([experience_05](experience_05.md), [project_01](project_01.md) §2) |
| **Generate** | Series Entertainment, 2024–2026 | The generative workflows that produced the character and outfit content for *Choices: Stories You Play* during his tenure ([experience_01](experience_01.md) — note the boundary there; do not widen to "all content in the game") |

Plus the supporting stack: Unreal Cloth, Anim Dynamics, Rigid Bodies; ragdoll and cloth
simulation; skinning, deformation, and corrective systems.

**Why this matters:** any single one of these reads as an incidental bullet. Together they
are a *specialization* — clothing on bodies, solved four different ways over twenty years,
ending in generative. That framing is the spine for fashion, apparel, eCommerce-visuals,
avatar/cosmetics, and character-customization roles. [experience_07](experience_07.md)
already flagged the Blizzard→Microsoft half of it as "a recurring specialty, not a one-off."

⛔ **Scoped — and demoted the same day (Te, 2026-08-16).** This is real and worth keeping
as *evidence*, but **it is not the lead framing on AI roles, and it never opens a
document.** Te's correction: on generative-AI postings the headline is the AI generative
workflow work itself — ComfyUI, current models and techniques, LoRAs and video LoRAs,
"my whole experience at Series was creating AI generative workflows for our products and
teams." The games history comes *after*, and is framed as **pipelines that support massive
content volume moving through production** — skins, outfits, characters, all of it — not as
garment craft. Leading with the games/garment story makes an AI application read as a games
application. Never restructure `resume-master.md` around this.

## ✅ Cloth systems named (Te, 2026-08-19) — closes the long-standing [NEED]

**Chaos Cloth and NvCloth: hands-on, NOT production.** Te's words: *"I've used Chaos and
NvCloth, but I have not used it in a production setting."*

**The distinction is the whole answer, and it cuts both ways:**

- 🟢 **Production cloth simulation: yes.** Blizzard, 2010–2012 — cloth tools, cloth setup, and
  cloth simulation for the character team, and 8 Overwatch heroes shipped through it. That is
  shipped production cloth work and it is not in question.
- 🟡 **Chaos Cloth and NvCloth specifically: hands-on, no shipped title.** Both may be named in
  a **skills row** (an accurate familiarity claim) but **never in an achievement bullet**, and
  never with "shipped", "production", or "optimized in production" attached.

**Not used at all, do not claim:** Kawaii Physics, Spring Controller (Te, 2026-08-19).

**The interview answer follows the house pattern** — name the real level, then show the
transfer, same shape as the MotionBuilder and Niagara answers: production cloth simulation
shipped at Blizzard, Chaos and NvCloth hands-on but not on a shipped title, and the solver
concepts underneath (constraint solving, collision handling, LOD and perf budgets) are the same
ones he has tuned in production for twenty years. Do not let it drift into implying shipped UE
cloth.

⚠️ **This matters for UE physics-animation reqs**, which routinely ask for 精通 mastery of both
solvers *with* 实际项目落地经验 (real shipped experience). He clears "production cloth", not
"production UE cloth". See
[applications/2026-08-19-tencent-roco-kingdom-physics-animation-ta](../applications/archive/2026-08-19-tencent-roco-kingdom-physics-animation-ta/notes.md).

**Still open — [NEED — Te]:** Maya nCloth, Marvelous Designer, Houdini Vellum: used or not?
And the *Choices* garment volume.

## Pipeline Architecture

• Character and animation pipeline design across Maya, Blender, Houdini, Unreal, Unity
• Cross-DCC pipeline interoperability
• Asset review and approval tooling (Unreal look-dev review tool for daily approvals)
• Procedural environment pipelines (Unreal PCG)
• Animation libraries and data-transfer pipelines
• Game-content creation pipeline ownership across first-party studios

## Tools Engineering

• Python tool development for rigging and animation teams
• Qt / PySide UI development
• Maya API
• Maya, Blender, and Unity artist-facing tools
• Central tech art code repository management (shared across a multi-studio org)
• **AI-assisted development — Claude Code and Codex** (confirmed 2026-08-10)

## ⭐ Working method — how Te's tools actually originate (confirmed 2026-08-11)

> **He animates with the rigs he builds.** Not a smoke test — he actually animates with them.
> Every point of friction he hits becomes the next tool.

In his words: *"I find it is extremely important to animate with the rigs you make. Every
time I do this — this is a pain point, we could do something here."*

Self-description that travels well (2026-08-11): **"game developer first, tech artist
second"** and **"T-shaped developer"** — Riot's own term, which Te uses accurately: deep in
one craft, broad across development, with a working eye for design — the person giving
useful gameplay feedback in playtests, not only discipline feedback.

The companion thesis (2026-08-11): **"The rig supports the animators. If an animator is
fighting the rig, the rig is no good."** And the discipline boundary that goes with it: Te
gives feel feedback *as a player* ("this felt disconnected here"), keeps the dialogue open —
but the ownership of the animation falls on the animator, never on him. Five years as an
animator is why he holds that line.

**Why this is a headline fact and not a footnote.** It is the *mechanism* behind twenty years
of tool-building, and it explains the outcome that's otherwise hard to prove: **his tools get
adopted.** Most riggers deliver a rig and never animate with it, so their tools solve the
problems they imagine animators have. Te's tools solve problems he personally hit while
animating. That's also why the **animator-first origin** (his first five years) is load-bearing
career context rather than trivia — it isn't a former life, it's still the method.

**Where to use it:** any question about tool adoption, working with animators, how he decides
what to build, his approach to rigging, or what makes a good technical artist. It is one of
the strongest "one story, many questions" assets in the profile — and it is the direct answer
to any JD that says the rigs should *delight animators*.

## Documentation & Enablement

• **How-to videos for the tools he built** (confirmed 2026-08-10). Te's own framing:
  *"I've made video documents of how-to tools before. Not a ton, but I can do it."*
  **Write it as tool documentation and enablement, not as video production.** The honest
  claim is that he has recorded walkthroughs explaining his own tools to the artists using
  them — real, repeated, and directly relevant wherever a posting asks for technical
  content or developer-facing explanation. It is **not** a claim to end-to-end video
  production (planning, editing, voiceover, delivery as a craft), and it should never be
  stretched into one.
• Mentoring — college-level character TD mentorship program (see [education.md](education.md))
• Cross-studio standards documentation (Tencent HQ rigging standards)

## AI / Generative Production

• AI-powered production pipelines for narrative, art, character, and marketing teams
• Prompt-driven content tooling (Avatar Creator running in Maya, Blender, and HTML)
• Prompt-driven video editing / layout and imagery generation
• ComfyUI, Stable Diffusion, ControlNet
• **LoRA training and fine-tuning** — custom models for style/character consistency
• **PyTorch, diffusers, transformers** — building with the ML stack directly
• LLM API integration (Claude, GPT) for prompt-driven tooling
• AI-augmented content workflows for production art teams

*Depth note: this is model training and ML engineering, not just tool usage.*

## Modeling & Sculpting

Confirmed by Te, 2026-09-05:

• Modeling is not his day-to-day responsibility, but he has hands-on modeling experience
  and is comfortable controlling edge flow and kitbashing assets
• Extensive sculpting experience, with comfort depending on the visual style; less
  experience with high-frequency surface detail
• Comfortable using AI-assisted techniques to generate models and textures and bring
  them into his workflow

## Game Development

• Prototyped games for mobile and HTML5 in Three.js, Phaser, and Unity, taking three to
  public release (public and playable by anyone, confirmed 2026-08-18). Five were built;
  the resume states the shipped count only, see [experience_01.md](experience_01.md)
• Three.js, Phaser, Unity
• Custom pixel-art tooling
• Real-time performance and quality benchmarking

## Leadership & Direction

• Technical Art Director — studio-level technical standards
• Team leadership with direct reports (League of Legends champion + skins tech art)
• External vendor studio management (animation, rigging, vehicle teams)
• Cross-functional partnership with Art Directors, Tech Directors, and engineering
• Quality and performance standard setting for art pipelines
• Cross-studio standardization (Tencent HQ rigging standards)
• First-party developer support and technical evaluation
• Mentoring — including a college-level character TD mentorship program

### Remote collaboration: Discord virtual office

Confirmed by Te, 2026-09-05: helped establish a remote-team Discord server where each
person had a dedicated voice channel, described as their "cube." Being in the channel
meant being in the office and working. The team had an open-door policy: colleagues could
hop in to ask questions, review work together, or share a screen. Te considers this the
best remote collaboration setup he has used. Employer, exact hours, and measured
productivity results were not specified; do not infer them.

## Programming Languages

Python (primary) · C# · C++ · TypeScript · JavaScript · HLSL/GLSL · MEL · HTML5/CSS

*See [technical_programming.md](technical_programming.md) for the full stack and the
listing philosophy — keep the resume lean, tailor breadth per posting.*
