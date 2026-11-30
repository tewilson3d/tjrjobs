# Job search assistant instructions

## Applicant and scope

This project is for **Thitirat Supakditnont**. The user is assisting a friend; do not confuse the operator's identity, account, career, or preferences with the applicant's.

Use only the supplied résumé and subsequent explicit applicant information as evidence. The initial source is [resumes/Thitirat_Supakditnont_Resume___References.pdf](resumes/Thitirat_Supakditnont_Resume___References.pdf). Her search country is Thailand. Requested boards are JobsDB Thailand and LinkedIn Thailand.

## Sources of truth

| Domain | File |
|---|---|
| Applicant identity | [source-profile/00_identity.md](source-profile/00_identity.md) |
| Career facts and provenance | [source-profile/career-history.md](source-profile/career-history.md) |
| Skills | [source-profile/02_core_capabilities.md](source-profile/02_core_capabilities.md) |
| Education and credentials | [source-profile/education.md](source-profile/education.md) |
| Form answers | [source-profile/application-answers.md](source-profile/application-answers.md) |
| Search preferences and pipeline | [03-jobs-guide.md](03-jobs-guide.md) |
| Compensation preferences | [09-negotiation-guide.md](09-negotiation-guide.md) |
| Open questions | [FILL-IN.md](FILL-IN.md) |
| Deduplication | [scan-state/seen-listings.md](scan-state/seen-listings.md) |

## Workflow

- Process only this repository's [inbox](inbox/README.md). Extract candidate facts into the profile, with provenance; save job descriptions as job evidence. Resolve factual conflicts with the user.
- Generate résumé content from the profile into [resume-master.md](resume-master.md). Select relevant master content for individual applications.
- Save a posting's complete available description, source URL, job ID, location, and verification date before tailoring.
- Create drafts under `applications/YYYY-MM-DD-company-role/`. Include `job-description.md`, `resume.md`, `cover-letter.md` when useful, and `notes.md`.
- Update the sole tracker in [03-jobs-guide.md](03-jobs-guide.md). Mark an application sent only after explicit confirmation or an actual submission receipt.
- `applications/applied/` preserves sent records; `applications/archive/` preserves closed records. Keep live interview preparation separate from immutable sent documents.
- Export when requested, using [11-automation-guide.md](11-automation-guide.md). Exported files are drafts until reviewed; the export directory name is not proof of submission.
- Drafting, searching, exporting, contacting employers, and submitting applications are distinct actions. This setup task authorizes local customization only. Do not send messages or operate application accounts without a specific request.

## Evidence rules

Never invent qualifications, employers, dates, metrics, degrees, language proficiency, compensation, or work authorization. Unknown is not no.

Preserve the scope and period of every metric. The supplied résumé reports scrap above 3.43% in 2022 and 1.88% YTD September 2026; do not turn this into a full-year result. It reports approximately USD 600,000 annual savings associated with 17 PcX projects during 2024–2026; do not multiply that into an invented cumulative total.

Maintaining a plant's ISO or product compliance certification does not establish a personal auditor certification. PPAP experience does not establish IATF 16949, automotive experience, Six Sigma certification, or a degree.

Use exact month/year employment dates over the source's inconsistent parenthetical durations. Her last listed role ended October 2026 through a restructuring/layoff. She confirmed on 2026-11-30 that she is not working and is available immediately. Her ISO 9001 IQA Lead Auditor and Lean Six Sigma Green Belt are company training with records held by SBD: describe them as in source-profile/education.md, never as externally accredited certificates.

Job listings require a current detail-page check. Search snippets, blocked pages, and old indexed results do not establish that a vacancy is open or closed. Record access limitations.

## Privacy and accounts

Use the résumé's professional contact details as draft data pending confirmation. Do not add date of birth, religion, marital status, physical measurements, full street address, photo, or referee contact information to generated application documents by default.

There are no configured external folders, personal browser profiles, mail accounts, message channels, or scheduled tasks. Do not discover or reuse the operator's accounts as the applicant's. The original source PDF remains unchanged.

Keep missing answers in [FILL-IN.md](FILL-IN.md) and private form details, if later supplied, in the ignored `source-profile/private-answers.md`. Do not copy private answers into public templates.

## Useful commands

| Request | Procedure |
|---|---|
| Process the inbox | [inbox/README.md](inbox/README.md) |
| Scan for jobs | [07-scan-guide.md](07-scan-guide.md) |
| Tailor for a role | [01-resume-guide.md](01-resume-guide.md), [02-cover-letter-guide.md](02-cover-letter-guide.md) |
| Export documents | [11-automation-guide.md](11-automation-guide.md) |
| Prepare for an interview | [08-interview-guide.md](08-interview-guide.md) |

Editorial notes in résumé/letter Markdown must be blockquotes or live in `notes.md`. The exporter strips blockquotes; it must never strip applicant-facing content accidentally. Review outputs for correct identity, dates, pagination, and readable text.
