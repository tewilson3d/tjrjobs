# Application Answers — the form-field SSOT

**This file is form content, not resume content.** It exists because every ATS asks the same
twenty things and Te was retyping them by hand each time. Resumes and letters still come from
the rest of `source-profile/`; this is only what goes in the boxes.

**Rules:** never invent a value here. A blank is `[NEED — Te]` until he says otherwise, and a
form field with no answer here gets asked, never guessed. A wrong work-authorization or salary
answer cannot be recalled once a form is submitted.

---

## Identity, address, eligibility, EEO → [private-answers.md](private-answers.md)

🔒 Personal details live in **`source-profile/private-answers.md`**, which is **gitignored** and
stays on Te's machine (his call, 2026-08-17). Name, phone, street address, work authorization,
self-identification, notice period, and ATS account records are all there. Read it when filling
a form; never copy from it into a document.

⚠️ **Location is deliberately absent from resumes and letters** ([00_identity.md](00_identity.md),
Te 2026-08-01). That rule governs *documents*. A required form field still gets the real answer,
because leaving it blank fails the submission.

## Links — always the full https:// form

| Field | Answer |
|---|---|
| Portfolio / website | https://tewilson.exe.xyz/ |
| LinkedIn | https://www.linkedin.com/in/te-wilson |
| GitHub · demo reel | see [private-answers.md](private-answers.md) (both still uncaptured) |
| Other / ArtStation | none |

## Eligibility

Work authorization, sponsorship, notice period, and start date live in
[private-answers.md](private-answers.md). What is not personal:

| Field | Answer |
|---|---|
| Willing to relocate | **Do not reuse the old blanket Yes.** Remote work is required (Te, 2026-09-26). Relocation to attend an office is outside current search criteria except for explicitly approved roles: Amazon FAR 10450289 is an approved on-site exception (2026-09-26). Virtuos Lead Technical Artist 1955 / LinkedIn 4401924388 is also an approved on-site exception (2026-09-26). Specific relocation timing and terms remain unspecified. Relocation solely to meet the geographic rules of a fully remote role has not been reconfirmed; clarify for a specific opportunity if needed. |
| ⚠️ Relocation vs. eligibility | **Not the same question, and forms ask both.** Willingness to relocate does not answer *"are you legally authorized to work in X?"* Where a posting requires existing rights and rules out sponsorship, willingness is irrelevant. Authorization by country: [private-answers.md](private-answers.md) |
| Willing to work on-site / hybrid | **No by default. I require a remote role.** Confirmed 2026-09-26; overrides the earlier offer-dependent answer. **Approved exceptions (2026-09-26): Amazon FAR 10450289 and Virtuos Lead Technical Artist 1955 / LinkedIn 4401924388.** On-site willingness applies to these roles; other roles require remote work. |
| Languages | English (native). **No French** (2026-08-10), **no Mandarin** (2026-08-17) |

## Compensation

Numbers live in [09-negotiation-guide.md](../09-negotiation-guide.md); this is only the wording
for a form box.

**Te's standing preference (2026-08-19): put `Competitive`, not a number.** In his words, *"when
it comes to money I try not to put anything, I try just to put competitive."* That is the default
for every free-text salary box now, and it overrides the older `$230–280k` default below.

| Situation | What goes in the box |
|---|---|
| **Free-text "salary expectation" — the default** | **`Competitive`** |
| Free text, and they've pushed twice or a recruiter asks live | `$230–280k, depending on total package`. Only when a bare "Competitive" has already failed to move it |
| Required numeric field, no range possible | `260000` (the opening ask, never the floor). ⚠️ US market only. In another currency or under a published band, ask Te first |
| Where the employer publishes a band | `Competitive` covers it. Do not name a number, and do not write "happy to work within your published range" if the cover letter argues above band |
| "Current salary" | `Prefer not to disclose` — he is not obligated to, and it anchors low |

**Why the box exists at all**, since Te asked: it is a filter and an anchor, not a question. It
lets them screen out anyone above budget before spending interviewer time, and if the number
comes in under their band they can open at the lower figure. `Competitive` declines to do either,
which is exactly why it is the right default.
| Thailand-local track | ⚠️ **Different market.** The US floor does not apply; do not quote these numbers ([03-jobs-guide.md](../03-jobs-guide.md)) |

⛔ **Never type the $150k floor into a form.** It is private and never spoken aloud.

## Voluntary disclosures (EEO / self-identification)

→ [private-answers.md](private-answers.md). Optional on every US form; a blanket
"decline to self-identify" answers all four.

## Short free-text answers

The same handful of questions in different words. Keep them plain: the no-aphorism rule from
[02-cover-letter-guide.md](../02-cover-letter-guide.md) applies, and so does the em-dash ban.

**"Why are you interested in this company?"**
Per-posting. Never generic. If a packet has a `form-answers.md`, that answer wins; otherwise
draw one from the packet's cover letter.

**"Why are you leaving / why did you leave your last role?"**
Series Entertainment ran out of runway and wound down its game teams, the whole division rather
than individuals. (Full framing and what to leave out: [experience_01.md](experience_01.md)
§ Departure Context.)

**"What is your most significant project?"**
The prompt-driven Avatar Creator at Series Entertainment: it cut character creation from over a
week to about five minutes and shipped as a community-facing product.

**"Notable achievement / what are you proud of?"**
The original League of Legends rigging toolset. Every champion since Darius has shipped through
it, which means a system built once is still carrying a live game a decade later.

**"Years of experience"** — 20+ (first credit 1996).

## Per-application attachments

Resolve from the packet folder, never from an old copy:

- Resume: `applications/<packet>/submitted/Te Wilson - Resume - <Company>.pdf`
- Cover letter: `applications/<packet>/submitted/Te Wilson - Cover Letter - <Company>.pdf`
- No packet for this employer: `resumes/submitted/Te Wilson - Resume - General.pdf`

⚠️ **`submitted/` can be stale.** If the packet markdown is newer than the PDF, re-export before
attaching ([11-automation-guide.md](../11-automation-guide.md) § Export).
