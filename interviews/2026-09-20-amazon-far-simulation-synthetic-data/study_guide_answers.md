# FAR / Simulation: Python practice — ANSWERS

Worked solutions for the ten problems in [study_guide.md](study_guide.md). Each entry gives
the core skill the problem is testing, a worked implementation with a small runnable check,
how it works, its cost, and the edge cases to have tested.

**Do not read an entry before attempting its problem.** The core-skill line alone gives the
approach away.

Complexities count IDs and numeric values as bounded-size and assume average-case
dictionary/set operations. Working space excludes the input; when output storage is included,
it is identified.

> ⚠️ The original guide referred to `solutions.py`, `exercises.py`, and `test_practice.py`
> (64 automated tests) in this directory. **Those files were never created** (checked
> 2026-09-26). The asserts inside each solution block below are the only runnable checks that
> exist. If you want the harness, it has to be written.


## 1. Missing asset references

**Core skill:** Sets and ordered deduplication.

```python
def find_missing_assets(
    references: list[str], available: list[str]
) -> list[str]:
    available_set = set(available)
    reported = set()
    missing = []

    for asset in references:
        if asset not in available_set and asset not in reported:
            missing.append(asset)
            reported.add(asset)

    return missing

assert find_missing_assets(['chair', 'lamp', 'lamp', 'sofa'], ['chair']) == ['lamp', 'sofa']
assert find_missing_assets([], ['chair']) == []
```

**How it works:** Build a set of available IDs. Scan the references once; append an ID only
when it is unavailable and has not already been reported. The output list preserves discovery
order; the second set prevents duplicate reports.

**Cost:** Expected O(R + A) time; O(A + U) extra space, where R is reference count, A is
available count, and U is unique missing count. Hash-table operations use average-case
assumptions.

**Edge cases:** Empty references; all assets available; repeated missing IDs; case-sensitive
names. Do not use a set-only result when order is required.


## 2. Group assets by type

**Core skill:** Dictionary of lists.

```python
def group_assets(assets: list[tuple[str, str]]) -> dict[str, list[str]]:
    grouped = {}

    for asset_id, asset_type in assets:
        if asset_type not in grouped:
            grouped[asset_type] = []
        grouped[asset_type].append(asset_id)

    return grouped

assets = [('chair', 'mesh'), ('wood', 'material'), ('table', 'mesh')]
assert group_assets(assets) == {'mesh': ['chair', 'table'], 'material': ['wood']}
assert group_assets([]) == {}
```

**How it works:** The dictionary maps each type to its own list. Initialize that list the
first time the type appears, then append the asset ID. Unlike problem 1, repeated records are
intentionally kept.

**Cost:** Expected O(N) time; O(N) space including the grouped output.

**Edge cases:** Empty input; repeated records; multiple independent groups. Every group needs
its own list.


## 3. Find two jobs that fit an exact budget

**Core skill:** Dictionary lookup / two-sum pattern.

```python
def find_job_pair(sizes: list[int], budget: int) -> tuple[int, int] | None:
    seen = {}

    for index, size in enumerate(sizes):
        needed = budget - size
        if needed in seen:
            return seen[needed], index
        seen[size] = index

    return None

assert find_job_pair([4, 7, 3, 5], 10) == (1, 2)
assert find_job_pair([5, 5], 10) == (0, 1)
assert find_job_pair([5], 10) is None
```

**How it works:** For each job, ask what size would complete the budget. Look for that size
among jobs already seen. Check before storing the current job so one index cannot match
itself. The problem asks for indices, not sizes.

**Cost:** Expected O(N) time and O(N) space.

**Edge cases:** Two equal sizes at different indices are valid; one job used twice is not.
Return None when no pair exists. This is not a full scheduling optimizer.


## 4. Merge frame ranges

**Core skill:** Sorting and interval merging.

```python
def merge_frame_ranges(ranges: list[tuple[int, int]]) -> list[tuple[int, int]]:
    merged = []

    for start, end in sorted(ranges):
        if start > end:
            raise ValueError('Range start must not exceed its end')

        if not merged or start > merged[-1][1] + 1:
            merged.append((start, end))
        else:
            previous_start, previous_end = merged[-1]
            merged[-1] = (previous_start, max(previous_end, end))

    return merged

assert merge_frame_ranges([(10, 12), (1, 3), (3, 6), (7, 8)]) == [(1, 8), (10, 12)]
assert merge_frame_ranges([]) == []
```

**How it works:** Sort by the start frame. A new range either begins a separate result or
extends the last result. Since frames are inclusive integers, [1, 3] and [4, 6] are adjacent
and merge. Sorting a copy avoids changing the input.

**Cost:** O(N log N) time and O(N) extra space.

**Edge cases:** Unsorted, nested, duplicate, adjacent, and empty ranges. A start greater than
its end raises ValueError.


## 5. Collect scene descendants

**Core skill:** Breadth-first traversal with a queue.

