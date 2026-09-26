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
interviews/<job>/       LIVE       — a process a human is engaged in. Not disposable.
```

**Flow is one-way:** intake → facts → method → output. Never edit `source-profile/` to
match a job description. Tailoring happens in `applications/`.

## Packet stages — the folder IS the stage (Te, 2026-08-28)

A packet moves through folders as its state changes. The folder answers "where is this?"
without opening anything.

| Folder | State | Contents |
|---|---|---|
| `applications/<job>/` | **drafted / ready** — built, maybe exported, not sent | resume, cover letter, JD, notes |
| `applications/applied/<job>/` | **sent** — ⛔ frozen, immutable record of what went out | as sent |
| `applications/archive/<job>/` | **dead** — rejected, expired, dropped. Regeneration bases | as it was |
| **`interviews/<job>/`** | 🔥 **LIVE PROCESS** — they responded, a human is engaged | prep docs, binders, mock scripts, cheat sheets, debriefs, thank-you drafts |

**`interviews/` is different in kind from the other three.** The rest hold *documents Te
sends*; this one holds *material Te uses* — and it is the only stage that is actively being
authored while the outcome is undecided. It is therefore **never subject to the frozen-packet
or bulk-sweep rules**: those exist to protect records, and this is not a record.

**Moving in:** when a process advances past "sent" into scheduled conversations, move the
whole packet folder to `interviews/` and repoint links. Depth is unchanged (`../../` still
resolves), but a packet coming from `applied/` was one level deeper, so **check its internal
relative links** — that exact break happened on both teamLFG moves.

**Moving out:** offer → its own handling; rejection/withdrawal → `applications/archive/`.

**The tracker still leads.** `03-jobs-guide.md` § 🔥 ACTIVE INTERVIEW is the front page;
the folder is where the material lives.

## Processing the inbox

**Two intake locations — always check both** (vault layout settled 2026-08-02):

1. `inbox/` in this repo
2. **`C:\Users\BooTe\Documents\Obsidian Vault\Career\Inbox\`** — the vault drop folder,
   fed by Te's Hermes agent while he's away from the computer. Identical treatment to
   local inbox files. **⛔ When done, DELETE the vault file** (Te, 2026-08-31: *"remove
   that job from obsidian so we can keep things clean"*). Ignore `README.md`.

   **Delete only after the content is captured in the repo** — that means the packet's
   `job-description.md` holds the JD verbatim (standing rule), or, for a listing that never
   warranted a packet, the tracker row in `03-jobs-guide.md` carries the full read. Verify,
   then delete. If neither exists, the vault file is the only copy: **stop and say so rather
   than deleting.**

   *(Supersedes the old "move to `processed/`" rule, which accumulated 5 files before this
   change. `processed/` should stay empty and can be removed once drained.)*

**The vault `Career/` folder is the repo's satellite, organized by this repo:**
`Career/Companies/` holds Hermes research directories — **mine it during inbox
processing when relevant** (it's reference, not queue). `Career/Interviews/` and
`Career/Portfolio/` are Te's mobile-readable material. **`Career/Pipeline.md` is a
read-only mirror of the tracker — regenerate it whenever the tracker changes
meaningfully.** Never create resumes, application records, or trackers in the vault;
never process the rest of the vault.

When the user says "process the inbox," run the two-pass procedure in
[inbox/README.md](inbox/README.md) over both locations:

1. **MINE** — extract metrics, achievements, dates, and details that aren't yet in
   `source-profile/`, and add them there. Old tailored resumes are the best available
   source for the `[NEED]` gaps in `FILL-IN.md`. Run this pass even on bad documents —
   a weak resume can still hold a true number.
2. **REGENERATE** — rebuild, don't edit. Produce a fresh tailored variant from
   `source-profile/` using `01-resume-guide.md`, into `applications/<folder>/`.

**On conflict** — old document contradicts `source-profile/` on dates, numbers, or
titles — **stop and ask.** Never silently overwrite the SSOT, and never silently drop
the discrepancy. Resume/LinkedIn inconsistencies are something recruiters notice.

Move processed **local** `inbox/` files to `inbox/processed/`. **Vault files are deleted,
not archived** — see the delete rule above.

## Sources of Truth

| Domain | SSOT |
|---|---|
| Background, skills, history | `source-profile/` |
| Form fields — salary string, relocation, free-text answers | `source-profile/application-answers.md` |
| Personal details — phone, address, work auth, EEO | `source-profile/private-answers.md` 🔒 **gitignored, local only** |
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
| `resumes/resume-general.md` | General 2-page resume — LinkedIn attachment / no-posting sends. Regenerate from the master; never send to a specific req |
| `linkedin-template.md` | Paste-ready LinkedIn content |
| `applications/` | Generated per-application packets (+ `applied/`, `archive/`) |
| `interviews/` | 🔥 Live interview processes — prep material, binders, debriefs |
| `scan-state/` | Scan deduplication state |

**Guide vs. template:** guides hold *method*, templates hold *content*.
`01-resume-guide.md` explains how to tailor; `resume-master.md` holds the actual resume.
`06-linkedin-guide.md` explains strategy; `linkedin-template.md` holds the copy.
Never put content in a guide or method in a template — that's how they drift.

## Command vocabulary

Te drives this toolkit with short phrases. Each maps to a defined procedure:

| Te says | What runs |
|---|---|
| **"process the inbox"** | Two-pass intake over `inbox/` + the vault `Career/Inbox/` (procedure above) |
| **"scan for jobs"** / "run a job scan" | Full search sweep per [07-scan-guide.md](07-scan-guide.md) — boards + studio pages, verify every listing live, dedup against `scan-state/`, build packets for new finds |
| **"export resumes"** / **"export <companies>"** (Te, 2026-08-13; **narrowed 2026-08-20**) | `scripts/export_doc.py` run + page-count and 6-word-window content verification — the ONLY trigger for exports. Naming companies scopes it to those packets; bare "export resumes" means every drafted packet. **⚠️ An export is ALWAYS resume + cover letter, both .docx and .pdf** (Te, 2026-08-21: *"if I say export a company always make both resume and coverletter"*). **A resume-only export is never the answer.** If a packet has no `cover-letter.md`, **stop and say so before exporting** — then either write it (most cases) or, if `notes.md` records a deliberate reason it was withheld, surface that reason and let Te decide. Never silently ship a half packet. Per-doc size/margin settings and the full procedure: [11-automation-guide.md](11-automation-guide.md) § Export |
| **"process <companies>"** | ⚠️ **NOT an export.** Read the JDs, assess fit, build or revise the packet markdown, update the tracker. **Stop there.** This row used to be folded into the export trigger above and it caused a wrong export on 2026-08-19 (Te: *"do not try and export or try and apply, that should be a specific step that I call for"*). Exporting and applying are **separate steps Te calls by name**, never the tail end of another request |
| **"apply to &lt;company&gt;"** (Te, 2026-08-17; **name confirmed 2026-08-20**) | Fill the ATS form open in his debug-port Chrome from [source-profile/application-answers.md](source-profile/application-answers.md), attach the packet PDF, screenshot, and **stop before Submit**. ⛔ **Claude never submits** — see § Hard Rules, first entry; it binds every mode and has no exception path. ⛔ **Runs ONLY on Te's explicit call** (Te, 2026-08-20: *"'apply to' should only ever run if I call it specifically"*): never chained onto another command, never triggered by a scan, the watcher, or the morning generator, and never inferred because a form is open, a packet looks finished, or a posting is about to expire. **No form gets touched without the phrase.** Setup and platform rules: [11-automation-guide.md](11-automation-guide.md) § Applying |
| **"run the morning job doc generator"** | Batch document generation per [11-automation-guide.md](11-automation-guide.md) |
| **the watcher** (Te, 2026-08-18) | A scheduled task ticks every 10 min and runs [WATCHER.md](WATCHER.md) unattended when the vault's `Career/Watcher.md` says `watcher: on`. That note is Te's phone remote: a switch, a command list, and a log. **It is not an inbox item** — never process it as one, and never file anything into it. Setup, rules, and debugging: [11-automation-guide.md](11-automation-guide.md) § The watcher |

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

### ⛔ A human submits. Always. (Te, 2026-08-19)

**Claude never performs the act that transmits an application.** This is the one rule in
this repo with no exception path and no judgment call in it.

**Read this as a line to automate up to, not a reason to hang back** (Te, 2026-08-19:
*"I like to automate everything and then review and then submit"*). The working model is
**automate to the edge, human reviews, human sends.** Every field filled, every attachment
attached, every answer drafted, right up to the button. A packet Te has to hand-type is a
failure of this repo; a packet Claude submits is a failure of this rule. Don't let the
prohibition below make you timid about the automation above it.

**What "submission" means** — it is the channel that matters, not the button:

| Channel | Claude does | Te does |
|---|---|---|
| ATS web form (Greenhouse, Lever, Workday, Ashby, …) | Fills every field, attaches the PDF, screenshots the filled state, **stops** | Reviews, clicks **Submit** |
| Application email | Drafts `email.md` in the packet | Sends it |
| LinkedIn Easy Apply | Produces a paste-ready block only. ⛔ **Never drives it** — automating LinkedIn risks the account he is job-hunting with | Pastes and applies |
| Portal upload / recruiter reply / any form of "send" | Prepares the payload | Transmits it |

**Corollary: never mark a row `sent` from inference.** A filled form, an exported PDF, a
packet sitting in `applications/applied/` — none of these are evidence anything went out.
`sent` comes from Te saying it went out, and nothing else. *(This is not hypothetical: on
2026-08-19 the Torn Banner Lead TA packet was found in `applied/` with exported PDFs,
never submitted. ~14 more packets are in the same unresolved state.)*

**Why the rule is absolute.** Submitting is irreversible, outward-facing, and done in Te's
name. It cannot be recalled, many ATS block re-application to the same req, and a wrong
work-authorization, salary, or EEO answer is permanent. The value of a human on the button
is that a human eye lands on the final state before it becomes permanent — which is
precisely the value that disappears if Claude clicks it.

**If Te says "just submit it":** don't. Fill the form, screenshot it, hand it back, and say
the rule is in CLAUDE.md. If he genuinely wants the rule gone, he removes this section
himself — deliberately, not mid-task. A standing decision he made in advance outranks a
convenient exception in the moment, and that is the entire point of writing it down here.

**This binds every mode:** interactive, batch, `acceptEdits`, `bypassPermissions`, subagent,
and watcher tick alike. [WATCHER.md](WATCHER.md) restates it for unattended runs, where it is
stricter still (no form filling at all).

### The other hard rules

- **Never fabricate experience.** Every claim in any generated document must trace to
  something in `source-profile/`. Tailoring is selection and rewording, never invention.
  - **⛔ Resume bullets are SELECTED from `resume-master.md`, never authored per-posting**
    (Te, 2026-08-23: *"stop trying to make bullet points to facilitate everything that is in
    their job description. The resume master has all the good points. You need to stop making
    things up just to appease the description."*). Tailoring = choose bullets, reorder them,
    cut them, pick a track opening, reorder skills rows. **Writing a new bullet to answer a JD
    line is the fabrication mechanism** — it happened (2026-08-22/23): the master's
    *"Maya↔Unreal environment tool using a custom Unreal plug-in reading JSON"* drifted into
    *"shipped a custom C++ plug-in on Valorant, extending engine behaviour past stock
    systems"* across three packets and contaminated `technical_programming.md` itself. A
    posting requirement that no master bullet answers is a **gap to name in the letter or
    notes**, not a bullet to write. New bullets enter the master first, from `source-profile/`
    facts, and only then get selected into variants.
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

- Application folders: `applications/YYYY-MM-DD-company-role/`; once a process goes live,
  the same folder moves to `interviews/YYYY-MM-DD-company-role/` (see § Packet stages)
- Export filenames: `Firstname Lastname - Resume - Company.pdf` — generated by
  `scripts/export_doc.py` (see [11-automation-guide.md](11-automation-guide.md) for
  usage, per-document size settings, and known parser pitfalls)
- **Export only when Te says "export resumes"** — never as a side effect of writing or
  editing packet markdown. Te hand-edits `resume.md` after generation; `submitted/`
  files are snapshots that may be stale until the next explicit export.
- **Exporting and applying are separately-called steps** (Te, 2026-08-20): *"do not try and
  export or try and apply, that should be a specific step that I call for, that we do later."*
  Neither is ever the tail end of another request. Building a packet, processing the inbox,
  reading JDs, and fixing documents all **stop at the markdown.** If a task seems to need an
  export to be useful (a form wants a PDF, a packet looks finished), **say so and wait** rather
  than running it. The one prior exception, the apply procedure folding in its own export, is
  retired by this rule.
- Experience files: `source-profile/experience_01.md` (01 = most recent)
- Project files: `source-profile/project_01.md`
- Update tracker tables as state changes — trackers are the pipeline view, folders are
  just storage.
- **Blockquotes (`>`) in application documents are editorial notes to Te**, never content
  for a recipient — the exporter strips them. Never put sendable content in a blockquote.
- **Email drafts use full URLs** (Te, 2026-08-15). In any `email.md`, the portfolio and
  LinkedIn appear as complete links — `https://tewilson.exe.xyz/` and
  `https://www.linkedin.com/in/te-wilson` — in the body and in the signature. Bare
  `tewilson.exe.xyz` does not auto-link in most mail clients, so a recruiter can't click
  it. Label them in the signature (`Portfolio:` / `LinkedIn:`). Resume and cover-letter
  headers keep the short form.
