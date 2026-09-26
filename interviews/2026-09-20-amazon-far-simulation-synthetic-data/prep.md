# Amazon FAR: coding interview preparation

Started September 26, 2026. Requisition 10450289. [Job description](job-description.md) | [Coding drills](coding-practice.md) | [Previous transcript fault map](../2026-09-23-interview-coaching/fault-map-next-mock.md).

## What we know

- Te reports a coding test and is very comfortable with Python. Python is the preparation language; permitted test languages remain to be confirmed.
- The posting asks for Python proficiency, C++ familiarity, 3D pipelines, spatial transformations, procedural environments, rendering throughput, and software design with reliability and scaling.
- The work generates synthetic data for robotics perception models. It involves collaboration with researchers; this is not evidence that the coding test asks candidates to train a model or build a simulation engine.
- Test date, duration, platform, live versus asynchronous format, allowed libraries/tools, and evaluation topics are not yet provided. A clarification is pending. No particular engine, algorithm difficulty, question count or SDE interview format is assumed.
- On-site work is an approved exception. Resume and existing exports remain unchanged.

## Preparation strategy

Prepare general Python problem solving alongside the 3D pipeline domain. Fluency with Python tools is valuable; interview practice should establish whether you can independently translate an unfamiliar specification into correct code under time pressure.

Amazon's general engineering guidance recommends computer science fundamentals, coding practice without relying on an IDE, and checking scope with the recruiter. Its SDE II guidance emphasizes valid code, testing, edge cases and robustness. These are useful practice standards, not confirmation that this FAR role uses the SDE II assessment or loop. Sources: [general technical topics](https://amazon.jobs/content/en/how-we-hire/interview-prep/software-development-topics), [SDE II guidance](https://www.amazon.jobs/content/en/how-we-hire/sde-ii-interview-prep), reviewed September 26.

Initial time allocation, a coaching choice to revise after the first diagnostic: 50% Python coding, 30% pipeline design, 20% 3D/synthetic-data concepts. Increase algorithm practice if the invitation confirms a general coding assessment. Increase domain coding if it specifies geometry or engine tasks.

| Priority | Practice | Why it belongs |
|---|---|---|
| 1 | Dictionaries, sets, lists, sorting, loops, clean function contracts, time/space complexity, tests | General coding foundation and the most direct response to the earlier transcript difficulty. |
| 2 | Queues, heaps, graph traversal, dependency ordering and cycle detection; basic searching and recursion | Useful both in general exercises and asset/build/simulation task pipelines. Practice a non-3D variant too. |
| 3 | Iteration over large inputs, deduplication, batching, bounded queues, retries, validation and partial failure | Converts familiar artist tooling into dependable batch processing. |
| 4 | Local/world transforms, parent-child composition, coordinate/units conventions, AABBs, simple collision checks | Directly grounded in the posting's spatial-transformation and computational-geometry requirements. |
| 5 | Rendering bottlenecks, deterministic generation, annotations, dataset versioning and data quality | Grounds an explanation of how a synthetic-data pipeline serves model training. |
| 6 | USD concepts and OpenVDB's purpose; focused C++ refresh if needed | Named in the posting, but API memorization is lower priority until test details arrive. |

Avoid making a full engine demo, installing a large simulator, or memorizing obscure API calls the first preparation task. A small executable Python problem gives us a faster assessment of what needs work.

## First practice session: 60 minutes

1. 5 minutes: confirm available test information and explain the exercise contract.
2. 25 minutes: independently solve Drill 1 in Python. For a live-style mock, explain decisions briefly as you work. For an asynchronous-style mock, prioritize executable code and checks.
3. 10 minutes: test empty inputs, missing references and repeated IDs; inspect complexity.
4. 10 minutes: change one requirement and adapt the code. Record hints separately from clarifying questions.
5. 10 minutes: review the actual attempt and choose the next practice topic.

No score or readiness claim before observing an attempt. If a problem exposes a gap, explain the concept, retry, and then use a different problem to check transfer.

## Sequence after the diagnostic

These are sessions, not a calendar commitment; schedule depends on the test date.

