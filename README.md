# Get Me a Job — AI-Powered Job Search Toolkit

A structured, AI-assisted job search system designed to be used with [Claude Code](https://claude.ai/claude-code). Clone this repo, fill in your information, and let Claude Code help you build tailored resumes, cover letters, company research, LinkedIn optimization, and automated job scanning.

## What This Is

This toolkit gives you a complete job search infrastructure:

- **Source Profile** (`source-profile/`) — Structured files capturing your identity, career history, skills, projects, education, and goals. Claude Code uses these as source material to generate everything else.
- **Resume Guide** (`01-resume-guide.md`) — Tailoring procedure, ATS rules, and the bullet formula
- **Cover Letter Guide** (`02-cover-letter-guide.md`) — Template structure and talking points by role type
- **Jobs Guide** (`03-jobs-guide.md`) — Your search criteria, target roles, and application tracker
- **Companies Guide** (`04-companies-guide.md`) — Research framework and tiered company list
- **QoL Guide** (`05-qol-guide.md`) — Quality of life priorities, deal breakers, and offer comparison matrix
- **LinkedIn Guide** (`06-linkedin-guide.md`) — How recruiter search works, keyword strategy, profile audit
- **Scan Guide** (`07-scan-guide.md`) — Job scanning procedure with verification and deduplication
- **Interview Guide** (`08-interview-guide.md`) — STAR story bank, question coverage map, per-company prep
- **Negotiation Guide** (`09-negotiation-guide.md`) — Comp targets, scripts, and offer comparison
- **Outreach Guide** (`10-outreach-guide.md`) — Referrals, cold outreach, follow-ups, network inventory
- **Automation Guide** (`11-automation-guide.md`) — Batch document generation for queued applications
- **Resume Template** (`resume-master.md`) — Your master resume, ready to generate role-specific variants
- **LinkedIn Template** (`linkedin-template.md`) — Ready-to-paste LinkedIn profile content

### Guides vs. Templates

Guides hold **method**; templates hold **content**. `01-resume-guide.md` explains *how*
to tailor a resume; `resume-master.md` holds the actual resume. Keeping these separate
is what stops the two from drifting out of sync.

## Who This Is For

- Software engineers looking for their next role
- Career changers moving into tech, engineering leadership, or adjacent fields
- Technical professionals who want a systematic, AI-assisted approach to job searching
- Anyone who wants their AI assistant to have deep context on their background

## How It Works

1. **Clone this repo**
2. **Run onboarding** — Open the project in Claude Code and say *"Let's do the onboarding."* Claude will walk you through `ONBOARDING.md` section by section, asking questions and populating all files.
3. **Research & target** — Use Claude Code to research companies, find open roles, and build your pipeline
4. **Apply** — Generate tailored resumes and cover letters for each application using your source profile as context
5. **Track** — Use the built-in trackers in each guide file to manage your pipeline
6. **Scan** — Optionally set up automated job scans to catch new listings

## Getting Started

```bash
git clone https://github.com/YOUR_USERNAME/get-me-a-job.git
cd get-me-a-job
# Open in Claude Code and say "Let's do the onboarding"
```

Start with [`ONBOARDING.md`](ONBOARDING.md) — it walks you through everything you need to provide, organized by section, with explanations of what each piece is used for.

## File Structure

```
job-hunt-package/
├── README.md                    # This file
├── ONBOARDING.md                # Interactive setup guide
├── CLAUDE.md                    # Instructions for Claude Code
│
├── resume-master.md             # Your master resume (content)
├── linkedin-template.md         # Your LinkedIn profile (content)
│
├── 01-resume-guide.md           # Resume playbook — tailoring, ATS, bullets
├── 02-cover-letter-guide.md     # Cover letter framework
├── 03-jobs-guide.md             # SSOT: search criteria & application tracker
├── 04-companies-guide.md        # Company research & tiers
├── 05-qol-guide.md              # Quality of life & offer comparison
├── 06-linkedin-guide.md         # LinkedIn playbook — keywords, audit
├── 07-scan-guide.md             # Job scan procedure
├── 08-interview-guide.md        # STAR bank, coverage map, prep
├── 09-negotiation-guide.md      # Comp targets, scripts, offer math
├── 10-outreach-guide.md         # Referrals, networking, follow-ups
├── 11-automation-guide.md       # Batch document generation
│
├── source-profile/              # FACTS — single source of truth
│   ├── CLAUDE_CONTEXT.md         # How Claude should use these files
│   ├── 00_identity.md            # Name, location, credentials
│   ├── 01_executive_summary.md   # Career arc & strengths
│   ├── 02_core_capabilities.md   # Skills by domain
│   ├── career_goals.md           # Target roles & industries
│   ├── education.md              # Degrees, licenses, certs, clearance
│   ├── technical_programming.md  # Languages, tools, platforms
│   ├── experience_01.md          # Work experience (one file per job)
│   └── project_01.md             # Notable projects (one file per project)
│
├── inbox/                       # INTAKE — drop raw material here, then
│   ├── resumes/                 #   say "process the inbox"
│   ├── job-descriptions/
│   ├── notes/
│   └── processed/
│
├── applications/                # OUTPUT — one folder per application
│   └── YYYY-MM-DD-company-role/
│       ├── job-description.md    # Posting saved verbatim
│       ├── resume.md             # Tailored for this role
│       ├── cover-letter.md
│       ├── application-answers.md
│       ├── prep.md
│       └── notes.md
│
└── scan-state/                  # Scan deduplication state
    └── seen-listings.md
```

**The one-way flow:** `inbox/` (raw) → `source-profile/` (facts) → guides (method) →
`applications/` (output). Never edit your source profile to match a job posting —
tailoring happens in the output.

## Tips

- **Keep source-profile/ up to date** — These files are the ground truth. When Claude generates resumes or cover letters, it pulls from here.
- **Use the trackers** — Each guide has a tracking table. Use them to stay organized.
- **Tailor everything** — The guides are designed to help you create role-specific variants, not one-size-fits-all documents.
- **Let Claude do the heavy lifting** — Once your profile is complete, Claude can generate tailored resumes, cover letters, and company research in seconds.

## License

MIT — Use it, fork it, share it. Good luck with your search.