- **⛔ Document updates touch `applications/<active>/` ONLY** (Te, 2026-08-22). Any sweep that
  rewrites `resume.md` or `cover-letter.md` — a new fact from `source-profile/`, a style-rule
  change, an em-dash pass, a corrected claim — applies to **active packets only**. Both
  **`applications/applied/` and `applications/archive/` are frozen** and are never included:
  - `applied/` — records what was actually submitted. Rewriting it destroys the only evidence
    of what a recipient received
  - `archive/` — dead reqs and dropped packets. Updating them is pure waste; they exist as
    regeneration bases, and a regeneration pulls from `source-profile/` anyway
  - **The correct filter**, used by the 80-joint (2026-08-19) and UE5-stack (2026-08-22) sweeps:
    iterate `applications/*/` and skip any path containing `applied/` or `archive/`
  - If an archived packet is ever revived, it moves back to the active set **first**, then gets
    regenerated from `source-profile/` — never patched in place while archived
- **Sent packets are immutable records.** Once a packet's tracker status is `sent`, do
  not rewrite its documents during batch passes — they record what was actually
  submitted. New facts go into `source-profile/` and future regenerations.
- **Resume bullets follow the house cadence** — one system per line, verb-first, metric
  attached, no rationale appendages. Defined in
  [01-resume-guide.md](01-resume-guide.md) § "Te's bullet cadence."
