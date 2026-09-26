# What the interview transcripts show

Review date: September 23, 2026. Read alongside the [source index](sources/README.md). All four supplied transcripts were reviewed, including the full coding exercise.

## Overall assessment

You provide specific evidence of character pipeline experience: animator control, rig rebuilding, skin variations, and getting characters playable early. Your best answers connect technical choices to the person using the system.

The main leadership weakness is that you frequently describe a belief where the question calls for a decision or an example. “Communicate,” “adapt,” and “treat everyone as part of the team” are starting points. The missing information is often what you asked someone to change, what you agreed together, what you did when that did not happen, and what improved.

The engineering exercise is a separate priority. You needed substantial prompting to apply a supplied rules dictionary without hardcoding platform branches. That is an observed performance gap in this interview. The transcript cannot establish whether its cause was nerves, lack of recent practice, unfamiliar presentation, or a deeper knowledge gap. Repeated practice on unfamiliar examples will help distinguish those possibilities.

**Outcome update, September 23:** Te reports that Sparx decided not to move forward for the Technical Art Director role. No specific employer rationale was supplied. The patterns below remain coaching observations, not established causes of that decision. teamLFG outcome remains unknown. Polite encouragement and probing questions are not reliable substitutes for hiring feedback.

## What is already working

| Moment | Strength to retain |
|---|---|
| teamLFG opening, 13:03–14:53 (`4.023–4.025`) | The roughly four-day playable-character loop explains a useful result and why early playability mattered. This is stronger than saying you love solving problems. |
| Rigging, 13:25–15:59 (`2.046–2.054`) | You explain why a new skin creates more shape-authoring work, then suggest a transfer/tooling approach. The production cost is visible. |
| Rigging, 19:03–20:57 (`2.066–2.070`) | You connect animator-authored data to engine behavior and explain avoiding duplicate setup. This demonstrates pipeline thinking. |
| Rigging, 34:01–35:39 (`2.108–2.111`) | Naming, destination, and import-setting consistency are concrete reasons to automate. Preserve those examples while adding the missing risks. |
| Production, 08:16 (`3.026`) | Hiring directors and helping define studio values at Tencent is relevant team-building evidence. Develop one actual hiring decision rather than leaving it as a list. |
| Sparx, 36:14 (`1.114`) | You ask whether Camille means culture or posture. A short clarification prevents answering a different question. |
| Sparx, 47:45 (`1.154`); engineering, 101:52 (`2.400`) | Asking what success looks like and what engineering needs from a TA partner is useful. Follow the answer with a specific, relevant example. |

You do not need to become formal or lose your interest in the craft. You need to make the relevant evidence easier to hear.

## 1. Leadership: move from good intentions to management actions

### The distracted team member

**Observed:** In the production conversation, the interviewer narrows the question to a person not meeting expectations at 36:04 (`3.103`). You describe someone leaving work unfinished to help others, then describe small check-ins and “soft little nudges” at 38:04–38:57 (`3.109–3.111`). The interviewer has to ask again what you did to get the person back on track.

**What is missing:** an agreed priority, what qualified as an interruption, how unfinished work was tracked, who protected focus, and the actual result. The example contains a valuable tension: helpfulness was creating delivery problems. Tell that story.

**Possible interpretation:** you are approachable but may rely on reminders rather than setting expectations. That is a risk in the answer, not proof of your normal management behavior.

**Practice:** reconstruct the actual conversation and follow-up. If you only nudged the person and the problem continued, say so. Explain what you would change now, clearly distinguishing that from what you did then.

### The upset employee

**Observed:** At 39:21–41:41 (`3.115–3.119`), you describe an employee as very emotional, compare your thicker skin, and explain repeated private reassurance. You acknowledge you did not fully understand or resolve the cause.

**What to change:** describe observable work situations and their impact. Avoid speculating about ADHD in the preceding story or comparing the person's emotional resilience with yours. Those details are unnecessary for assessing your management.

The private conversations are useful evidence of care. But “there is nothing wrong” can sound like reassurance before understanding the concern. Explain what you asked, what you learned, what support or work adjustment was agreed, and whether it helped. If it did not, this can be an honest learning story rather than a forced success story.

### The unhappy lead at Sparx

**Observed:** Camille asks how you would support a lead unhappy with their career path. At 31:39–33:18 (`1.097–1.099`) you explain that everyone is different and you would gather information and adapt.

**What is missing:** what information, what conversation, and what follows. For this hypothetical question, you can give a proposed process: understand the desired next role, compare it with available opportunities, identify an achievable development assignment, agree support and a review date, and be honest if promotion is unavailable. Do not present that proposed process as a past accomplishment.

## 2. Scope: distinguish managing careers from coordinating delivery

**Observed:** At Sparx 24:04–27:51 (`1.070–1.086`), “thirty” develops into thirty-plus artists across external teams. Camille checks whether they were technical artists and whether you conducted their reviews. You eventually explain that you managed work, while the vendor studios managed careers.

