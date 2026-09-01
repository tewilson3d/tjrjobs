# Notes — Zeromatter, Technical Artist: Pipeline Engineer

**Status:** ⭐ **ACTIVE — Te's top-priority application (2026-08-14: "I really want this job").**
Drafted; resume given the top-level Unreal-forward pass 2026-08-14. Never sent.
**⚠️ The 2026-08-13 "404 — archived" was a FALSE DEATH.** Zeromatter's Next.js site serves
a "We couldn't find that page" shell to automated fetchers on every `/job/*` URL — even for
roles listed live on their own `/jobs` index, where **this posting appears as of
2026-08-14**. Te un-archived the folder himself; he was right. **Rule for this company:
verify via the `/jobs` index, never the individual URL.**
**Created:** 2026-07-31
**JD capture:** ✅ Verbatim (extracted from the site's own JSON payload)

## 🎯 Te's stack intel (2026-08-14)

Te is near-certain **Zeromatter's runtime/rendering stack is Unreal** (site doesn't state
it). The resume now leads with Unreal engineering depth — custom C++ plug-in, PCG, Nanite
exporters, UE5 pipeline benchmarks — without ever *claiming* knowledge of their stack:
tailoring weight, not assertion. **Confirm before the letter ships:** open
`/job/rendering-engineer` in a browser (fetchers get the 404 shell) — if it names Unreal,
the letter can echo their own wording. If they turn out to be Omniverse/custom-Vulkan, the
same resume still works — the C++ plug-in is engine-*extension* evidence either way.

---

## Why this one is worth real effort

Of the two Zeromatter roles, **this is the one to lead with.** Every scope line maps to
something Te has built, and the only true gaps are two *bonus* items plus CI/CD-by-name.
Compare with the Environment Generation role, where **Vex is a stated requirement he
doesn't hold**.

It's also a different bet from everything else in `applications/`: a non-games,
infrastructure-flavored technical art role where the AI/ML work is an asset rather than a
curiosity. If the games market stays slow, this is the shape of the hedge.

## Before sending — blocking

- [ ] **Ask about location and remote policy.** Neither the posting nor the jobs index
      states it. `03-jobs-guide.md` still has remote as the default requirement. Email
      careers@zeromatter.com before investing further.
- [ ] **Ask about compensation band.** Not stated. Floor $150k, target $220k+. A
      small-scale startup may not clear it — worth knowing early.
- [ ] **City, State** on the resume — still a `[NEED]`.
- [ ] Diligence the company: funding, stage, who the "well-known companies" are. 21 open
      roles is a lot of hiring for a self-described "small-scale startup" — that's either
      a fresh raise or an aspirational list.

## Claims audit — what is and isn't asserted

Everything in the resume traces to `source-profile/`. Explicitly **not** claimed:

| Their ask | Status | Handling |
|---|---|---|
| Rust *(bonus)* | ✗ Not held | Named as a gap in the letter |
| React *(bonus)* | ✗ Not held | Named as a gap; TypeScript/JS experience stated instead, which is true |
| CI/CD for content pipelines | ⚠️ Adjacent only | Letter claims validation/review/reproducibility work and explicitly disclaims CI/CD by name |
| ML *(bonus)* | ✓ **Exceeds** | LoRA training + PyTorch is well past "familiarity" — leaned on hard |
| Maya tooling | ✓ Core | 20 years |
| Asset validation | ✓ | Star Atlas Unreal review tool |
| Massive content libraries | ✓ | Massive crowd animation libraries; Riot central repo |
| Deep Python | ✓ | Primary language |

**The CI/CD disclosure is a judgment call.** It's the one scope line with no real evidence
behind it, and volunteering it costs a little credibility up front to buy a lot if they
probe. Reverse it if you'd rather let it come up naturally in conversation.

## Numbers that would strengthen this

Volume is the thing this posting cares about ("shipping massive amounts of content"), and
it's exactly what's missing:

- **How many champions/skins** shipped through the LoL toolset — the single most relevant
  number available for this application
- **Assets/day** through the Star Atlas review tool, and approval time before vs. after
- **Garment count** through the RBF system
- Avatar Creator: how many avatars generated, how many users, cost before vs. after

## Contacts / timeline

- Application contact listed on site: **careers@zeromatter.com**
- LinkedIn: https://www.linkedin.com/company/zeromatter/

## Letter strategy (moved 2026-08-02 from the letter footer)

*Track C (TA/dev hybrid) + ML angle. Drafted 2026-07-31. Rust, React, and CI/CD gaps
disclosed deliberately — see notes.md.*

*(Was an italic footer inside cover-letter.md; the exporter only strips blockquotes, so it leaked into the exported PDFs. Editorial notes now live here or in `>` blockquotes only.)*
