# Notes — Unity, Senior Tech Artist (Technical Content Marketing)

**Status:** Drafted, not sent
**Created:** 2026-08-10 (Te-supplied URL; JD pulled verbatim from the Workday CXS endpoint — the rendered page is JS-only)
**Req:** JOBREQ-2616167 · posted 2026-07-16 (25 days old at capture)
**Locations:** Montreal (primary) · Brighton, GBR · Copenhagen, DNK. **Onsite/hybrid policy not stated.**
**Comp:** boilerplate references a range; **no numbers published.** Ask early.

## Honest read

**The best AI-fit posting in the pipeline, and it isn't close.** The JD asks twice for
AI-assisted creation — "write or vibe code C# ... bring a real interest in using AI coding
and design assistants," and "you actively use AI tools to prototype, build, automate."
Te does not just use AI tools; he trains LoRAs and builds on PyTorch/diffusers. Track D
material landing inside a Track C req.

Also unusually well-covered:

- **"Pipeline automation or node based system"** — ComfyUI graphs productionized for four
  teams, Unreal PCG, Maya scene assembly. Node-based is literal, not analogous.
- **"Pipelines that cross engine boundaries"** (a nice-to-have) — the bidirectional
  Maya↔Unreal tool with a custom UE4 C++ plug-in is exactly this, and it's rare.
- **"Packaging and publishing sample projects, public GitHub repos"** — five public
  playable prototypes + mGear 3.0 contributor. 🔴 **Both need links** (see blockers).
- **Web/mobile outputs** — Three.js, Phaser, HTML5, the browser build of Avatar Creator.
- **10+ years, commercial Unity projects** — Bonfire (full DCC→Unity pipeline, shipped
  milestone) and the Series.ai Unity prototypes.

## Gaps — named honestly, in priority order

| Gap | Severity | Handling |
|---|---|---|
| **Mechanical CAD — SolidWorks / Fusion 360 / Inventor** | 🔴 stated in the core requirement line | Named directly in the letter. Real gap; nothing in `source-profile/` touches CAD. |
| **XR output** | 🟠 named in the responsibilities and the optimization requirement | Letter states the optimization depth is PC/console/mobile/web, not XR. Do not paper over it. |
| ~~**End-to-end technical video**~~ | 🟢 **answered 2026-08-10 — now a partial strength** | Te has recorded how-to walkthroughs for tools he built. **The letter claims the explaining-a-complex-workflow half and explicitly declines the production-craft half** (voiceover, editing, finishing as a discipline). That split is the honest line and it should not drift. |
| **Industrial verticals** — robotics, digital twins, AEC, HMI/embedded | 🟡 framing, not a hard req | Games/film only. The letter counters with "turning somebody else's tools into a credible reproducible demo," which is the transferable half. |
| **Unity Studio / Unity Cloud / Asset Manager** | 🟡 nice-to-have | Unevidenced. Fine to leave silent. |
| **ONNX / Unity Inference Engine / ML-Agents** | 🟡 nice-to-have | PyTorch/diffusers/LoRA is adjacent and stronger in kind, but the named runtimes aren't held. Left unclaimed. |
| **Arduino / Raspberry Pi / n8n / Zapier / Make** | ⚪ bonus | Unevidenced, unclaimed. |

## ✅ Answered 2026-08-10 — documents regenerated

1. **AI coding assistants: yes — Claude Code and Codex.** This became the letter's *second
   paragraph*, ahead of the pipeline material, because the req asks for it twice and it's
   the requirement most applicants will fudge. Also added to the résumé summary and a
   dedicated skills line. Recorded in
   [source-profile/technical_programming.md](../../source-profile/technical_programming.md).
2. **Tool how-to videos: yes, some.** Claimed as *enablement*, declined as *production* —
   see the gap table. Recorded in
   [source-profile/02_core_capabilities.md](../../source-profile/02_core_capabilities.md).
3. **Relocation: open, offer-dependent.** The letter now says Montreal, Brighton, and
   Copenhagen all work. Blocker #5 in [03-jobs-guide.md](../../03-jobs-guide.md) is closed.

## 🔴 Still open

1. **Which location do you want to submit against?** One application, not three — Montreal
   is the req's primary and the default unless you say otherwise.
   ⚠️ **You said you believe this is remote — the req doesn't say that.** Workday lists
   three offices and states no work policy at all. Treat it as unknown and ask in the
   screen; don't plan around remote.
   Quebec note: the posting's own language clause justifies an *English* requirement
   (frequent global communication), so **French is not a stated requirement** — which
   matters given you have none.
2. **Prototype and GitHub links** — see below. Unchanged and still the most expensive gap
   in this packet.

## Blockers this packet inherits

- 🔴 **Prototype links + GitHub URL.** This posting explicitly values published sample
  projects. Of every application on file, this is the one where the missing links cost
  the most. See [source-profile/project_01.md](../../source-profile/project_01.md).
- 🟠 **Avatar Creator demo recording.** The local version works. A 60-second screen capture
  of prompt → avatar → Maya/Blender/browser is *the* artifact this req wants to see, and
  it is unblocked.

## Not claimed

SolidWorks · Fusion 360 · Inventor · XR development or XR optimization · **end-to-end video
production with voiceover, editing, and finishing as a craft** (tool walkthroughs *are*
claimed — the two are kept distinct) · Unity Studio / Unity Cloud / Asset Manager ·
ONNX runtime · Unity Inference Engine · ML-Agents · Arduino / Raspberry Pi ·
Zapier / Make / n8n · 3ds Max as a primary tool · French