| Session | Work product |
|---|---|
| 1 | Correct manifest-validation function and tests; record where help was needed. |
| 2 | Asset dependency ordering with missing-dependency and cycle handling; then solve an unfamiliar graph exercise. |
| 3 | Timed general Python problem involving grouping/searching/queues; explain time and space costs. |
| 4 | Small scene hierarchy: compute world-space positions and transformed bounds with explicit matrix conventions. |
| 5 | Design a reproducible, restartable synthetic-data batch pipeline; identify bottlenecks and quality checks. |
| 6 | Mock matching the confirmed test format; follow with a changed problem to distinguish learning from memorization. |

If only one day remains: prioritize the diagnostic, one unfamiliar coding problem, and a short architecture discussion. Do not cram an entire simulator stack.

## Domain model to explain clearly

Validated assets -> versioned scene recipe -> procedural placement -> simulation/render workers -> images and annotations -> quality checks -> dataset publication.

This is a proposed practice design, not a claim about Amazon's internal architecture. A scene recipe should specify asset versions, generation parameters, random seed and relevant engine/render settings. A seed alone does not guarantee identical physics or rendering across hardware and software versions.

The useful unit is a valid training sample or episode, not simply a frame rendered. Ask researchers which outputs are needed, which distributions to cover, how quality is assessed, and how generated data will be compared against real-world evaluation. Potential outputs include RGB, depth, segmentation or poses, depending on the task. Visual realism alone does not establish training usefulness.

For a scaling discussion, explain:

- Where CPU preparation, GPU rendering and storage transfer limit throughput; measure stage times before optimizing.
- How workers receive bounded jobs, avoid exhausting memory, and recover from interruption.
- How retries use stable task IDs and a controlled commit step so partially written or duplicate outputs are not published as valid results.
- How manifests track scene, asset and configuration versions, seeds, output checksums and validation outcomes.
- How splits avoid near-duplicate scenes leaking across training and evaluation sets.
- How to vary lighting, materials, camera poses and object layouts within constraints that preserve valid labels and useful coverage.

## Use your experience precisely

| Real example | Connection to this role | Detail to rehearse |
|---|---|---|
| Riot Maya/Unreal environment synchronization | Cross-tool scene data and integration | What data moved, how updates were represented, and an actual failure or debugging case. Do not answer only with the serialization format. |
| Star Atlas PCG and DCC exporters | Procedural environments and reusable asset workflows | Inputs, constraints, validation and performance decisions you actually made. No invented data-volume metric. |
| Riot repository used by 60+ artists | Shared tooling and maintainability | Actual extension/review/release practices; distinguish known facts from what you would now improve. |
| Series cross-DCC Avatar Creator | Automation across incompatible runtimes | Interfaces, artist control, validation and the supported time reduction. Do not portray this as a robotics training-data system. |

## Changes to carry over from earlier interview coaching

The engineering transcript showed difficulty keeping a reporting task separate from repair work, collecting multiple violations, and using configuration data instead of hardcoded branches. This is an observed performance issue in that interview, not a diagnosis of Python proficiency or its cause.

For each problem: restate input/output -> clarify ambiguous cases -> walk through a small example -> choose data structures -> implement -> test -> explain complexity. Keep domain commentary short until the requested function works. When asked about both benefits and risks, cover both. In a design question, identify constraints and alternatives before advocating a rebuild.

## Information to capture from the invitation

Date/time and timezone; assessment deadline versus booked session; live or asynchronous; duration; language and Python version; available libraries; editor/platform; whether code can be executed; permitted reference/tool use; general algorithms versus domain coding; whether system design is assessed separately. No recruiter message has been sent.

## Focused references

- [Amazon technical interview guidance](https://amazon.jobs/content/en/how-we-hire/interview-prep/software-development-topics): start with the linked coding examples and sample environment.
- [OpenUSD introduction](https://openusd.org/release/intro.html): scene representation, composition and reusable assets; relevant because USD appears in the JD.
- [NVIDIA synthetic-data documentation](https://docs.isaacsim.omniverse.nvidia.com/latest/synthetic_data_generation/index.html): optional concrete examples for the domain vocabulary. This does not establish that Amazon uses Isaac Sim.

The external references were opened September 26, 2026. The curriculum and exercises are original coaching recommendations, not leaked or predicted Amazon test questions.
