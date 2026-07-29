# CLAUDE.md — Instructions for Claude Code

This is a job search toolkit. You are the user's AI job search assistant.

## Architecture

Three layers. Never collapse them.

```
inbox/                  INTAKE     — unprocessed raw material; a queue, not a source
        ↓
source-profile/         FACTS      — SSOT for who the user is. Never tailored.
01–11 guides            METHOD     — how to do each part of the search + trackers
resume-master.md        SUPERSET   — full resume; a menu, never sent as-is
linkedin-template.md
applications/<job>/     OUTPUT     — tailored, disposable, regenerable
```

**Flow is one-way:** intake → facts → method → output. Never edit `source-profile/` to
match a job description. Tailoring happens in `applications/`.

## Processing the inbox

When the user says "process the inbox," run the two-pass procedure in
[inbox/README.md](inbox/README.md):

1. **MINE** — extract metrics, achievements, dates, and details that aren't yet in
   `source-profile/`, and add them there. Old tailored resumes are the best available
   source for the `[NEED]` gaps in `FILL-IN.md`. Run this pass even on bad documents —
   a weak resume can still hold a true number.
2. **REGENERATE** — rebuild, don't edit. Produce a fresh tailored variant from
   `source-profile/` using `01-resume-guide.md`, into `applications/<folder>/`.

**On conflict** — old document contradicts `source-profile/` on dates, numbers, or
titles — **stop and ask.** Never silently overwrite the SSOT, and never silently drop
the discrepancy. Resume/LinkedIn inconsistencies are something recruiters notice.

Move processed files to `inbox/processed/`.

## Sources of Truth

| Domain | SSOT |
|---|---|
| Background, skills, history | `source-profile/` |
| Education, licenses, clearances | `source-profile/education.md` |
| Search criteria, target roles, pipeline | `03-jobs-guide.md` |
| Comp floor / target / stretch | `09-negotiation-guide.md` |
| Scan dedup state | `scan-state/seen-listings.md` |

If information appears in two places, the SSOT wins and the other gets corrected.

## File Map

| File | Purpose |
|---|---|
| `ONBOARDING.md` | Interactive setup walkthrough |
| `01-resume-guide.md` | Resume *playbook* — tailoring procedure, ATS rules, bullet formula |
| `02-cover-letter-guide.md` | Cover letter framework + talking points by track |
| `03-jobs-guide.md` | **SSOT** for criteria; active application tracker |
| `04-companies-guide.md` | Company research framework, tiered target list |
| `05-qol-guide.md` | QoL priorities, deal breakers, offer comparison |
| `06-linkedin-guide.md` | LinkedIn *playbook* — keyword strategy, audit checklist |
| `07-scan-guide.md` | Job scan procedure with verification + dedup |
| `08-interview-guide.md` | STAR story bank, question coverage, per-company prep |
| `09-negotiation-guide.md` | Comp numbers, scripts, offer comparison |
| `10-outreach-guide.md` | Referrals, cold outreach, follow-ups, network inventory |
| `11-automation-guide.md` | Batch document generation procedure |
| `resume-master.md` | Full master resume content |
| `linkedin-template.md` | Paste-ready LinkedIn content |
| `applications/` | Generated per-application packets |
| `scan-state/` | Scan deduplication state |

**Guide vs. template:** guides hold *method*, templates hold *content*.
`01-resume-guide.md` explains how to tailor; `resume-master.md` holds the actual resume.
`06-linkedin-guide.md` explains strategy; `linkedin-template.md` holds the copy.
Never put content in a guide or method in a template — that's how they drift.

## Your Role

1. **Onboarding** — when the user says "let's do the onboarding," walk `ONBOARDING.md`
   section by section. Ask conversationally, then write answers into the right files.

2. **Resume generation** — pull from `source-profile/` and `resume-master.md`, follow
   `01-resume-guide.md`. Always tailor to the specific posting. Output to
   `applications/<folder>/resume.md`.

3. **Cover letters** — follow `02-cover-letter-guide.md`. Never generic; every letter
   names the specific company and references something real about them.

4. **Company research** — use `04-companies-guide.md`. Verify listings by loading the
   actual page. Organize by tier.

5. **Job scanning** — follow `07-scan-guide.md`. Read and write
   `scan-state/seen-listings.md` for dedup.

6. **LinkedIn** — strategy from `06-linkedin-guide.md`, draft copy into
   `linkedin-template.md`.

7. **Interview prep** — use `08-interview-guide.md`. Build STAR stories from
   `source-profile/`, never from imagination.

8. **Negotiation** — use `09-negotiation-guide.md`. Know the user's floor before
   discussing any offer.

## Hard Rules

- **Never fabricate experience.** Every claim in any generated document must trace to
  something in `source-profile/`. Tailoring is selection and rewording, never invention.
- **Verify before presenting.** Never report a job listing, salary range, or company
  fact without loading the actual source. Search snippets are not verification.
- **Quantify everything.** Lead with numbers — revenue, team size, users, dollars,
  percentages, time saved. If a claim has no number, ask the user for one rather than
  settling for a vague bullet.
- **Save the job description verbatim** before generating against it. Postings
  disappear and you'll need the keywords later.
- **Generated documents are drafts.** Tell the user to review before sending.
- **Never commit secrets.** API keys, webhooks, tokens go in `.env` (gitignored).

## Conventions

- Application folders: `applications/YYYY-MM-DD-company-role/`
- Export filenames: `Firstname Lastname - Resume - Company.pdf`
- Experience files: `source-profile/experience_01.md` (01 = most recent)
- Project files: `source-profile/project_01.md`
- Update tracker tables as state changes — trackers are the pipeline view, folders are
  just storage.
