# Notes — ArenaNet, Technical Artist (Contract)

**Status:** 🟡 **`drafted` 2026-09-11.** Markdown only. ⛔ **Not exported, not sent.** Exporting
and applying are separately-called steps and a human submits.
**Created:** 2026-09-11, from the vault inbox drop captured 2026-09-01.
**Source:** [job-description.md](job-description.md) holds the posting verbatim.
**Ashby:** https://jobs.ashbyhq.com/arenanet/d6c330f2-02f4-4ed8-9cb8-d78f523534a2
**LinkedIn:** https://www.linkedin.com/jobs/view/4457996981/

## ⏰ Deadline: Monday, September 14th, 10am PT

Stated on the posting. That is **three days from the draft date**, and it is the tightest
window in the funnel. If this one is going out, the export and the send both have to happen
before Monday morning Pacific.

## 🔴 Comp: below the $150k floor. Te's decision, and it is not made here.

**Published band: $42.26 – $61.28 per hour**, hourly contract with overtime, benefits through a
third-party employer.

| | Hourly | At 2080 hours |
|---|---|---|
| Bottom of band | $42.26 | ~$87,900 |
| Midpoint | $51.77 | ~$107,700 |
| Top of band | $61.28 | ~$127,500 |

The posting also says *"typical offers fall between the minimum and midpoint"*, which points at
roughly **$88k to $108k annualized** as the realistic landing zone, not the top figure.

**[09-negotiation-guide.md](../../09-negotiation-guide.md) sets a walk-away floor of $150k.**
The ceiling of this band is about $22k below it and the realistic offer is $40k to $60k below it.

**The precedent is explicit and it is a hold** (Te, 2026-08-14, recorded in
[03-jobs-guide.md](../../03-jobs-guide.md) § Below-floor ruling): **Unknown Worlds**
($113k–$144k) and **Asobo** (€33k–€51k) were both held on exactly this ground, decided
together, with the reasoning *"don't send as a foot-in-the-door, don't run a process that can
only end below the floor. Apply-to-everything governs everything above the floor; it was never
a mandate to chase sub-floor offers."*

**[NEED — Te]: send or hold?** Arguments on both sides, so this is not a judgment to make for him:

- **Toward send:** it is a **contract**, not a salaried seat, so it does not set a base that
  future roles multiply from the way a permanent offer does. Overtime is paid. It is the
  cleanest requirement-by-requirement tooling match to reach the funnel in weeks, and ArenaNet
  is a studio worth being known at.
- **Toward hold:** the band is genuinely below the floor and the precedent covers it directly.
  A contract at ~$100k also occupies the calendar that a $220k search needs.

⛔ **Nothing in the packet names a rate, signals flexibility, or hints at the floor.** If this
goes out and a rate conversation starts, the floor is still private and never spoken.

## ⚠️ Location: their two sources contradict each other

- **ArenaNet's Ashby board** (verified 2026-09-11): location field reads **"Remote"**.
- **The posting body:** *"This is a 1+ year remote-friendly contract, but we are currently
  prioritizing candidates who are local to the Bellevue, WA area and open to occasional onsite
  collaboration."*

Recorded, not resolved. Two consequences worth knowing before sending:

1. **Te is not in the Bellevue area.** He is remote and currently living abroad, so "occasional
   onsite collaboration" is not something the packet can promise. Documents carry no location
   line by standing rule, so nothing needed to change; the question lands in a screen.
2. **Benefits run through a third-party employer** (medical, dental, vision, 401(k)). That is a
   US payroll arrangement. **[NEED — Te]: does a third-party US employer of record work from
   where you are, and is the time-zone overlap with Pacific workable for a role whose whole
   point is day-to-day artist support?** Both are first-response questions, not blockers.

## Fit read

Strong. This is a tooling and artist-support req and Te has been the person on the other end of
that request queue for twenty years.