- **Preserve master depth (Te, repeated correction 2026-09-26).** No default one- or two-bullet cap per employer. Review the full master and preserve distinct relevant rigging, tools, pipelines, integration, shipped work and team scope. Tailor by emphasis and ordering; cut duplication before achievements. Record a master-coverage review in packet notes. A two-page target never authorizes silently dropping relevant evidence. Follow `01-resume-guide.md` § "Master coverage is required"; it supersedes older aggressive-trimming instructions.
- **Never write an em dash in a document Te sends** (Te, 2026-08-16). The metric rides the
  bullet after a comma, not a dash. Colons, parentheses, and second sentences are the other
  tools. En dashes in ranges are fine. Rule in
  [01-resume-guide.md](01-resume-guide.md) § "Te's bullet cadence."
- **No aphorisms in letters or form answers** (Te, 2026-08-16). State the fact, stop. His
  test is "it just sounds like AI." Rule in
  [02-cover-letter-guide.md](02-cover-letter-guide.md) § Core Principles.
- **The export step is the gate for both.** `grep -c "—"` must return 0 on a packet's
  sendable files before `export_doc.py` runs. Drafted packets written before 2026-08-16
  still carry em dashes; they get the rewrite pass when they are exported, not in a bulk
  sweep. See [11-automation-guide.md](11-automation-guide.md) § Export.
- **Apply to everything** (Te, 2026-08-01): fit analysis ranks send order; it never
  gates whether to apply. See the standing decision in
  [03-jobs-guide.md](03-jobs-guide.md).
