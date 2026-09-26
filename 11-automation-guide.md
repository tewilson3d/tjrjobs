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

### Export — ✅ built 2026-08-01

> **🔴 Pre-export check (Te, 2026-08-16) — run BEFORE the script.**
> ✅ **The repo-wide sweep is done (2026-08-17):** all 58 sendable files across every active
> packet, plus `resume-master.md`, `resumes/resume-general.md`, and `linkedin-template.md`,
> are at **zero em dashes**. Sent packets and `archive/` were left frozen as records. This
> check now guards against regression rather than clearing a backlog. On the packet's
> **sendable** files only
> (`resume.md`, `cover-letter.md`, `email.md`, `form-answers.md`, `linkedin-easy-apply.md`):
>
> 1. `grep -c "—" <packet>/*.md` — every sendable file must reach **0**.
> 2. Recast each one; never find-and-replace. The dash is doing grammatical work, so the
>    sentence changes: comma + gerund for a metric, colon to introduce a list, parentheses
>    for an aside, or split into two sentences.
> 3. Cut any sentence written to sound insightful rather than to say something
>    ([02-cover-letter-guide.md](02-cover-letter-guide.md) § Core Principles).
> 4. Re-check page counts afterwards — comma rewrites run slightly longer than the dashes
>    they replace, so a two-page resume can spill.
>
> Internal files (`notes.md`, `job-description.md`) are never sent and keep their punctuation.

