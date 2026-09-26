# FAR / Simulation: Python practice — QUESTIONS

Ten original practice exercises tailored to asset pipelines, scene processing, and procedural
generation. These are not actual Amazon questions, and the specific FAR assessment format
remains unconfirmed. Use them to practice Python problem solving before the recruiter supplies
more detail.

**This file holds only the problem statements and function signatures.** Solutions, worked
examples, complexity, and edge-case discussion are in
[study_guide_answers.md](study_guide_answers.md). Do not open that file until you have
attempted the problem.

Python 3.10+; standard library only. Inputs follow their stated types; your code should check
the invalid values named in each contract.

## How to study

1. Read the prompt and predict the output for the example by hand.
2. Explain a simple approach in plain language before writing code.
3. Implement it against the signature given.
4. Test an empty input, a duplicate, and a failure case where the contract names one.
5. Say what changes as the input grows: time and working memory, in terms of the input sizes.
6. Only then open the answers file and compare.

Do problems 1–4 first, then 5–8, then 9–10. Each block is harder than the one before.

For each problem, be ready to state the input/output contract, propose a simple solution,
explain your data structure choice, demonstrate an edge case, and give a time/space estimate.
The point is to reproduce and explain the approach, not to memorize code character for
character.


## 1. Missing asset references

**Prompt**

Missing references: return unavailable asset IDs once each.

Preserve first-occurrence order. Inputs contain case-sensitive string IDs.
Example: `['chair', 'lamp', 'lamp', 'sofa'], ['chair'] -> ['lamp', 'sofa']`.
Empty input is allowed; do not mutate either input.

**Signature**

```python
def find_missing_assets(
    references: list[str], available: list[str]
) -> list[str]:
    ...
```


## 2. Group assets by type

**Prompt**

Group `(asset_id, asset_type)` records by type.

Preserve input order within each group. Keep repeated records; do not dedupe.
Example: `[('chair', 'mesh'), ('wood', 'material'), ('table', 'mesh')]`
`-> {'mesh': ['chair', 'table'], 'material': ['wood']}`.
Empty input returns `{}`.

**Signature**

```python
def group_assets(assets: list[tuple[str, str]]) -> dict[str, list[str]]:
    ...
```


## 3. Find two jobs that fit an exact budget

**Prompt**

Find two distinct job indices whose memory sizes sum to `budget`.

Sizes and budget are nonnegative integers. Return any valid pair, or `None`.
Equal sizes at different indices are allowed. Do not reuse a job.
Example: `[4, 7, 3, 5], 10 -> (1, 2)`.
This is an exact-pair exercise, not a general resource scheduler.

**Signature**

```python
def find_job_pair(sizes: list[int], budget: int) -> tuple[int, int] | None:
    ...
```


## 4. Merge frame ranges

**Prompt**

Merge inclusive integer frame ranges, including adjacent ranges.

Return ranges sorted by starting frame; do not modify the input.
Example: `[(10, 12), (1, 3), (3, 6), (7, 8)] -> [(1, 8), (10, 12)]`.
Empty input returns `[]`. Raise `ValueError` if any start exceeds its end.

**Signature**

```python
def merge_frame_ranges(ranges: list[tuple[int, int]]) -> list[tuple[int, int]]:
    ...
```


## 5. Collect scene descendants

**Prompt**

Return all descendants using breadth-first discovery order.

The mapping is `node -> ordered child IDs`; missing keys represent leaves.
Exclude `root`, and return each other node at most once. Input may contain
shared children, repeated links, or cycles: never loop forever.
Example: `{'root': ['A', 'B'], 'A': ['C'], 'B': ['D']}, 'root'`
`-> ['A', 'B', 'C', 'D']`.

**Signature**

```python
def collect_descendants(children: dict[str, list[str]], root: str) -> list[str]:
    ...
```


## 6. Find the slowest render window

**Prompt**

Find the contiguous window with the greatest average render time.

Durations are nonnegative integer milliseconds. Return `(start_index, mean)`.
Choose the earliest window on a tie. Raise `ValueError` unless
`1 <= window_size <= len(durations_ms)`.
Example: `[10, 20, 80, 90, 40], 3 -> (2, 70.0)`.

**Signature**

```python
def slowest_window(
    durations_ms: list[int], window_size: int
) -> tuple[int, float]:
    ...
```


## 7. Order dependent pipeline tasks

**Prompt**

Return a valid task order with every prerequisite before its user.

The mapping is `task -> prerequisites` (NOT `task -> dependents`).
Every referenced prerequisite must also be a key. Repeated prerequisite
names count once. Return any valid order; `{}` returns `[]`.
Raise `ValueError` for an unknown prerequisite or a dependency cycle.
Example: `{'textures': [], 'materials': ['textures'], 'render': ['materials']}`
`-> ['textures', 'materials', 'render']`.

**Signature**

```python
def build_order(prerequisites: dict[str, list[str]]) -> list[str]:
    ...
```


## 8. Keep the largest K assets

**Prompt**

Return the `k` largest `(asset_id, size_mb)` records, largest first.

IDs are unique strings and sizes are nonnegative integer MB values.
Ties may be selected/ordered arbitrarily. `k == 0` returns `[]`; `k > len(assets)`
returns all assets sorted by size. Raise `ValueError` for `k < 0`.
Example: `[('chair', 40), ('room', 300), ('lamp', 15), ('robot', 120)], 2`
`-> [('room', 300), ('robot', 120)]`.

**Signature**

```python
def largest_assets(
    assets: list[tuple[str, int]], k: int
) -> list[tuple[str, int]]:
    ...
```


## 9. Batch a large record stream

**Prompt**

Yield fixed-size batches from a possibly one-pass record-ID stream.

Preserve order and duplicates. Yield the final partial batch; do not yield
empty batches. Do not first load all records into memory.
Raise `ValueError` for `batch_size <= 0` when iteration starts.
Example: `iter(['a', 'b', 'c', 'd', 'e']), 2`
yields `['a', 'b'], ['c', 'd'], ['e']`.

**Signature**

```python
from collections.abc import Iterable, Iterator

def batches(records: Iterable[str], batch_size: int) -> Iterator[list[str]]:
    ...
```


## 10. Place non-overlapping objects reproducibly

**Prompt**

Place circular object footprints in an axis-aligned floor rectangle.

Return `(x, y)` centers for `count` equal-radius circles, entirely inside
`[0, width] x [0, height]`. Circles may touch but must not overlap.
Use a local seeded RNG. With the same inputs and environment, reproduce
the positions without changing Python's global random state.
`count >= 0`; `width`, `height`, `radius` are positive finite numbers;
`max_attempts > 0`. Raise `ValueError` for invalid values or, for nonzero
count, a footprint too large for the floor. Zero count returns `[]`.
`max_attempts` is a TOTAL candidate-attempt budget, not per object.
Raise `RuntimeError` if the budget expires without placing all objects.
Failure does not prove that no valid arrangement exists.
This simplified test does not model mesh colliders or physics.

**Signature**

```python
def place_objects(
    count: int,
    width: float,
    height: float,
    radius: float,
    seed: int,
    max_attempts: int = 10_000,
) -> list[tuple[float, float]]:
    ...
```
