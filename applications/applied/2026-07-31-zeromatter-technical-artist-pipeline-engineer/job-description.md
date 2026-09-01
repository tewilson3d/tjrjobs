# Technical Artist: Pipeline Engineer — Zeromatter

**Company:** Zeromatter
**Role:** Technical Artist: Pipeline Engineer
**Location:** ⚠️ **Not stated anywhere on the posting or the jobs index**
**Compensation:** ⚠️ Not stated
**Source:** https://zeromatter.com/job/technical-artist-pipeline-engineer
**Captured:** 2026-07-31

> ✅ **Verbatim capture.** The site is a Next.js client-rendered app, so the page returns
> an empty shell to fetchers. This text was extracted from the application's own JSON
> payload — it is the posting's exact wording, not a summary.

---

## Description

> As a Technical Artist: Pipeline Engineer at Zeromatter, you'll build the systems that
> enable our team to create photorealistic simulation environments at unprecedented scale.
> You'll develop the tools, automation, and workflows that transform complex simulation
> requirements into production reality. This role combines technical programming expertise
> with artistic understanding to build pipelines that empower both our team and our
> platform to deliver next-generation simulation capabilities.

## Scope

- Build CI/CD systems for our content pipelines.
- Build tooling to speed up artist workflows.
- Build and maintain tooling in Maya for asset creation.
- Create tooling to help manage massive content libraries.
- Develop new pipelines to scale content creation.
- Create asset validation systems.

## Qualifications

- 5+ years of experience as a tech artist/engineer in VFX, simulation, or games.
- Passion for tooling and testing.
- Experience shipping massive amounts of content.
- Deep knowledge of Python.
- Bonus: Rust experience.
- Bonus: React experience.
- Bonus: Familiarity with Machine Learning.

---

## Company Context

Zeromatter builds **a cloud-based sensor simulation platform** for robotics and autonomous
systems. Stated mission: *"accelerate how robotics and autonomy is built, tested, and
trained by leveraging simulation."*

- **Codebase:** "primarily Rust alongside C++, Python, and TypeScript"
- **Content tooling:** Houdini for environment creation; Maya for asset creation
- **Stage:** describes itself as a "small-scale startup"; says its technology is "being
  used by well-known companies"
- **Culture:** working "unencumbered by office politics or team boundaries"
- **21 open roles**, heavily engineering: robotics, controls, physics simulation, ML,
  rendering, platform/infra
- **Contact:** careers@zeromatter.com

**This is not a game studio.** It is a simulation infrastructure company where the "content"
is photorealistic worlds used to train and validate robot perception. The technical-art
craft transfers directly; the domain does not.

---

## Extracted Keywords (tailoring targets)

`pipeline engineer` · `content pipelines` · `CI/CD` · `artist workflow tooling` ·
`Maya tooling` · `asset creation` · `massive content libraries` · `scale content creation` ·
`asset validation systems` · `tooling and testing` · `shipping massive amounts of content` ·
`Python` · `simulation` · `VFX` · `photorealistic` · *(bonus)* `Rust` · `React` ·
`machine learning`

## Fit Assessment

**Strong — the best non-games fit in the pipeline.** Nearly every scope line maps to
something Te has actually built:

| Their scope line | His evidence |
|---|---|
| Build and maintain tooling in Maya for asset creation | 20 years of Maya + Maya API tool development; mGear 3.0 contributor |
| Build tooling to speed up artist workflows | The through-line of his entire career |
| Create asset validation systems | Unreal look-dev review tool at Star Atlas — carried **daily asset approvals** |
| Develop new pipelines to scale content creation | LoL champion pipeline; Xbox Avatars RBF auto-fit; Star Atlas vehicle toolset |
| Create tooling to manage massive content libraries | Animation libraries for the Massive crowd pipeline (Gener8Xion); central tech art repo at Riot |
| Experience shipping massive amounts of content | LoL skins at live-service cadence; all 14 Xbox Avatar proportions; outsourced UE5 production |
| Deep knowledge of Python | Primary language for 20 years |
| Bonus: Machine Learning | **Well above "familiarity"** — LoRA training, PyTorch, diffusers |

### Genuine gaps — do not paper over

- **CI/CD for content pipelines** — Te has built pipelines and validation/review tooling,
  but `source-profile/` contains **no evidence of CI/CD systems specifically** (no Jenkins,
  GitHub Actions, TeamCity, build automation). The adjacent truth is real (automated
  validation, review gating, reproducibility guardrails at Series.ai) and that's what the
  letter claims — but if asked about CI/CD by name, that's a learning curve, not a credential.
- **Rust** — not held. Bonus only. Not claimed anywhere in the packet.
- **React** — not held. He has TypeScript, JavaScript, Three.js, Phaser, and HTML tooling,
  but React specifically is **not** in `source-profile/`. Bonus only. Not claimed.

### Blocking unknowns

- [ ] **Location / remote policy — not stated.** Remote is Te's default requirement
      (`03-jobs-guide.md`). Ask before investing further.
- [ ] **Compensation — not stated.** Floor is $150k, target $220k+.
- [ ] Startup stage and funding unknown — worth diligence given the comp floor.