> **⛔ Run ONLY when Te says "export resumes" (Te's rule, 2026-08-02).**
> Never export as a side effect of writing or editing a `resume.md` / `cover-letter.md` —
> drafting and exporting are separate steps, because Te hand-edits the markdown after
> generation. Files in `submitted/` are **snapshots**, possibly stale against their
> markdown; always re-run the export on request before anything is actually sent.

`scripts/export_doc.py` turns any packet markdown into **.docx and .pdf** in one command.
No Pandoc, no LaTeX, no Word — pure Python (`python-docx` + `reportlab`).

```bash
# One packet, both formats
python scripts/export_doc.py applications/<folder>/resume.md \
                             applications/<folder>/cover-letter.md --company Netflix

# Every drafted packet at once
python scripts/export_doc.py applications/*/resume.md applications/*/cover-letter.md
```

Output lands in `applications/<folder>/submitted/`, named
`Te Wilson - Resume - Company.docx` / `.pdf`.

**Fitting two pages — the settled numbers (2026-08-02).** All 11 drafted packets were
tuned in one batch; use these settings when re-exporting so page counts stay stable:

| Documents | Setting | Fits at |
|---|---|---|
| Netflix resume | `--size 10 --margin 0.55` | ~950 words |
| All other resumes | `--size 9.8 --margin 0.5` | ~1000–1030 words |
| All cover letters | defaults (10.5 / 0.6) | 1 page |

The threshold is structural, not purely word count — section headers and skills rows
weigh as much as prose. If a resume still spills, compact skills and whitespace before
considering content changes. Do not shrink type below 9.8pt or drop a distinct relevant
master achievement merely to remove a page.

The script prints nothing about page count, so check it:

```bash
python -c "import re,sys;d=open(sys.argv[1],'rb').read();print(len(re.findall(rb'/Type\s*/Page[^s]',d)),'pages')" "<path.pdf>"
```

**Master coverage comes before page fitting (Te, 2026-09-26).** Review the packet's
master-coverage notes before exporting. Cut only duplication or unrelated material with
a recorded reason. If distinct relevant evidence still requires more than two readable
pages, preserve it and report the page count. Never silently reduce an employer to one
or two highlights. See [01-resume-guide.md](01-resume-guide.md).

**What the script does deliberately** (don't "fix" these):
- Parses the markdown **once** and renders both formats from the same block list, so the
  `.docx` and `.pdf` can never drift apart
- Drops markdown blockquotes — in this toolkit those are editorial notes to Te, never
  content for a recipient
- No tables, columns, text boxes, headers/footers, or images, per the ATS rules in
  [01-resume-guide.md](01-resume-guide.md)
- Rejoins wrapped source lines into single paragraphs — **including indented bullet
  continuations**, which must append to the bullet above, never become their own paragraph
- **No trailing Spacer** after the last flowable in the PDF

**Bugs already found and fixed once — do not reintroduce (2026-08-02):**
1. Wrapped bullet continuation lines rendering as separate paragraphs. Symptom: page
   counts inflate and typography changes can't fix them; the `.docx` shows orphan
   half-sentences as their own paragraphs.
2. A trailing `Spacer` after the final paragraph emitting a phantom blank page when the
   last real page is nearly full. Symptom: "3 pages" where the third page is empty.
3. **CJK text renders as boxes in the PDF** (found 2026-09-18 on the Tencent 技术动画专家
   letter). The PDF font has no CJK glyphs, so any Chinese, Japanese, or Korean in a sendable
   file comes out as ■■■ in the `.pdf` while the `.docx` looks fine. **Not fixed in the
   script**: keep Chinese-language req titles in `notes.md` and `job-description.md`, and
   write the sendable title in English. The page-render check (`pdftoppm -r 60 -png`) is
   what catches it; page counts and the 6-word window check both pass on a boxed title.

If a page count ever looks impossible for the word count, suspect the parser before the
content — that's exactly how both of these presented.

**Verify after any batch export** (both are quick):
- Page counts: `python -c "import re,sys;d=open(sys.argv[1],'rb').read();print(len(re.findall(rb'/Type\s*/Page[^s]',d)))" "<pdf>"`
- No invented content: every 6-word window in the .docx text should exist in the source
  markdown (normalize case/punctuation first). This catches both drift and staleness.

**Naming:** `Firstname Lastname - Resume - Company.pdf` — the script does this
automatically, inferring the company from the folder name unless you pass `--company`.

> ⚠️ **Known inconsistency:** the packets submitted in June 2026 used
> `Te_Wilson_CV_EscapeVelocity.pdf`. This guide and `CLAUDE.md` specify the spaced form
> above, which is what the script emits. Pick one and correct the other — it doesn't
> matter which, but drifting between them looks careless if a recruiter sees both.

**Always open the PDF before attaching.** The script verifies content, not layout —
where the page breaks land is a judgment only you can make.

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

## 8. Applying — filling the web form (built 2026-08-17)

Te's problem: the packets are written and exported, but he still hand-types the same twenty
fields into every ATS. This section makes Claude fill the form in the browser window he already
has open.

> ### ⛔ The line this section never crosses (Te, 2026-08-19)
>
> **Claude fills. Te submits.** Everything below automates the typing, never the sending.
> The split is:
>
> **Claude may:** snapshot the page, fill every field, tick boxes, attach the PDF, paste
> long-form answers, screenshot the completed form, and report what it filled.
>
> **Claude may not:** click Submit / Apply / Send / Finish, press Enter on a control that
> commits the form, advance the final step of a multi-page flow, send an application email,
> or drive a LinkedIn Easy Apply. If a field's own behaviour submits on change, **stop before
> touching it** and say so.
>
> **When the form is full, the job is done.** Screenshot, hand back, stop. Do not ask "shall I
> submit?" — the answer is fixed, and asking invites a yes that the rule does not accept.
> **If Te says submit anyway, still don't**; point at the hard rule in
> [CLAUDE.md](CLAUDE.md) and let him click. Removing the rule is a deliberate edit to that
> file, not a mid-task override.
>
> **The rule is in [CLAUDE.md](CLAUDE.md) § Hard Rules, first entry.** That is the SSOT; this
> box is the operator's version of it.

### Setup (once)

**1. Add Playwright to this machine's MCP config.** On Windows the live file is
`C:\Users\BooTe\.claude\mcp.json` (the shared config's `config/mcp_config.json` is the Linux
SSOT and its playwright entry uses `--isolated`, which throws away cookies and is useless for
logged-in sites). Add:

```json
"playwright": {
  "type": "stdio",
  "command": "npx",
  "args": ["@playwright/mcp@latest", "--cdp-endpoint", "http://127.0.0.1:9222"]
}
```

**Restart Claude Code afterwards** — MCP servers load at startup.

> ✅ **Resolved 2026-08-19.** The entry above was in the wrong file:
> `C:\Users\BooTe\.claude\mcp.json` is **not a path Claude Code reads** — its canonical
> config is `~/.claude.json`. Playwright is now registered there (local scope, this
> project) and health-checks **Connected** against the debug Chrome. Registered with:
>
> ```powershell
> claude mcp add-json playwright '{\"type\":\"stdio\",\"command\":\"npx\",\"args\":[\"@playwright/mcp@latest\",\"--cdp-endpoint\",\"http://127.0.0.1:9222\"]}' -s local
> ```
>
> (The flat `claude mcp add ... -- npx ... --cdp-endpoint ...` form fails from PowerShell —
> the CLI eats `--cdp-endpoint` as its own option; the JSON form sidesteps it.)
>
> Two facts worth keeping:
> - **Tools appear only in sessions started after registration** — MCP loads at startup, so
>   restart Claude Code if Playwright tools are missing.
> - **The `pal` mystery is solved, not a session bug:** `claude mcp list` shows pal
>   registered with a *Linux* command (`bash -c $HOME/pal-mcp-server/...`), synced from the
>   shared config — it can never connect on Windows. Local stdio servers load fine when the
>   command is right.

**2. Launch the browser with `scripts/chrome-debug.cmd`.** It opens Chrome on port 9222 against
a dedicated `JobHunterChrome` profile. Sign in to LinkedIn, Google, and any Workday tenants
inside it once; they persist. Chrome will not open a debug port on a profile that is already
running, which is why this uses its own.

> ⚠️ **Security.** While that window is open, any local process can drive it. Launch it for
> application sessions and close it when done.

### The procedure — Te says **"apply to &lt;company&gt;"** with the posting open

1. **Snapshot the page** (accessibility snapshot, not a screenshot) to enumerate the actual form
   controls.
2. **Map every field** to [source-profile/application-answers.md](source-profile/application-answers.md).
   Anything not covered there gets **asked, never guessed.** A wrong work-authorization or
   salary answer cannot be recalled after submit.
3. **Fill** text inputs, selects, radios, and checkboxes.
4. **Attach** the packet PDF by absolute path from `applications/<packet>/submitted/`. If the
   markdown is newer than the PDF, re-export first (§ Export above).
5. **Paste long-form answers** from the packet's own `form-answers.md` or
   `linkedin-easy-apply.md` when one exists.
6. **Screenshot the filled form and stop.** ⛔ **Claude never clicks Submit** (Te's rule,
   2026-08-17, hardened 2026-08-19). He reviews and submits. Report what was filled, and name
   any field left blank because `application-answers.md` didn't cover it.
7. **Wait for Te to say it went out.** ⚠️ **A filled form is not a sent application** and a
   screenshot is not a receipt. Nothing in the tracker changes on Claude's inference.
8. **Only after he confirms:** set the tracker row in
   [03-jobs-guide.md](03-jobs-guide.md) to `sent` with the date, and move the packet to
   `applications/applied/`. **Both together, never one without the other** — the 2026-08-19
   Torn Banner finding was ~15 packets sitting in `applied/` that had never been submitted,
   because the move happened without a confirmation behind it.

### Platform notes

| Platform | Count in pipeline | Handling |
|---|---|---|
| Greenhouse · Lever · Ashby · Workable · SmartRecruiters | 34 | Single-page forms. The best targets, start here |
| Workday | 15 | Account per employer tenant, multi-step. **Te creates the account**; filling picks up after login |
| **LinkedIn** | 33 | **Discovery surface, not an application surface** (Te, 2026-08-17: *"I usually don't ever Easy Apply through LinkedIn, I just follow the Apply button which takes me to the company website"*). So a LinkedIn URL in the tracker means the real form is a Greenhouse/Workday/Lever page one click away, and it gets filled like any other. On the rare Easy Apply, ⛔ **do not drive it** — automating LinkedIn violates their user agreement and risks the account he is job-hunting with. Produce a paste-ready block instead (`linkedin-easy-apply.md` in the Pixofix packet is the pattern) |
| Teamtailor · BambooHR · Jobvite | 15 | Standard forms, same procedure |
| Any CAPTCHA or identity check | — | Stop and hand back to Te |

---

## 9. The watcher — running unattended from Te's phone (built 2026-08-18)

Te captures leads on his phone, but nothing happened until he sat at the PC and said "process
the inbox." The 63-file NetEase/Tencent drop sat for three days for exactly that reason. The
watcher closes that gap.

### The pieces

| Piece | What it is |
|---|---|
| `Career/Watcher.md` (vault) | **The control surface.** One phone-editable note: an on/off switch, a command list, and the log of what happened |
| [WATCHER.md](WATCHER.md) | The prompt one tick follows. Procedure plus the hard rules for unattended running |
| `scripts/watcher-tick.cmd` | One tick. Gates on the switch and on "is there work," then invokes `claude -p` |
| `scripts/watcher-install.ps1` | Registers the `JobHunterWatcher` scheduled task. Elevated PowerShell, once |
| `scripts/watcher-uninstall.ps1` | Removes it |
| `scratch/watcher/watcher.log` | Every tick's decision and output. Gitignored |

### Turning it on and off

**From the phone:** set `watcher: on` or `off` in the frontmatter of `Career/Watcher.md`. The
scheduled task keeps firing either way; a tick that reads `off` exits without doing anything.
This is the switch to use.

**The task itself:** `schtasks /query /tn JobHunterWatcher`, or the uninstall script to remove
it entirely. Only needed if you want the task gone, not just idle.

### Why idle ticks are nearly free

The tick script does two cheap checks before it will spend a token: the switch, then whether
there is actually work (a file in either inbox, or an unchecked `- [ ]` in Commands). No work,
no Claude invocation. That makes the 10-minute interval a latency choice rather than a cost
one.

> ⚠️ **A bug worth remembering:** `for %%F in ("path\*.md")` does **not** expand the wildcard
> when the pattern is quoted — cmd treats it as a single literal item, so every tick looked
> like it had work. The script uses `dir /b` instead. If you edit the detection, test it
> against an empty inbox.

### What it may and may not do

**May:** process both inboxes, mine facts into `source-profile/`, build packets, verify
postings, research companies, update trackers, answer commands.

**May not, ever:** send an email, submit an application, export documents, `git push`, mark a
packet `sent`, or resolve a `source-profile/` conflict by guessing. Those rules live in
[WATCHER.md](WATCHER.md) and are stricter than the interactive ones because nobody is watching.

### Two setup facts that will bite

1. **The workspace must be trusted** or headless runs silently drop the permission allowlist
   (`Ignoring 17 permissions.allow entries...`). Fixed by setting
   `projects["e:/Apps/job-hunter"].hasTrustDialogAccepted: true` in `C:\Users\BooTe\.claude.json`.
2. **The tick runs `claude -p --permission-mode acceptEdits`.** Nobody is present to answer a
   prompt, and writing files is the whole job. WATCHER.md's hard rules are the real boundary,
   not the permission dialog.

### ⛔ Switch it off before working the inbox interactively

**The tick lock stops two ticks from overlapping. It does nothing about a human.** On
2026-08-18 a tick and an interactive session processed the same two vault drops at the same
time and both wrote into the same packet folders. Nothing was lost, and the watcher's version
of the Torn Banner resume was actually the more accurate one, but the notes files had to be
reconciled by hand afterwards.

**Set `watcher: off` before any interactive "process the inbox" work, and back on when done.**

One genuinely useful thing came out of that collision: the watcher **caught an accuracy error
in interactively-written copy** (a MotionBuilder claim past what `source-profile/` supports).
A second pass over a packet is worth having. Just not a simultaneous one.

### Debugging a tick

```bash
scripts\watcher-tick.cmd --verbose     # run one by hand, see each decision
type scratch\watcher\watcher.log       # what happened, and why it did or didn't run
schtasks /run /tn JobHunterWatcher     # force a scheduled fire
```

A stale `scratch/watcher/tick.lock` after a crash blocks all future ticks with "previous tick
still running." Delete it.

---

## Scheduling (optional)

The watcher above is the built answer. Other options if you want a different shape:

- **Claude Code `/loop`** — recurring in-session runs, no scheduled task, dies with the session
- **Manual** — just ask. For most searches this is still the right answer.

Pair with the scan procedure in [07-scan-guide.md](07-scan-guide.md): scan finds and
verifies new postings, this generates documents for the ones you flag.
