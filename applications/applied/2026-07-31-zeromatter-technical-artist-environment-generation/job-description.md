# Technical Artist: Environment Generation — Zeromatter

**Company:** Zeromatter
**Role:** Technical Artist: Environment Generation
**Location:** ⚠️ **Not stated anywhere on the posting or the jobs index**
**Compensation:** ⚠️ Not stated
**Source:** https://zeromatter.com/job/technical-artist-environment-generation
**Captured:** 2026-07-31

> ✅ **Verbatim capture** — extracted from the site's own JSON payload, not summarized.

---

## Description

> As a Technical Artist focused on Environment Generation at Zeromatter, you'll create the
> procedural systems that build hyper-realistic worlds for autonomous systems to explore
> and learn from. You'll leverage Houdini and our proprietary tools to craft diverse
> environments that challenge and validate robotic perception systems. This role offers the
> unique opportunity to blend artistic vision with technical expertise while pushing the
> boundaries of what's possible in simulation.

## Scope

- Leverage Houdini and in-house tooling to build procedural systems to generate
  photorealistic environments.
- Build tooling to speed up artist workflows.
- Work with our rendering team to develop and polish new features.
- Develop new pipelines to scale content creation.
- Work with outsourcers to create quality content.

## Qualifications

- Professional experience as an artist/tech artist in VFX, simulation, or games.
- A strong portfolio with relevant examples of your work.
- Experience developing tooling in Houdini for production workflows.
- Deep knowledge of Vex and Python.
- Passion for creating high quality 3D environments and the tooling necessary to automate it.
- Bonus: Familiarity with Machine Learning.

---

## Company Context

See [the Pipeline Engineer packet](../2026-07-31-zeromatter-technical-artist-pipeline-engineer/job-description.md#company-context)
for full company notes. Summary: cloud-based **sensor simulation platform for robotics and
autonomy**; Rust/C++/Python/TypeScript codebase; Houdini for environment creation;
self-described "small-scale startup"; 21 open roles; careers@zeromatter.com.

---

## Extracted Keywords (tailoring targets)

`environment generation` · `procedural systems` · `Houdini` · **`Vex`** · `Python` ·
`photorealistic environments` · `artist workflow tooling` · `rendering team collaboration` ·
`scale content creation` · `outsourcers` · `3D environments` · `automation` · `portfolio` ·
*(bonus)* `machine learning`

---

## ⚠️ Fit Assessment — weaker than the Pipeline Engineer role

Read this before spending effort here. **Two stated qualifications are not met**, and one
is not a bonus.

### What lands

| Their line | His evidence |
|---|---|
| Procedural systems to generate environments | **Built procedural environment pipelines using Unreal's PCG system** at Star Atlas — direct, and the strongest single hit |
| Work with outsourcers to create quality content | Managed external vendor studios at Star Atlas across animation, rigging, and vehicles — direct |
| Build tooling to speed up artist workflows | The through-line of his career |
| Develop new pipelines to scale content creation | LoL champion pipeline; Xbox Avatars; Star Atlas |
| Work with rendering team on features | Unreal look-dev review tooling; HLSL/GLSL |
| Professional artist/tech artist in VFX, sim, or games | 20+ years, plus genuine VFX/film credits |
| Bonus: Machine Learning | **Exceeds** — LoRA training, PyTorch |

### What does not land

- 🔴 **Vex — not held.** `source-profile/` contains no Vex anywhere. The posting asks for
  "deep knowledge of Vex and Python." Python is a strength; Vex is absent. This is a
  **required qualification, not a bonus.**
- 🔴 **"Experience developing tooling in Houdini for production workflows"** — Houdini
  appears in Te's DCC list, but `source-profile/` has **no evidence of him building
  production tooling in it.** His procedural environment work was in **Unreal PCG**, not
  Houdini. Adjacent and genuinely relevant, but not the same claim.
- 🟡 **"A strong portfolio with relevant examples"** — `FILL-IN.md` §5 records the state of
  tewilson.exe.xyz as unknown. For an environment-generation role where the portfolio is
  an explicit requirement, this is blocking in practice.
- 🟡 **Environment art specifically** — Te's depth is *characters*, creatures, and rigging.
  He has owned environment *pipelines* (PCG, and the environment team's tooling at
  Series Entertainment), but he is not an environment artist by craft.

### Recommendation

**Lead with the Pipeline Engineer role; treat this as secondary or skip it.** The Pipeline
Engineer posting asks for exactly what Te is (Maya tooling, Python, validation systems,
shipping content at volume) and lists his two gaps as bonuses. This one asks for a Houdini/
Vex environment technical artist, which is a real and different specialization.

If applying anyway, the honest pitch is: *pipeline and procedural-systems engineer who has
built environment generation in Unreal PCG and would be learning Houdini/Vex* — which is a
legitimate thing to say to a startup, but it is a career-change argument, not a
requirements match. **Do not claim Vex.**

- [ ] **Decision needed from Te:** apply to both, or Pipeline Engineer only?
- [ ] If applying: is there *any* Houdini production work not captured in `source-profile/`?
