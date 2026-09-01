# Inbox — Drop Zone for Unprocessed Material

Drop raw material here in any format. Claude processes it, extracts anything useful into
`source-profile/`, and files the rest where it belongs.

**Nothing here is a source of truth.** It's a queue.

## LinkedIn Job-Tracker PDFs (adopted 2026-08-14)

**A PDF export/print of the LinkedIn Job Tracker page is a supported intake format** —
drop it here or hand it over in chat. One PDF per stage tab (Saved / In Progress /
Applied) and per pagination page. Two caveats baked into the procedure: LinkedIn's print
**strips job URLs**, so verification runs against company boards and ATS APIs (Workday
CXS, Greenhouse, SmartRecruiters, Ashby, Lever) — supply the actual links for anything
behind a 403 wall (BambooHR, unity.com); and the **logged-out LinkedIn view is a weak
liveness signal** — the tracker PDF proves you saved it, not that it's still open.

## Second intake source: the Obsidian vault (added 2026-08-02)

"Process the inbox" also sweeps
**`C:\Users\BooTe\Documents\Obsidian Vault\Career\Inbox\`** — the drop folder
Te's Hermes agent fills while he's away from the computer (job postings, company leads,
contacts). Files there get identical treatment to files here, with one difference:
**⛔ processed vault files are DELETED, not archived** (Te, 2026-08-31: *"remove that job
from obsidian so we can keep things clean"*). Only that specific folder is watched; the
rest of the vault is never touched.

**The safety condition:** delete only once the content lives in the repo — the packet's
`job-description.md` holding the JD verbatim, or a tracker row carrying the full read for
a listing that never warranted a packet. Verify first. If neither exists, the vault file
is the last copy: say so instead of deleting.

*(The vault's `processed/` subfolder is the retired mechanism. Drain it and it can go.)*

```
inbox/
├── README.md
├── resumes/            ← old resume versions, per-company variants, ancient drafts
├── job-descriptions/   ← JDs for roles you applied to (or want to)
├── notes/              ← brag docs, performance reviews, emails, portfolio copy
└── processed/          ← moved here after mining, so you can see what's done
```

Any format works — `.docx`, `.pdf`, `.txt`, `.md`, screenshots, pasted text in a file.

---

## How to use it

1. Dump files into the right subfolder (or just `inbox/` — sorting is optional)
2. Tell Claude: **"Process the inbox"**
3. Review what gets extracted

---

## What Claude does with them — the two-pass process

### Pass 1 — MINE (the valuable part)

Before every file is processed, redigest all of the guide.md files to ensure you have the latest information, sometimes I changes things by hand

Old resumes are the best available source of the metrics missing from
[FILL-IN.md](../FILL-IN.md). When you wrote a resume for a specific role, you probably
dug up numbers and specifics that never made it back into the master CV.

For each document, Claude extracts:

- **Metrics and numbers** — team sizes, asset counts, timelines, percentages, budgets
- **Achievements** not present in the current `source-profile/`
- **Project details** — systems, tools, and work missing from the master
- **Better phrasings** — sometimes an old bullet is simply written better
- **Dates and locations** — old resumes often carry precise dates the master lost
- **Roles or contracts** missing entirely from the master CV

Anything new gets added to the right `source-profile/` file, and every `[NEED]` marker it
resolves gets closed out.

**This pass runs even if the resume itself was bad.** A weak resume can still contain a
true number worth keeping.

### Pass 2 — REGENERATE

Old resumes don't get "cleaned up" in place. They get **rebuilt** from
`source-profile/` using the current playbook in
[01-resume-guide.md](../01-resume-guide.md) — bullet formula, ATS rules, tailoring
procedure, pre-send checklist.

Rewriting beats editing here. Editing preserves the original's weak structure; the whole
point of this system is that a resume is generated output, not a document you maintain
by hand.

Output lands in `applications/YYYY-MM-DD-company-role/resume.md`.

---

## Conflict handling

When an old resume contradicts `source-profile/` — different dates, different numbers,
different titles — Claude **stops and asks.** It will not silently overwrite your source
of truth or silently ignore the discrepancy.

Common and worth catching:
- Dates that drifted between resume versions
- A number that grew each time it was rewritten
- Title inflation from an earlier application

Whichever is accurate becomes the source of truth. Getting this right matters — an
inconsistency between your resume and your LinkedIn is something recruiters notice.

---

## Job descriptions are especially valuable

If you still have the JD for a role you applied to, drop it in `job-descriptions/`.
Even for jobs long gone, they tell us:

- **What keywords** that class of role actually screens for
- **What level** the posting was pitched at vs. what you applied with
- **Which requirements** you have no evidence for yet — a gap worth closing
- **Comp bands**, if listed

Ten JDs for your target roles is exactly the input the keyword strategy in
[06-linkedin-guide.md](../06-linkedin-guide.md) is designed to consume.

---

## Also worth dropping in `notes/`

- **Performance reviews** — the single best source of quantified achievements, because
  someone else wrote down your impact with numbers
- **Brag docs / self-assessments**
- **Old portfolio or website copy** — often describes projects better than any resume
- **Recommendation letters or LinkedIn recommendations**
- **Emails** where you described your work to someone

---

## Note on `resumes/` at the project root

`resumes/` (root level) holds current source-of-truth documents like your master CV.
`inbox/resumes/` is the unprocessed queue. Don't confuse them — material moves *from*
inbox *into* the system, never the reverse.