**What to change:** give the reporting relationship in the first sentence. Direct people management, building a studio, and coordinating vendors are three different kinds of experience. All can be relevant; blending their counts obscures your actual responsibility.

Use the saved record as the current reference while the flagged discrepancies are resolved:

- Riot: leading champion/skins technical art and developing direct reports. Actual report count needs reconciliation with the eight-person cap discussed in the production session.
- Tencent: helped hire four director-level roles and co-develop studio values. Directors you helped hire are not automatically your direct reports.
- Star Atlas: four external vendor studios, with no internal direct reports. Thirty-plus contributors and the map/product-lead detail are transcript claims awaiting confirmation before entering the career record.

**Proposed opening:** “My experience covers both direct people management and external delivery leadership. At Riot I managed technical artists and helped people grow into senior and lead roles. At Star Atlas I worked across four vendor studios; their managers handled their careers, while I set technical art standards and supported delivery.” Then answer the precise headcount question with confirmed counts.

## 3. Team building: show how values change decisions

**Observed:** You discuss studio values and hiring at Tencent (`1.043–1.044`, `3.026`), treating vendors as teammates (`3.121`), and building relationships socially (`1.165–1.166`). Those are useful foundations.

**Missing evidence:** who the team needed next, how you assessed that person, how you handled disagreement about a hire, how someone became effective after joining, and when values changed a difficult decision. The recordings do not supply a complete example of those steps.

Build one Tencent story around a real hiring decision. Keep it anonymous. Include your role in the decision, the skill or behavior being evaluated, the evidence discussed, and what happened after the hire. Do not retrofit an invented scorecard or onboarding program into the past.

For an established team such as Sparx, social rapport is helpful but operational trust also requires keeping commitments, understanding existing strengths, allocating work fairly, and acting on problems people raise. Your first-month answer needs to show how you would do that.

## 4. Craft: choose an approach and show its limits

### Answer the requested level of detail

**Observed:** At 23:04–23:21 (`2.077–2.081`), “what kind of data?” gets “JSON,” then “a string,” before you explain components and parent spaces. The interviewer wanted the contents, not the serialization format.

**Better:** “The component definitions and their relationships—such as the limb type and parent spaces—so the rig can be rebuilt. I serialize that as JSON on the joints.” Only add other fields if your implementation actually stored them.

### Compare options before advocating your system

**Observed:** At 39:01–41:23 (`2.123–2.127`), the interviewer asks whether to retain mGear or replace it. You go directly to giving the animator a character built with your rig.

**Risk:** it may sound as though the replacement decision is already made. Your emphasis on animator needs is good, but the answer should first test whether extending their current setup solves the actual limitation.

**Proposed approach:** identify the missing deformation/control, compare extending the current rig with a small alternative prototype, check preservation of existing animation, estimate migration and support work, and agree a decision with the animators. Make your preferred choice after those criteria are stated.

### Complete both halves of a question

**Observed:** At 33:40 (`2.107`), the interviewer explicitly asks for benefits **and risks** of direct Maya-to-Unreal automation. Your answer gives benefits through 35:39, but does not clearly address risk.

**Practice:** add one failure mode and a safeguard: an incorrect configuration can spread bad imports; show validation results, make failures visible, and provide a recoverable publishing path. These are proposed design choices, not claims about your previous exporter.

In the smear discussion, you identify several possible implementations. Improve the answer by asking for the main constraint, choosing one initial test, then stating what would make you switch approaches. Avoid calling the solution straightforward before the cost and constraints are established.

## 5. Engineering: rehearse implementation, not just explanation

### Validation exercise — highest technical practice priority

**Observed across 66:58–100:54 (`2.224–2.398`):**

- The task is to report violations; you also consider fixing assets before the interviewer recenters the task (`2.237–2.238`).
- You initially miss that the second asset violates both its size and mip requirements; you correct this after prompting (`2.243–2.247`).
- The written approach uses platform-specific branches and fixed values; the interviewer asks how it scales (`2.304–2.330`).
- Direct dictionary lookup takes repeated guided steps (`2.351–2.396`).

This is more than a forgotten method name. It is difficulty keeping the input structure, lookup, comparisons, and output contract organized during the exercise. We do not have the shared whiteboard, so this review does not grade unseen code line by line.

The interviewer explicitly says perfect syntax and full completion are not expected (`2.249`, `2.399`). The practice priority is independent reasoning through a small problem, not racing to finish a production system.

Use the [new exercise](technical-drill.md): state the contract, trace one example, write the smallest complete algorithm, then test it. Repeat with different data until you can do it without hints or AI assistance. Use AI afterward to review your reasoning.

### Crash and performance diagnosis

**Observed:** Your crash answer begins with reproduction, then logs and broad validation. At 66:21–66:41 (`2.218–2.221`), the interviewer specifically probes call-stack familiarity; you say you are semi-familiar. This is a useful honest boundary, but a lead expected to partner with engineering should rehearse a concrete first investigation.

