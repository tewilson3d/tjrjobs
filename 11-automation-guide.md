---
name: morning-job-doc-generator
description: Scan the application pipeline for rows flagged as needing work, generate tailored resumes, cover letters, and application answers from source-profile, save them to applications/, and update the tracker.
---

# Automation Guide — Batch Document Generation

> **Origin note:** this file replaces `Morning Job Scheduler.md`, which shipped with the
> original template and contained a *different person's* real name, phone number, email,
> Notion database ID, Google Drive links, and macOS home-directory paths. All of that has
> been removed. What's kept is the workflow pattern, re-pointed at this toolkit.

## Objective
Turn "I found 6 interesting jobs" into 6 tailored, ready-to-send application packets
without doing each one by hand.

## When to use this
Run it as a batch — a morning routine, or whenever you've queued several postings.
For a single application, just ask directly; the ceremony isn't worth it.

**To run:** *"Run the morning job doc generator."*

---

## 1. Find rows that need work

Read the **Active Applications Tracker** in [03-jobs-guide.md](03-jobs-guide.md).

Process any row where the `Status` column contains an action flag:

| Flag in Status | Produce |
|---|---|
| `needs-resume` | Tailored resume |
| `needs-cover-letter` | Cover letter |
| `needs-answers` | Application question answers |
| `needs-prep` | Interview prep sheet |

Skip a row if its Status already contains the matching completion tag
(`done-resume`, `done-cover-letter`, `done-answers`, `done-prep`).

If nothing needs work, report "No job docs to generate today" and stop.

> **Alternative sources.** If the pipeline lives in Notion, Airtable, a Google Sheet, or
> a Trello board instead of the markdown tracker, substitute that read here — the rest of
> the procedure is unchanged. Store any API keys or database IDs in `.env`
> (already gitignored), never inline in this file.

---

## 2. Gather inputs per row

For each row to process:

1. **Job description** — read `applications/<folder>/job-description.md`.
   If missing, fetch the posting URL from the tracker, save the full text there first,
   and record the URL and capture date. Never generate against a JD you haven't saved.
2. **Master resume** — [resume-master.md](resume-master.md)
3. **Source facts** — everything in [source-profile/](source-profile/)
4. **Search criteria** — [03-jobs-guide.md](03-jobs-guide.md) for level and comp context

If a row has no job description and no reachable URL, **skip it and report the skip.**
Do not generate against a guess.

---

## 3. Generate

**Hard rule: never fabricate experience.** Use only what exists in `source-profile/`.
Tailoring means selecting, reordering, and rewording true things — never inventing.

### Resume
Follow the tailoring procedure and ATS rules in [01-resume-guide.md](01-resume-guide.md).

- Extract the posting's top keywords; mirror their exact vocabulary
- Rewrite the summary specifically for this role
- Reorder bullets so the most relevant lead
- Reorder the skills table so their stack appears first
- Cut anything irrelevant to this posting
- Target length per the length-by-experience table in the resume guide

→ `applications/<folder>/resume.md`

### Cover letter
Follow the 4-paragraph structure in [02-cover-letter-guide.md](02-cover-letter-guide.md).

- Name the exact role and company
- Reference something specific and verifiable about them
- Map 2–3 quantified achievements to their stated requirements
- Match their tone — startup casual vs. enterprise formal
- One page, 3–4 paragraphs

→ `applications/<folder>/cover-letter.md`

### Application answers
Read the custom questions captured with the posting. Draft each answer using
`source-profile/` plus the JD. Respect stated word limits. Bold each question,
answer beneath it.

→ `applications/<folder>/application-answers.md`

### Interview prep
Follow the per-company checklist in [08-interview-guide.md](08-interview-guide.md).
Map the posting's top 5 requirements to specific stories from the STAR bank.

→ `applications/<folder>/prep.md`

---

## 4. Save

Everything goes in the application's own folder, per the convention in
[applications/README.md](applications/README.md):

```
applications/YYYY-MM-DD-company-role/
```

Create the folder if it doesn't exist. Use the date from the tracker's Applied column,
or today's date if blank.

### Export (optional — not yet built)

Markdown isn't submittable. When you need `.pdf` or `.docx`:

- **Pandoc** — `pandoc resume.md -o "Name - Resume - Company.pdf"` (needs a LaTeX engine
  or `--pdf-engine=weasyprint`)
- **docx-js** — Node library, full control over fonts, margins, and page breaks; best
  when you need to hit an exact format and verify page count
- **Manual** — paste into Word or Google Docs and export

**Naming:** `Firstname Lastname - Resume - Company.pdf`

*A working export pipeline hasn't been built for this toolkit yet. Ask if you want one —
it's roughly an hour of setup and worth it if you're applying at volume.*

---

## 5. Update the tracker

For each processed row in [03-jobs-guide.md](03-jobs-guide.md):

- Replace the action flag with its completion tag (`needs-resume` → `done-resume`),
  preserving all other Status values
- Add a Notes entry: `<doc type> generated YYYY-MM-DD`

---

## 6. Report

Post a short summary:

```
Job Doc Generation — <date>

GENERATED
  <Company> – <Role>: resume, cover letter
  <Company> – <Role>: answers

SKIPPED
  <Company> – <Role>: no job description saved, URL returned 404

Files written to applications/
```

---

## 7. Review before sending

**Generated documents are drafts.** Always read them before submitting. Check that:

- Every claim traces back to something real in `source-profile/`
- The company and role names are correct throughout (copy-paste errors are common
  and fatal in cover letters)
- Numbers match your master resume — no drift
- Tone fits the company
- It's exported in the format the posting asked for

---

## Scheduling (optional)

This procedure is scheduling-agnostic. To run it automatically:

- **Windows Task Scheduler** — trigger a script that invokes Claude Code with this file
- **Claude Code `/loop`** — recurring in-session runs
- **Manual** — just ask. For most searches this is the right answer.

Pair with the scan procedure in [07-scan-guide.md](07-scan-guide.md): scan finds and
verifies new postings, this generates documents for the ones you flag.
