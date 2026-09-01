# 2 · STORIES & NUMBERS — the evidence

## SIGNATURE LINES — say these
- **"I animate with every rig I build — that's where the tools come from"**
- **"The rig supports the animators. If they're fighting the rig, the rig is no good"**
- "One-offs become new components — the system absorbs weird characters, never forks"
- "Shared core, local override, nobody forks" *(rigs AND the Riot repo — same philosophy)*
- "Don't optimize the queue — **delete it**" *(RBF)*

## STORY → NUMBER (one breath each)
| Story | The line |
|---|---|
| **Avatar Creator** | week+ → **~5 min** · Maya + Blender + browser · ComfyUI/Python 
| **LoL toolset** | **Darius #87** first through it → every champion since · squash/stretch native · stretchy arm @ min bones |
| **Riot repo** | Perforce · all teams pull core + own overrides · **1 of 3 main contributors**, helped manage |
| **Riot leadership** | **5 reports** grown to senior/lead · repo used by **60+ artists** |
| **Rapid proto loop** | model ½–1d · rig ½d · anim 2d → **playable in ~4 days**, design PLAYS it |
| **Valorant rigging** | ALL agents + weapons · sole rigging TA for team of **6–8** · **shipped on it** |
| **Runtime rig** | UE4 pre-Control-Rig · 2D curve → joint/aim → AnimGraph additive · **became THE recoil method** |
| **Env tool** | **every column, every crate** · per-object identity · custom UE4 **C++ plug-in** · v1 architect |
| **Blizzard/Titan** | modular components + cloth tools · **8 chars shipped in Overwatch** (Tracer, Reaper, S:76, Reinhardt) |
| **RBF garments** | **every garment × all 14** Xbox proportions · killed the #1 art complaint |
| **UCap facial** | **80 joints** · capture → in-game pipeline · **10 characters** · Matrix/ESC lineage |
| **Tencent 0-to-1** | new studio ~**10 people** · **HIRED the team** (all but anim dir, some ex-Bungie) · HQ standards adoption |
| **Star Atlas** | **4 vendor studios**, one bar, ZERO internal reports · **15+ vehicles** · skinned+**Nanite** exporters · PCG |
| **Series.ai proto** | **5 built, 3 shipped** HTML5/mobile · Unity, Three.js, Phaser |
| **EA years** | **6 titles** · Dante's Inferno, Godfather II, Simpsons |

## MATCH THEIR QUESTION → STORY
- prototype experience / find fun fast → **RAPID PROTO LOOP**
- delight animators / adoption → **ANIMATE WITH OWN RIGS** + how-to videos
- modular rigging → **Blizzard → LoL → Star Atlas + mGear** (say all four = receipts breath)
- feature quality in real-time → **UCap 80-joint**
- moment-to-moment feel (FPS/runtime) → **RUNTIME RIG** · (melee/montage → B4b, NOT Valorant)
- bottleneck / single point of failure → self-serve + proto loop + **"I'll flag the hire — I've hired before"**
- external / outsource → **Star Atlas 4 vendors** (influence, not authority)
- comedic/stylized → **Simpsons + LoL** · "stylized is HARDER — anatomy stops being ground truth"
- belonging/mission → **identity = skins + Avatars** · readability of teammates
- 0-to-1 / incubation → **Tencent** (+ Titan, + Series.ai)
- documentation → cross-studio standards + **tool walkthrough videos** ("enablement, not production")
- introduce new features / presentations → **demo live → video + docs** · Tencent HQ adoption (zero authority) · spoken publicly · Cogswell
- mentoring → **5 reports → senior/lead** · Cogswell program · closer: "hire people better than me"
- tech debt / proto-chaos → **"we budgeted the throwaway"** (gray-model by design) · Titan components survived → Overwatch
- perf/stability WAR STORY → **[PICK ONE incident]** symptom → tool → cause → fix → proof

## PERF (only these 3 tools by name)
**RenderDoc · NVIDIA Nsight · Unreal Insights Renderdoc** — whole-game · materials/texture · per-tick · long-run logic

## UNREAL DEPTH (if screened)
UE4+UE5, 2017–2024, 4 employers · custom C++ plug-in · Control Rig · AnimBP (built) ·
Motion Matching/Lyra hands-on · PCG · Nanite exporters · MetaHuman
⚠️ shipped Unreal title = Valorant = **UE4** — Scar Atlas shipped UE5 title