| Their ask | Evidence | Verdict |
|---|---|---|
| Tooling and day-to-day artist support | Sole rigging TA supporting an animation and modeling team of 6–8 at Riot; daily toolset for an 8–12 person animation and art team at Blizzard; Maya and Blender tools for the character and environment teams at Series | ✅ **strong** |
| Tools with animation **and cinematics** | Facial and body rigging for three cinematic productions at Riot; rigging and animation tools for in-game **and cinematic** production on *Dante's Inferno* at EA | ✅ |
| Code libraries for other technical artists | ⭐ **Central tech art code repository used by 60+ artists across Riot**, managed and contributed to. This is their line almost word for word | ✅ **strong** |
| Troubleshooting and refining tool workflows with artists and engineers | Partnered with engineering on monster pathfinding at Tencent; look-dev review tool running daily approvals across four vendor studios; "animate with the rigs you make" is the stated method | ✅ |
| Maintain documentation | How-to videos for his own tools; cross-studio standards documentation at Tencent HQ; Jira/Confluence ([02_core_capabilities.md](../../source-profile/02_core_capabilities.md) § Documentation & Enablement) | 🟡 real but thin on the record. Not a bullet, not claimed as a strength |
| DCC and engine version upgrades | Nothing named in `source-profile/` says "version upgrade" or "engine upgrade". Cross-DCC architecture and 20 years of pipeline ownership make it near-certain in practice | 🟡 **unrecorded**, see Gaps |
| **Python** | Primary language, rigging/animation/pipeline/AI | ✅ **strong** |
| **Qt** (or similar UI library) | Qt/PySide, artist-facing tool UIs, 20 years | ✅ **strong** |
| **UMG** | 🔴 Nowhere in `source-profile/` | 🔴 **gap, named in the letter** |
| Maya scripting | LoL rigging and animation toolset, Maya API, scene assembly, MEL, custom physics solvers as Maya plug-ins | ✅ **strong** |
| Unreal Engine 5 | Star Atlas UE5 open-world: PCG pipelines, Nanite exporters, modular rigging toolset, look-dev tool | ✅ |
| **Sequencer** | 🔴 Nowhere in `source-profile/` | 🔴 **gap, named in the letter** |
| Maya to Unreal pipelines and asset deliveries | ⭐ The **asynchronous bidirectional Maya ↔ Unreal 4 environment tool** with a custom UE4 plug-in reading JSON; DCC exporters for skinned and Nanite assets at Star Atlas | ✅ **strong** |
| ...including **batch scripts** | The DCC exporters are the honest analogue; "batch scripts" is not their exact record | 🟡 covered generically, their word not used |
| ...including **retargeting** | 🔴 The word appears **nowhere** in `source-profile/` | 🟡 **unrecorded**, see Gaps |
| ...including **rigging setups** | Twenty years of it, across characters, creatures, weapons, and vehicles | ✅ **strong** |
| Service-oriented, artist-first | ⭐ *"I find it is extremely important to animate with the rigs you make. Every time I do this, this is a pain point, we could do something here"* and *"the rig supports the animators. If an animator is fighting the rig, the rig is no good"* | ✅ **strong**, and it is in the letter |
| Houdini and PCG (a plus) | Houdini held; **PCG shipped at Star Atlas** as procedural environment pipelines | ✅ both |
| Bachelor's in Art or equivalent | B.A., Computer Animation, Art Institute of Dallas | ✅ |
| 2+ years as a Technical Artist | 20+ | ⚠️ **over, by a decade**, handled directly in the letter |

## Gaps

| Gap | Severity | Handling |
|---|---|---|
| **UMG** | 🔴 named requirement, not held | **Not claimed anywhere.** One plain sentence in the letter pairs it with the Qt/PySide record. Unreal's UI framework is adjacent to what he does daily, but adjacency is not experience and it is not written as if it were |
| **Sequencer** | 🔴 named requirement, not held | Same sentence. He has delivered **for** cinematics (facial and body rigging on three cinematic productions, EA cinematic tools) without the record showing Sequencer itself |
| **Retargeting** by name | 🟡 unrecorded | **[NEED — Te]: have you built or maintained retargeting setups?** The word appears nowhere in `source-profile/`, which after twenty years of Maya-to-Unreal animation pipelines is more likely a recording gap than a real one. It is **not claimed** in either document until Te confirms it. If he confirms, it enters `source-profile/` first, then the master, then a variant |
| **DCC / engine version upgrades** | 🟡 unrecorded | Same shape. Not claimed. Worth a sentence in a screen rather than a document line |
| **Over-qualification** | ⚠️ structural | Answered head-on in the letter's close, once. A 2+ year req reading a 20-year principal resume will ask why; better that they read his answer than invent one |
| **Documentation as a named strength** | ⚪ minor | Real (how-to videos, Tencent standards docs) but thin. Not promoted to a bullet |

## Not claimed

UMG · Sequencer · retargeting by name · batch scripts as their term · DCC/engine version
upgrades · 3ds Max · MAXScript · shipped UE5 title (the Star Atlas ship question is still open,
[technical_programming.md](../../source-profile/technical_programming.md) § NEED)

## Open questions for Te

1. 🔴 **Send or hold, given the band?** The below-floor precedent (Unknown Worlds, Asobo) says
   hold; the contract structure is the one thing that materially differs from those two.
2. ⏰ **If send, it has to move before Monday 10am PT.** Export is a separate call.
3. **Retargeting:** built it, maintained it, or neither? Answer feeds `source-profile/`.
4. **Third-party US employer of record and Pacific-hours overlap** from your current location.
5. **Bellevue-local preference:** worth raising yourself in a first reply, or worth letting
   their own "Remote" board field stand until they raise it?

## Before anything goes out (Te-only)

- [ ] Decide the comp question above
- [ ] **Re-verify liveness in your own browser at send time.** The Ashby record was verified
      2026-09-11; a posting that says it disappears when filled can disappear any day
- [ ] **Export gate, when you call for it:** `grep -c "—"` must return 0 on both sendable files
      (currently 0/0), then resume plus cover letter, both .docx and .pdf
- [ ] **Page check at export:** 28 bullets and a 7-row skills table may spill past two pages.
      First cuts are the AI/Generative row and the Bonfire bullet
- [ ] Ashby form fields come from
      [application-answers.md](../../source-profile/application-answers.md); work-authorization
      and EEO fields are Te-only and never guessed
- [ ] Apply only on your explicit call, and a human submits
