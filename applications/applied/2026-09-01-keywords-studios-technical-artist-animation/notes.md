# Notes — Keywords Studios, Technical Artist - Animation (Malaysia / Indonesia)

**Status:** 🟢 **`ready-to-submit` — EXPORTED 2026-09-02 on Te's "export keywords"** (4 files
in `submitted/`: resume 2pp, cover letter 1pp, both .docx and .pdf, em-dash 0/0,
content-verified against the markdown). At export the resume was trimmed to fit two pages:
EA UCap bullet and the AI/Generative skills row cut (rationale in the resume blockquote).
⛔ **NOT SENT.** Applying is a separately-called step and a human submits.
**Created:** 2026-09-01, from two LinkedIn links Te supplied.
**Source:** `linkedin.com/jobs/view/4461718404/` and `linkedin.com/jobs/view/4461723314/`
**Location:** Malaysia or Indonesia, remote · **Permanent, full-time**
**Comp:** not published. A Southeast Asia market role, not a US-band role. Do not quote the
US $150k floor here.
**Liveness:** LinkedIn showed "posted 5 hours ago, among first 25 applicants" on 2026-09-01,
and the req is live on Keywords' own careers site. Strong signal, but re-verify in Te's
browser at send.

## ⚠️ The two links are one requisition

Both LinkedIn IDs return identical posting text. Keywords lists the req once per country:
4461718404 leads with Indonesia, 4461723314 with Malaysia. **One packet, one application,
through the Malaysia-located variant.** Applying twice to the same req at the same company
looks careless and some ATS block it.

## 🔴 The work-rights gate does NOT clear (corrected 2026-09-02)

The posting is absolute: *"Only those with relevant working rights for Malaysia, and Indonesia
will be considered. Sponsorship and relocation is not being offered as part of this package."*

**The 2026-08-21 record was wrong.** Te (2026-09-02): he is on a **retirement visa in
Thailand**, does not hold Malaysian work rights, and would need a visa to work in Malaysia.
The earlier "Te holds Malaysian work rights" confirmation, which unblocked the August packet
and this one, does not hold.

**Te's decision (2026-09-02): apply anyway.** The packet stays. The cover letter's work-rights
sentence has been **removed** and the documents are now **silent** on eligibility; Te will
deal with the question in the interview. ⛔ **Never claim work rights in any document or
ATS form answer for this req.** If the ATS asks a direct yes/no work-authorization question,
that is a Te-only field: leave it for him, never guess.