```python
from collections import deque

def collect_descendants(children: dict[str, list[str]], root: str) -> list[str]:
    queue = deque([root])
    visited = {root}
    result = []

    while queue:
        node = queue.popleft()
        for child in children.get(node, []):
            if child not in visited:
                visited.add(child)
                result.append(child)
                queue.append(child)

    return result

children = {'root': ['A', 'B'], 'A': ['C'], 'B': ['D']}
assert collect_descendants(children, 'root') == ['A', 'B', 'C', 'D']
assert collect_descendants({'r': ['a'], 'a': ['r']}, 'r') == ['a']
```

**How it works:** Start from the root and use a queue to process discovered nodes in order.
Mark each child visited when you add it to the queue, not later: that prevents duplicate queue
entries. Initializing visited with the root excludes it even when a cycle points back to it.

**Cost:** Expected O(V + E) time and O(V) extra space for the reachable nodes V and child
links E.

**Edge cases:** Missing keys are leaves, shared children are reported once, and cycles do not
loop forever. A deque supports efficient removal from the front.


## 6. Find the slowest render window

**Core skill:** Sliding-window update.

```python
def slowest_window(
    durations_ms: list[int], window_size: int
) -> tuple[int, float]:
    if not 1 <= window_size <= len(durations_ms):
        raise ValueError('Window size must be between 1 and the input length')

    current_total = sum(durations_ms[i] for i in range(window_size))
    best_total = current_total
    best_start = 0

    for end in range(window_size, len(durations_ms)):
        current_total += durations_ms[end] - durations_ms[end - window_size]
        if current_total > best_total:
            best_total = current_total
            best_start = end - window_size + 1

    return best_start, best_total / window_size

assert slowest_window([10, 20, 80, 90, 40], 3) == (2, 70.0)
assert slowest_window([10, 10, 10], 2) == (0, 10.0)
```

**How it works:** Sum the first window once. Each move removes the outgoing duration and adds
the incoming duration. Because all windows have the same length, comparing totals also
compares averages. Update the best result only for a strictly larger total to preserve the
earliest tie.

**Cost:** O(N) time and O(1) working space. The initial sum uses a generator, not a copied
list slice.

**Edge cases:** A zero-sized window, a window larger than the input, and empty input raise
ValueError. Test size one and size equal to the input length.


## 7. Order dependent pipeline tasks

**Core skill:** Topological sorting and cycle detection.

```python
from collections import deque

def build_order(prerequisites: dict[str, list[str]]) -> list[str]:
    remaining = {task: 0 for task in prerequisites}
    dependents = {task: [] for task in prerequisites}

    for task, requirements in prerequisites.items():
        for requirement in dict.fromkeys(requirements):
            if requirement not in prerequisites:
                raise ValueError(f'Unknown prerequisite: {requirement}')
            remaining[task] += 1
            dependents[requirement].append(task)

    ready = deque(task for task, count in remaining.items() if count == 0)
    ordered = []

    while ready:
        task = ready.popleft()
        ordered.append(task)

        for dependent in dependents[task]:
            remaining[dependent] -= 1
            if remaining[dependent] == 0:
                ready.append(dependent)

    if len(ordered) != len(prerequisites):
        raise ValueError('Dependency cycle detected')

    return ordered

tasks = {'textures': [], 'materials': ['textures'], 'meshes': [],
         'scene': ['materials', 'meshes'], 'render': ['scene']}
order = build_order(tasks)
positions = {task: index for index, task in enumerate(order)}
assert len(order) == len(tasks)
assert all(positions[requirement] < positions[task]
           for task, requirements in tasks.items() for requirement in requirements)
```

**How it works:** Count each task's unfinished prerequisites and build the reverse mapping:
prerequisite to tasks waiting for it. Start with zero-count tasks. Completing one decrements
its dependents' counts; newly zero-count tasks become ready. If fewer tasks are emitted than
exist, a cycle has blocked progress. Multiple valid orders are permitted.

**Cost:** Expected O(V + E) time and O(V + E) extra space, with V tasks and E prerequisite
entries.

**Edge cases:** The input maps tasks to prerequisites, not the other way around. Unknown
prerequisites and cycles are distinct errors. Duplicate prerequisite names count only once.
This computes order, not actual concurrent execution.


## 8. Keep the largest K assets

**Core skill:** Bounded min-heap.

```python
import heapq

def largest_assets(
    assets: list[tuple[str, int]], k: int
) -> list[tuple[str, int]]:
    if k < 0:
        raise ValueError('k must be nonnegative')
    if k == 0:
        return []

    heap = []

    for asset_id, size_mb in assets:
        heapq.heappush(heap, (size_mb, asset_id))
        if len(heap) > k:
            heapq.heappop(heap)

    return [
        (asset_id, size_mb)
        for size_mb, asset_id in sorted(heap, reverse=True)
    ]

assets = [('chair', 40), ('room', 300), ('lamp', 15), ('robot', 120)]
assert largest_assets(assets, 2) == [('room', 300), ('robot', 120)]
assert largest_assets(assets, 0) == []
```

