# Resume Guide — Playbook

> **This file is the *method*. Your actual resume content lives in
> [resume-master.md](resume-master.md); tailored variants live in
> [applications/](applications/).** Don't duplicate resume content here — it drifts.

## Objective
Maximize interview rate by producing a tailored, high-impact resume for each target
role, generated from `source-profile/` rather than written from scratch each time.

---

## The Generation Flow

```
source-profile/*.md   →   resume-master.md   →   applications/<job>/resume.md
   (facts, SSOT)          (full superset)          (tailored, trimmed)
```

- **`source-profile/`** holds every fact, unfiltered. Never trimmed for a job.
- **`resume-master.md`** is the complete resume — longer than 2 pages is fine.
  It's a menu, not a document you send.
- **`applications/<job>/resume.md`** is what you actually send: selected, reordered,
  and reworded from the master for one specific posting.

**You never send `resume-master.md`.** It exists so tailoring is selection, not writing.

---

## Core Principles

- **Tailor every version.** Same resume to 40 companies is the #1 cause of silence.
- **Lead with outcome, not duty.** "Responsible for X" is invisible. "Cut X by 40%" isn't.
- **Quantify relentlessly.** Revenue, team size, users, dollars, percentages, time saved.
- **1–2 pages.** One page under ~10 years experience; two pages above. Never three.
- **Front-load.** Top third of page one decides whether the rest gets read.
- **Cut ruthlessly.** Every line that doesn't sell you for *this* role is costing you.

---

## The Bullet Formula

> **[Strong verb] + [what you did] + [scope/scale] + [quantified result]**

| Weak | Strong |
|---|---|
| Responsible for the payments team | Led 8 engineers rebuilding payments, cutting settlement time 4h → 12min |
| Worked on improving performance | Redesigned query layer, dropping p99 latency 40% and absorbing 10x traffic |
| Helped with hiring | Hired 11 engineers in 14 months; 100% still on team at 1 year |

**Verbs that work:** Led · Built · Shipped · Grew · Cut · Owned · Architected ·
Scaled · Launched · Negotiated · Recovered · Automated · Consolidated

**Verbs to avoid:** Helped · Assisted · Participated · Worked on · Responsible for ·
Involved in · Supported

### When you don't have a number

You almost always do — you just haven't looked. Ask:
- How many people/teams/customers were affected?
- How long did it take before vs. after?
- What was the budget, contract value, or revenue touched?
- How many of the thing did you build/ship/handle?
- What percentage of something did it represent?

If genuinely unquantifiable, use scope instead: *"across 6 teams and 3 time zones."*

---

## Tailoring Procedure

Run this for every application. It takes about 15 minutes and is the highest-ROI
step in the whole process.

1. **Save the JD** to `applications/<job>/job-description.md` — verbatim, with URL and date.
2. **Extract their top 8 keywords** — the nouns and skills repeated in the posting,
   especially in "requirements."
3. **Mirror their language.** If they say "distributed systems," don't write
   "large-scale backend." ATS and humans both pattern-match on their words.
4. **Reorder bullets** so the most relevant sits first under each role.
5. **Cut anything irrelevant** to this posting. Yes, even good material.
6. **Rewrite the summary** — it should read like it was written for this job only.
7. **Reorder skills** so their stack appears first.
8. **Check length.** Trim to fit cleanly; no orphan lines or half-empty page two.
9. **Log it** in the tracker below and in [03-jobs-guide.md](03-jobs-guide.md).

---

## ATS Rules

Most applications are parsed by software before a human sees them.

**Do:**
- Standard section headers: `Experience`, `Education`, `Skills`
- Single column, simple layout
- Standard fonts, black text
- Dates as `MM/YYYY` or `Month YYYY`, consistently
- Submit `.docx` or `.pdf` — whichever they ask for
- Spell out and abbreviate on first use: `Search Engine Optimization (SEO)`

**Don't:**
- Tables, text boxes, columns, or headers/footers for critical info
- Icons, graphics, logos, photos
- Skills in a graphic "proficiency bar"
- Creative section names ("My Journey," "What I Bring")
- Text embedded in images
- White-text keyword stuffing — modern parsers flag it and it reads as fraud

---

## What to Include vs. Cut

| Include | Cut |
|---|---|
| Last 10–15 years in depth | Jobs older than ~15 years (or one line each) |
| Quantified achievements | Job duties copied from a description |
| Relevant side projects | Unrelated hobbies |
| Degrees | High school (once you have a degree) |
| Active credentials | "References available upon request" |
| Tech you'd be comfortable interviewing on | Every tool you've ever opened |
| Promotions (show as separate lines) | Objective statements |
| Employment gaps, addressed briefly | Photo, age, marital status, full address |

**City + state only** for contact info — never a street address.

---

## Length by Experience

| Experience | Pages |
|---|---|
| 0–3 years | 1 |
| 3–10 years | 1–2 |
| 10+ years | 2 |
| Academic CV / federal | Different rules entirely — this guide doesn't apply |

---

## Pre-Send Checklist