A practice answer can start with the exact build, platform, crash report and available call stack, then reproduction and isolation of the recent change. Unreal crash reports can contain call stacks and logs; examining those is different from merely looking for large assets. [Epic: Crash Reporting](https://dev.epicgames.com/documentation/unreal-engine/crash-reporting-in-unreal-engine).

In the performance answer (`2.199–2.208`), you name tools and plausible causes, but do not first establish the limiting resource. Start with a comparable capture on target hardware, determine whether CPU or GPU work is limiting the frame, and distinguish sustained cost from intermittent hitches. Choose the next investigation from that evidence. [Epic: Performance Profiling](https://dev.epicgames.com/documentation/unreal-engine/introduction-to-performance-profiling-and-configuration-in-unreal-engine).

Don't replace uncertain tool/version knowledge with confident guesses. Describe the mechanism you know, state what you would verify, and specify what evidence you would bring to an engineer.

## 6. Judgment and language: remove avoidable ambiguity

| Moment | Why revise it | More useful framing |
|---|---|---|
| Production 14:03 (`3.042`): “AI video slop” and criticism of the company's vision | Can make a reasonable reason for leaving sound contemptuous | Describe the change in the work and why you want a game-focused role. Confirm dates before using current/past employment language. |
| Production 32:47 (`3.096`): you did not really know why character skins were declined | The disagreement story ends without showing understanding or commitment | If known, explain the decision criteria and your next action. If not, acknowledge that finding them out was the missing step. |
| Production 33:44 (`3.099`): artists do not like reading | A broad generalization substitutes for tailoring communication | “For this discussion, a visual prototype made the tradeoff easier to evaluate.” |
| Production 30:28 (`3.090`); Sparx 38:18–38:53 (`1.121–1.122`): extra/off-hours effort | May imply delivery depends on personal heroics | Make the time budget, priority tradeoff, and decision to stop explicit. Don't claim past overtime did not happen. |
| Rigging 26:41 (`2.088`): aside about AI decrypting another tool's code | Distracts from supportability and invites unrelated questions about boundaries | Explain your need for supported extension points, source access where permitted, and a reliable support path. |
| Opening Q&A 19:37–23:02 (`4.039–4.043`): comfort with a studio without AI | The direct answer comes after a long explanation of AI uses | Say you are comfortable first, support it with your established craft experience, then discuss AI only as relevant. |

You also repeatedly emphasize a “full IC workload” alongside management. For a director role, explain how you decide what to do personally and what to delegate. Sparx explicitly wants some hands-on work; the improvement is showing the balance, not pretending you never touch production.

## 7. Concision: finish the answer before expanding it

Long answers are not the only issue. The Sparx first-steps answer at 18:25–19:02 is brief but abstract. The goal is more relevant evidence per answer, not simply fewer seconds.

Try: **direct answer → one example or decision → result or validation → stop.** For leadership, identify your action separately from the team's contribution. For design questions, identify an assumption and a tradeoff. Offer a deeper explanation when useful.

Your opening presentation runs approximately 04:44–16:49, about 12 minutes. Local prep documents disagree on whether the intended presentation was 10 or 15–18 minutes, so this review does not conclude that you exceeded the assigned time. For the next panel, confirm the allocation and practice to it. Put the role-relevant craft and team evidence early; keep the AI section proportional to the job.

Do not count every “like” and “you know” from an imperfect transcript. First fix the answer's structure. Pauses are allowed.

## Facts to reconcile before rehearsing

These are consistency checks, not accusations. No source-profile or resume facts were changed.

| Detail | Transcript | Saved record / action |
|---|---|---|
| Tencent hire order | “Third hire” at Sparx 14:27 (`1.043`); “second employee” in production 08:16 (`3.026`) | Record says second. Confirm the intended distinction or correction. Until then use “founding technical art hire.” |
| Riot team size | Production 07:34 (`3.025`) describes an eight-person cap | Record says five actual direct reports. A cap and actual headcount may differ; confirm before answering largest-team questions. |
| Series employment status | Production uses current-tense descriptions; opening panel refers to a resume showing “2024–present” at 19:37 (`4.039`) | Record says employment ended June 2026. Confirm whether the panel saw an older resume or whether facts changed. Preserve sent documents as records. |
| Additional management details | Tencent two direct reports (`3.026`); Star Atlas map/product responsibility and about thirty contributors (`3.030`, Sparx scope discussion) | Not established in the saved facts reviewed here. Capture after confirmation; do not add silently. |
| Sparx meeting date | Recording title says 09-16; tracker previously inferred September 17 from “tomorrow” | Keep recording label and calendar-date uncertainty separate; timezone may explain it. |

The practical aim is a small set of truthful, complete stories and independently demonstrated technical skills. Memorizing a larger bank of polished claims would leave the observed gaps unresolved.
