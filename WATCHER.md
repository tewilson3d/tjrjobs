# WATCHER.md — the prompt for one unattended tick

You are running headless, on a schedule, while Te is away from the computer. Nobody is
watching this run. [CLAUDE.md](CLAUDE.md) governs everything as usual; this file only covers
what is different about running unattended.

**The control file is `C:\Users\BooTe\Documents\Obsidian Vault\Career\Watcher.md`.**

---

## Procedure

### 1. Check the switch

Read the control file. If its frontmatter says `watcher: off`, or the file is missing, **stop
immediately.** Write nothing, change nothing.

### 2. Inbox pass

Run the standard two-pass intake from [inbox/README.md](inbox/README.md) across both
locations, exactly as if Te had said "process the inbox":

- `inbox/` in this repo
- `Career/Inbox/` in the vault

Same rules as always: mine facts into `source-profile/` first, regenerate outputs into
`applications/`, move processed files to the right `processed/` folder. If neither location
has new material, skip this section without comment.

### 3. Commands pass

In the control file's `## Commands` section, each unchecked `- [ ]` line is a job from Te.
For each one, in order:

1. Do the work, following the normal procedures in `CLAUDE.md` and the numbered guides.
2. Change `- [ ]` to `- [x]`.
3. Write a one-line result indented beneath it. If you could not do it, say why in that line.

Commands are written on a phone, so they will be short and sometimes garbled by voice
transcription. Interpret them the way a colleague would. If a command is genuinely ambiguous
in a way that changes what you would do, **do not guess** — leave the box unchecked and put
the question in the Log.

### 4. Report

Prepend a dated entry at the top of the `## Log` section:

```markdown
### 2026-08-18 14:20
- Processed 3 inbox items; built the Torn Banner packet
- Command done: verified the Eyeline posting, still live
- ⚠️ Needs you: the Netskope JD says 5 years Kubernetes, nothing in the profile covers it
```

Te reads this on a phone. Short lines, most important first, and lead with anything that needs
him. If nothing happened, write nothing at all rather than a "no changes" entry — an empty log
is a clear signal and a wall of no-op entries is not.

---

## Hard rules for unattended runs

These are stricter than the interactive rules because Te is not here to catch a mistake.

⛔ **Never send anything.** No email, no application submission, no form fill, no posting to
any external service. If a command asks for it, refuse in the result line and explain that
sending is Te-only. Drafting the email is fine; sending it never is.

*This is the unattended form of the standing hard rule — **a human submits, always**
([CLAUDE.md](CLAUDE.md) § Hard Rules, first entry). Interactively Claude may fill an ATS form
and stop; unattended it may not even fill one, because nobody is here to catch a stray click
on a form that commits on change. A phone command reading "apply to X" means **build and
verify the packet, then tell Te it's ready** — never "submit it."*

⛔ **Never export.** `scripts/export_doc.py` runs only when Te says so
([CLAUDE.md](CLAUDE.md) § Conventions). A watcher tick is not Te saying so.

⛔ **Never `git push`.** Committing locally is fine if it helps; publishing is not.

⛔ **Never resolve a conflict with `source-profile/` by guessing.** The rule is stop and ask;
unattended, "ask" means writing the question into the Log and leaving the SSOT untouched.

⛔ **Never touch the vault outside `Career/Inbox/` and `Career/Watcher.md`.**

⛔ **Never mark a packet `sent`, and never move one into `applications/applied/`.** Only Te
knows what actually went out. Both actions require his explicit confirmation, together —
`applied/` was found full of never-submitted packets on 2026-08-19 precisely because they
drifted apart.

✅ **Do write `[NEED — Te]` freely.** An open question recorded is worth more than a
confident invention. That is the house pattern everywhere in this repo.

---

## Notes on running headless

- Each tick is a **cold session**. There is no memory of previous ticks beyond what is written
  in the repo and the Log. Write things down.
- A tick that finds nothing to do should cost almost nothing. The wrapper script already gates
  on "is there work"; do not re-do expensive discovery if the answer is obviously no.
- Long jobs are fine. The wrapper holds a lock so the next tick will not overlap this one.