- [ ] Tailored to this specific posting (not the master)
- [ ] Their keywords appear naturally throughout
- [ ] Every bullet leads with a verb and lands on a result
- [ ] Numbers in at least 60% of bullets
- [ ] No typos — read it backwards, bottom to top
- [ ] Consistent tense (past for old roles, present for current)
- [ ] Consistent date and punctuation formatting
- [ ] Filename: `Firstname Lastname - Resume - Company.pdf`
- [ ] Exported to the format they requested
- [ ] Opened the export and looked at it before attaching
- [ ] Nothing claimed that isn't true in `source-profile/`

---

## Resume Versions Tracker

| Version | Target Role / Company | Date | Location | Status | Notes |
|---|---|---|---|---|---|
| Sr Technical Artist, Tools & Pipeline | Riot Games — Sydney (REQ-0010078/0009985) | 2026-07-31 | [applications/2026-07-31-riot-games-senior-technical-artist-tools-pipeline-sydney/](applications/2026-07-31-riot-games-senior-technical-artist-tools-pipeline-sydney/resume.md) | Drafted | ★ Best requirement match on file. Senior IC. Tools/pipeline forward, AI-workflows paragraph. |
| Sr/Lead Technical Animator | Black Shamrock (Virtuos) — Dublin | 2026-07-31 | [applications/2026-07-31-black-shamrock-virtuos-ai-technical-animator/](applications/2026-07-31-black-shamrock-virtuos-ai-technical-animator/resume.md) | Drafted | Rigging craft + ML in one résumé. Tencent pathfinding is the lead. |
| Senior Rigging Artist | Skydance Animation — Madrid | 2026-07-31 | [applications/2026-07-31-skydance-animation-senior-rigging-artist/](applications/2026-07-31-skydance-animation-senior-rigging-artist/resume.md) | Drafted | Feature-animation framing: crowds/Massive, cinematic rigging, film credits surfaced. |
| Technical Artist | Playdead — Copenhagen | 2026-07-31 | [applications/2026-07-31-playdead-experienced-technical-artist/](applications/2026-07-31-playdead-experienced-technical-artist/resume.md) | Drafted | Pipeline + art↔eng bridge forward; env-simulation gap disclosed in letter. |
| Technical Artist | UserWise — Spain (100% remote) | 2026-07-31 | [applications/2026-07-31-userwise-technical-artist/](applications/2026-07-31-userwise-technical-artist/resume.md) | Drafted | Unity/mobile/export-pipeline framing. Lowest priority — VFX gap. |
| Sr Manager, Tech Art Direction | Riot Games — LoL (Singapore) | 2026-07-30 | [applications/2026-07-30-riot-games-senior-manager-tech-art-direction-lol/](applications/2026-07-30-riot-games-senior-manager-tech-art-direction-lol/resume.md) | Drafted | Track A. Leads on the LoL champion/skins pipeline he authored. |
| Manager, Tech Art | Riot Games — R&D (Singapore) | 2026-07-30 | [applications/2026-07-30-riot-games-manager-tech-art-rd/](applications/2026-07-30-riot-games-manager-tech-art-rd/resume.md) | Drafted | A/B hybrid. Rigging + dynamics forward; RBF used as the 3D-math credential. |
| Principal Character TA | 31st Union | 2026-07-30 (regen) | *folder removed 2026-07-31* | **Archived** | Posting closed. Regenerated variant existed briefly; not retained. |
| Senior Rigger | Arkane Lyon | 2026-07-30 (regen) | *folder removed 2026-07-31* | **Archived** | Posting closed. |
| Lead Rigger | Escape Velocity | 2026-07-30 (regen) | [applications/2026-06-19-escape-velocity-lead-rigger/](applications/2026-06-19-escape-velocity-lead-rigger/resume.md) | Regenerated | Leadership promoted above craft. |
| Rigging Artist | AGBO | 2026-07-30 (regen) | *folder removed 2026-07-31* | **Archived** | Posting closed. The film×games framing is worth reusing — see the Skydance variant, which carries it forward. |
| AI Workflow Developer | *(company unknown)* | 2026-07-30 (regen) | [applications/2026-06-21-ai-technical-designer/](applications/2026-06-21-ai-technical-designer/resume.md) | Regenerated | Non-games AI track. LoRA/PyTorch depth added. |

**Note on the regenerated variants:** the five 2026-06 applications were rebuilt from
`source-profile/` on 2026-07-30, not edited. The documents actually submitted at the time
are preserved unchanged in each folder's `submitted/`.

---

## Common Failure Modes

| Symptom | Likely Cause | Fix |
|---|---|---|
| Lots of applications, no responses | Untailored resume, or targeting wrong level | Tailor per role; check level fit |
| Recruiter screens but no technical rounds | Resume oversells relative to depth | Align claims to what you can defend |
| Good conversations, no offers | Interview prep, not resume | See [08-interview-guide.md](08-interview-guide.md) |
| Only hearing from low-comp roles | Positioning too junior | Lead with scope and leadership signals |

---

## Next Steps
1. Complete `source-profile/` — everything downstream depends on it
2. Build `resume-master.md` as the full superset
3. Tailor a variant per application into `applications/`