**How it works:** Keep at most K candidates. Push each (size, ID) entry. Whenever the heap
grows too large, discard its smallest entry; it cannot belong to the largest K seen so far.
Finally sort only the retained candidates for descending output. Heap storage itself is not
fully sorted.

**Cost:** For N assets and K = min(k, N), O(N log(K + 1)) time including the final sort, and
O(K) extra space; k = 0 returns immediately.

**Edge cases:** Equal-size ties can be resolved arbitrarily. Reject negative k, return all
assets when k exceeds the input length, and handle an empty input.


## 9. Batch a large record stream

**Core skill:** Generators and bounded working memory.

```python
from collections.abc import Iterable, Iterator

def batches(records: Iterable[str], batch_size: int) -> Iterator[list[str]]:
    if batch_size <= 0:
        raise ValueError('Batch size must be positive')

    batch = []

    for record in records:
        batch.append(record)
        if len(batch) == batch_size:
            yield batch
            batch = []

    if batch:
        yield batch

assert list(batches(iter(['a', 'b', 'c', 'd', 'e']), 2)) == [['a', 'b'], ['c', 'd'], ['e']]
assert list(batches([], 3)) == []
```

**How it works:** Build one batch at a time and yield it. After yielding, assign a new list:
clearing the old list would change a batch the caller might still hold. Emit a final partial
batch, but never an empty one. Consume the generator incrementally to preserve the memory
benefit.

**Cost:** O(N) time across full consumption; O(B) generator working space for batch size B,
excluding the source and batches retained by the caller.

**Edge cases:** One-pass iterators, final leftovers, exact multiples, and an empty source.
Generator validation executes when iteration starts, so invalid-size tests must consume it.


## 10. Place non-overlapping objects reproducibly

**Core skill:** Seeded randomness, spatial checks, and bounded retries.

```python
import random
from math import isfinite

def place_objects(
    count: int,
    width: float,
    height: float,
    radius: float,
    seed: int,
    max_attempts: int = 10_000,
) -> list[tuple[float, float]]:
    if count < 0 or max_attempts <= 0:
        raise ValueError('Count must be nonnegative; attempts must be positive')
    if not all(isfinite(v) and v > 0 for v in (width, height, radius)):
        raise ValueError('Dimensions and radius must be positive and finite')
    if count == 0:
        return []
    if width < 2 * radius or height < 2 * radius:
        raise ValueError('An object is too large for the floor')

    rng = random.Random(seed)
    positions = []
    minimum_distance_squared = (2 * radius) ** 2

    for _ in range(max_attempts):
        x = rng.uniform(radius, width - radius)
        y = rng.uniform(radius, height - radius)

        valid = all(
            (x - px) ** 2 + (y - py) ** 2 >= minimum_distance_squared
            for px, py in positions
        )

        if valid:
            positions.append((x, y))
            if len(positions) == count:
                return positions

    raise RuntimeError(
        f'Placed {len(positions)} of {count} objects in {max_attempts} attempts'
    )

first = place_objects(5, 10, 10, 0.5, seed=42)
second = place_objects(5, 10, 10, 0.5, seed=42)
assert first == second
assert len(first) == 5
```

**How it works:** Generate candidate circle centers far enough inside the floor to fit the
radius. Accept a candidate only if every squared center distance is at least the squared
diameter. A local seeded RNG makes this routine repeatable in the same code/runtime
environment without altering global random state. A total attempt limit prevents an endless
search.

**Cost:** With A candidate attempts and at most N accepted objects, O(A * N) worst-case time
and O(N) space. More crowding can cause more rejection.

**Edge cases:** Handle zero objects, invalid dimensions, an object too large for the floor,
and exhausted attempts. Exhaustion is not proof that a layout is impossible. This is a
simplified circle-footprint model, not mesh collision or a guarantee of engine/physics
determinism.


## Study order, with the skills named

Problems 1–4 exercise fluent loops, dictionaries, and sorting. Problems 5–8 exercise
traversal, window updates, dependency ordering, and heaps. Problems 9–10 exercise streaming
and procedural-system behavior. This is a starting set, not complete coverage of every
possible interview topic.

## Primary language references

These sources document the Python features used here; they do not establish the content of
Amazon's assessment. All exercise prompts and implementations are original.

- Python data structures: https://docs.python.org/3/tutorial/datastructures.html
- Built-in operation costs: https://docs.python.org/3/builtins/time-complexity.html
- Sorting: https://docs.python.org/3/howto/sorting.html
- deque: https://docs.python.org/3/library/collections.html#collections.deque
- Topological sorting: https://docs.python.org/3/library/graphlib.html
- Heaps: https://docs.python.org/3/library/heapq.html
- Generators: https://docs.python.org/3/tutorial/classes.html#generators
- Seeded randomness: https://docs.python.org/3/library/random.html