⚠️ **Repo follow-ups from the correction:**
- `source-profile/private-answers.md` (gitignored, on Te's other machine) reportedly records
  "holds Malaysian work rights" from 2026-08-21. **[NEED — Te]: correct it there.**
- The **August Keywords packet**
  ([applications/applied/2026-08-18-keywords-studios-technical-artist-malaysia/](../applied/2026-08-18-keywords-studios-technical-artist-malaysia/notes.md),
  exported, NOT sent) **opens its letter with the same false claim** and cannot be sent as-is.

## Relationship to the August Keywords packet

Te already has a Keywords application in flight:
[applications/applied/2026-08-18-keywords-studios-technical-artist-malaysia/](../applied/2026-08-18-keywords-studios-technical-artist-malaysia/notes.md)
(exported 2026-08-24; per the standing rule its `sent` state is only true if Te says it went out).

**This is a different and materially better req**, and the difference is worth knowing before
sending:

| | August req | This req |
|---|---|---|
| Title | Technical Artist (generalist) | **Technical Artist - Animation** |
| Employment | **Fixed-term contract** | **Permanent, full-time** |
| Core ask | Tools, shaders, materials, **procedural VFX and particles** | **Rigging, cloth and physics, AnimBP, retargeting, mocap, validation** |
| Te's biggest gap | 🔴 **Real-time VFX / particle authoring**, a stated core responsibility | none of that severity |
| Location | Malaysia | Malaysia **or** Indonesia, remote |

**The VFX gap that shadowed the August packet is essentially absent here.** This req is his
actual craft. If only one Keywords application is going to get attention, this is the stronger
one to push.

## Fit read

| Their ask | Evidence | Verdict |
|---|---|---|
| Character and creature rigging | LoL toolset (Darius #87), Valorant all agents and weapons, Blizzard modular components, **all monster and creature rigging at Tencent**, Star Atlas characters and vehicles, EA | ✅ **strong** |
| Modular, animator-friendly rigs | Blizzard modular rigging components; Star Atlas modular rigging toolset; **mGear 3.0 contributor** | ✅ |
| Ragdoll, cloth, hair, physics, secondary motion | Blizzard cloth tools and cloth setup; ragdoll and cloth simulation on record; Unreal Anim Dynamics, Rigid Bodies, Cloth, Chaos | ✅ |
| Animation blueprints and state machines (Unreal) | "Super familiar" with AnimBP and Blueprints incl. state machines, montages, blend spaces; Motion Matching, Lyra, Game Animation Sample | ✅ |
| Unity (Mecanim, Animation Rigging Package) | **Unity held**: Bonfire character rigging and animation pipeline across DCC and Unity, Unity tooling, C#, Series prototypes | 🟡 **engine yes, the two named packages are not in the record** — claim Unity, never Mecanim or the Animation Rigging Package by name |
| Motion capture integration and retargeting | **80-joint UCap facial system at EA with the ESC/Universal Capture lineage**; MotionBuilder; retargeting through the LoL toolset era | ✅ |
| Runtime animation systems, rig solvers, physics components | ⭐ **the Valorant runtime rig in UE4, written before Control Rig existed**; Control Rig; RBF systems at Microsoft | ✅ **strong** |
| Validation tools for skeleton standards and performance budgets | Star Atlas quality and performance benchmarks; the look-dev review tool enforcing one bar across four vendor studios; rigging standardization across Tencent's central teams | ✅ |
| Profile and optimize animation systems for hardware | Whole-game profiling with RenderDoc, Nsight, Unreal Insights; draw-call, CPU, GPU, memory; LOD and per-platform targets | ✅ |
| R&D for procedural animation workflows | Microsoft R&D, Tencent from zero, Series R&D, Star Atlas PCG | ✅ |
| Python, C#, MEL, PyMEL, MAXScript, Blueprints, Editor Tools | Python, C#, MEL, Blueprints, editor tooling all held. The list is "or" | 🟡 see gaps |
| Shader scripting HLSL/GLSL (preferred) | Held | ✅ |
| Maya or 3DS Max · Houdini (bonus) · Perforce or Git | Maya ✅ deep, Houdini ✅, Perforce and Git ✅ | ✅ |

## Gaps

| Gap | Severity | Handling |
|---|---|---|
| **MAXScript / 3ds Max** | 🟡 low | Same as the August packet. Their list is "or", and Python, C#, MEL and Blueprints cover it. **Not claimed anywhere.** |
| **PyMEL** by name | 🟡 low | MEL and the Maya API are held and claimed; PyMEL is not named in `source-profile/`. **[NEED — Te]: have you used PyMEL?** Twenty years of Maya tooling makes it likely, and it is Javier Burgos's listed language too, so it is worth recording either way. |
| **Unity Mecanim / Animation Rigging Package** by name | 🟡 low | Unity and Unity character-pipeline work are claimed via Bonfire. The two named packages are not on record. **[NEED — Te]: which Unity animation systems did the Bonfire pipeline actually use?** |
| **Chaos Cloth on a shipped title** | ⚪ interview only | Hands-on but never shipped. Interview answer, deliberately not pre-empted on the documents. |
| Comp | ⚪ different market | Southeast Asia band, not a US-floor role. No US numbers anywhere in the packet. |

## Not claimed

MAXScript · 3ds Max · PyMEL · Unity Mecanim · Unity Animation Rigging Package ·
IK Rig / IK Retargeter by name · ML Deformer · Nanite skeletal · Mutable

*(The last four are the same unevidenced Unreal cluster flagged in the teamLFG loop prep. Keeping
the treatment identical across packets is deliberate.)*

## Before anything goes out (Te-only)

- [ ] **Confirm this is the right one to push** given the August Keywords application already in
  flight, and confirm whether that one was actually submitted (the tracker cannot mark it `sent`
  without Te's word)
- [ ] Answer the two small [NEED]s above (PyMEL, Unity animation systems) if you want them
  claimable; neither blocks the send
- [ ] **Re-verify liveness in your logged-in LinkedIn view.** Server-side fetches are blocked, so
  this needs your browser
- [ ] **Export gate**, when you call for it: `grep -c "—"` must return 0 on both sendable files,
  then resume plus cover letter, both .docx and .pdf
- [ ] Apply only on your explicit call, and a human submits
