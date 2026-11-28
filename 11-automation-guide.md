# Document generation and export

Automation currently means local document generation. External accounts, inbox watchers, scheduled scans, browser control, and message delivery are not configured.

## Generate a packet

Read the saved job description, factual profile, master résumé, and [03-jobs-guide.md](03-jobs-guide.md). Create the tailored résumé, cover letter when useful, and notes under `applications/YYYY-MM-DD-company-role/`.

Notes record the source URL/job ID, verification date, supported fit, gaps, unresolved questions, and selected evidence. Do not invent answers to complete an application form.

Update the tracker. Building a packet does not submit it or change external profiles.

## Export requested documents

The reusable exporter is [scripts/export_doc.py](scripts/export_doc.py). It requires `python-docx` and `reportlab`. Run from the repository root:

```sh
python3 scripts/export_doc.py applications/YYYY-MM-DD-company-role/resume.md \
  applications/YYYY-MM-DD-company-role/cover-letter.md \
  --company "Company"
```

Use only paths that exist. A cover letter is optional when the requested application does not need one.

The default applicant name comes from the first level-one heading in `resume-master.md`. It controls filenames and PDF/DOCX author metadata. Use `--name "Thitirat Supakditnont"` if an explicit override is needed.

Outputs are placed in the source document's `submitted/` subfolder. That is an export destination, not evidence of submission. The `--format` option selects `docx`, `pdf`, or `both`.

The exporter handles a small Markdown subset; avoid tables and decorative layouts in application documents. Blockquotes are stripped as editorial notes; unresolved editorial markers in sendable text cause an error.

## Review exports

Check the applicant's identity, metadata, contact details, complete text, bullets, page count, and line breaks in both requested formats. An edit to Markdown makes previous exports stale.

The current exporter uses Letter pages and has not been validated for Thai-script PDF output. English drafts are supported; do not assume Thai glyphs render correctly without adding and checking suitable font support.

Regression checks:

```sh
python3 -B -m unittest discover -s scripts -p 'test_*.py'
```

No application has been exported or sent as part of setup. Any export checks use temporary test documents.

## Future integrations

[WATCHER.md](WATCHER.md) records the disabled state. Configure applicant-specific paths and accounts only after an explicit request. Do not reuse account sessions or scheduled tasks belonging to the person operating this workspace.
