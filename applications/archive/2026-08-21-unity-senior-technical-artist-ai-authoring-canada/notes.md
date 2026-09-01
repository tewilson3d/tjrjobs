# Notes — Unity, Senior Technical Artist (AI Authoring team)

**Status:** 🔴 **`blocked` on work authorization.** JD captured, fit analysed, **no resume or
cover letter drafted yet** pending the gate below.
**Created:** 2026-08-21 from Te-supplied URL.
**Req:** JOBREQ-2615809 · posted **2026-06-29** (~7.5 weeks old at capture)
**Locations:** Remote British Columbia · Montreal · **Remote Ontario** — all Canada
**Employment:** Full time
**Comp:** not published
**Source:** JD pulled verbatim from the Workday CXS endpoint; the rendered page is JS-only and
`unity.com` 403s automation. **This closes the capture blocker that tracker row #32 had been
waiting on since 2026-08-14.**

## 🔴 The gate: Canadian work authorization

The posting states both, flatly:

> *"Relocation support is not available for this position"*
> *"A work visa or immigration sponsorship is not available for this position"*

Every location is in Canada. So this needs **existing Canadian work rights**, and there is no
in-process path around it — same shape as the Keywords Studios / Malaysia gate.

**[NEED — Te]: do you hold Canadian work rights?** `private-answers.md` now records **Malaysia**
(confirmed 2026-08-21) but the full country list is still open, and this is the second req in
three days to turn on it.

⚠️ **Note the Ontario connection.** On 2026-08-19 Te answered *"open to either, remote
preferred"* and was willing to relocate to Ontario for Torn Banner. **Remote Ontario is one of
this posting's three locations** — but willingness to relocate does not satisfy a req that
explicitly excludes relocation support and sponsorship. Willingness and eligibility are
different things, and this posting only accepts the second.

## ⭐ Fit: if the gate clears, this is the strongest AI-track match in the pipeline

The team is **Unity AI Authoring**. This is a Track D req wearing a Track C title.

| Their ask | Evidence | Verdict |
|---|---|---|
| **Strong experience designing and building AI-driven workflows** | Two years at Series Entertainment building the studio's AI generative workflows end to end, research through to daily artist tools | 🟢 **Dead centre.** This is the headline requirement and it is literally his last job |
| Designing workflows, **pipelines**, and tools for AI-assisted creation | ComfyUI production graphs, plus twenty years of pipeline authoring (LoL toolset, Kaiju toolset) | 🟢 |
| **Experience with LLM datasets and benchmarking** | LoRA and video-LoRA training, PyTorch / diffusers / transformers, Claude and GPT APIs | 🟡 **Strong on training and datasets; "benchmarking" specifically is not evidenced.** Do not claim a formal eval or benchmark practice |
| **Rapidly prototyping** AI-powered game systems | 5 prototypes, 3 shipped; the prompt-driven Avatar Creator cut character creation from a week to ~5 minutes | 🟢 |
| Integrating art/design assets so **AI agents can interact with and enhance them** | The Avatar Creator is exactly this shape: generative front end onto a real character pipeline | 🟢 |
| Solid understanding of a 3D suite (Maya, Blender) | Maya 20 yrs + Maya API, Blender, Houdini | 🟢 |
| 3D model optimization, real-time performance | UE5 open-world perf benchmarks at Star Atlas, whole-game profiling | 🟢 |
| Art production workflows: modeling, texturing, **rigging**, animation, **lighting (HDRP/URP)** | Rigging and animation are his career; HDRP/URP specifically 🟡 not evidenced | 🟡 the list is "such as", rigging alone satisfies it |
| **Intermediate C#** or another language | C# held; Python at 20 years | 🟢 comfortably past "intermediate" |
| Experience with game dev, **preferably Unity** | 🟡 **Unity is real but shallow next to UE.** Listed honestly in the skills row; his depth is Unreal | 🟡 |
| Strong artistic talent + **portfolio** | Started as a working animator, twenty years in character art; portfolio live | 🟢 |
| *Bonus:* AR/VR headset production | 🔴 not held | ⚪ bonus only |
| *Bonus:* rendering performance and optimization | Profiling and perf benchmarks | 🟢 |

**Why this one matters more than its title suggests:** the AI half of Te's profile is usually the
*second* half of an application, argued underneath twenty years of rigging. Here it is the
primary requirement, and the rigging depth becomes the differentiator rather than the pitch.
Very few candidates bring both.

📌 **Pairs with tracker row #14** (JOBREQ-2616167, Senior Tech Artist, Technical Content
Marketing), a different Unity req **already sent 2026-08-14**. Two live threads at the same
company. If both progress, they are different teams and different work; nothing about applying
to this one conflicts with that one.

## Gaps, and how to handle them

| Gap | Severity | Handling |
|---|---|---|
| **Canadian work rights** | 🔴 gating | Everything is downstream of it |
| **LLM benchmarking** | 🟡 named requirement | Training and datasets are real; benchmarking is not. Claim the first, do not imply the second |
| **Unity depth** (vs Unreal) | 🟡 "preferably Unity" | Preference, not requirement. List Unity honestly, lead with cross-engine pipeline transfer |
| HDRP/URP | ⚪ one item in a "such as" list | Not claimed |
| AR/VR headset production | ⚪ bonus | Not claimed |

## Not claimed

AR/VR headset production · HDRP/URP · LLM benchmarking practice · Canadian work authorization

## Before anything goes out

- [ ] 🔴 **Answer the Canadian work-rights question** — everything else is downstream
- [ ] If yes: generate resume (AI-workflow lead, rigging as differentiator) + cover letter
- [ ] ⚠️ **Workday needs a per-tenant account.** Te already applied to Unity on 2026-08-14, so a
      `unitytech` login likely exists — check `private-answers.md` § Accounts on ATS platforms
- [ ] Re-verify liveness at send; posted 2026-06-29 and already ~7.5 weeks old
- [ ] Export gate, then export (Te-called step only)
