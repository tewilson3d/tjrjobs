# Applications — Generated Output

Every application gets its own folder here. This is the only place generated,
role-specific documents live. Nothing in here is a source of truth — all of it is
derived from `source-profile/` and the numbered guides, and can be regenerated.

## Naming Convention

```
applications/YYYY-MM-DD-company-role/
```

Date is the date you applied (or started the application). Lowercase, hyphenated.

```
applications/
├── 2026-08-03-anthropic-solutions-architect/
│   ├── job-description.md     # Full JD, pasted verbatim + source URL + date captured
│   ├── resume.md              # Tailored variant for THIS role
│   ├── cover-letter.md        # Tailored letter for THIS role
│   ├── application-answers.md # Any custom questions the form asked
│   ├── prep.md                # Interview prep for this specific company
│   └── notes.md               # Contacts, timeline, recruiter names, next steps
└── 2026-08-05-stripe-staff-engineer/
    └── ...
```

Not every folder needs every file. Minimum is `job-description.md` + `resume.md`.

## Why capture the job description verbatim

Postings get taken down. Once the page is gone you lose the exact keywords you
tailored against — which you need for interview prep and for understanding why
something did or didn't land. Always save the raw text and the URL.

## Rules

- **Never edit `source-profile/` to match a job.** Tailoring happens here, in the
  output. Source stays factual.
- **Never invent experience.** Tailoring means selecting, reordering, and reframing
  what's true — never adding what isn't.
- Log every application in the tracker in [03-jobs-guide.md](../03-jobs-guide.md).
  This folder holds the documents; that table holds the pipeline state.

## Status Tracking

Folder existence means "started." Actual status lives in the tracker table in
`03-jobs-guide.md` so there's one place to see the whole pipeline at a glance.
