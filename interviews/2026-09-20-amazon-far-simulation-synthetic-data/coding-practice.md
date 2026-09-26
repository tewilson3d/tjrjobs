# Amazon FAR: Python practice

Original practice problems. These are not Amazon assessment questions. Start with Drill 1; solutions are intentionally not supplied before the diagnostic. [Plan](prep.md).

## Drill 1: validate a render manifest

Implement `validate_manifest(records, allowed_asset_ids)`.

`records` is a list of dictionaries. Each has exactly three fields: `sample_id` and `asset_id` are strings; `seed` is an integer. These types are guaranteed for the initial problem. `allowed_asset_ids` is a set of strings. Do not change either input.

Return a list of dictionaries in input order, including only records with errors. Each result has `index`, `sample_id`, and `errors`. Errors are strings, ordered as follows:

1. `duplicate_sample_id` when the same sample ID appeared earlier in the input. Earlier invalid records still count as earlier appearances. Only later occurrences receive this error.
2. `unknown_asset` when the asset ID is not allowed.
3. `negative_seed` when the seed is below zero. Zero is valid.

Collect every applicable error for each record. Report errors; do not repair the data or stop at the first invalid record.

```python
records = [
    {"sample_id": "s1", "asset_id": "chair", "seed": 7},
    {"sample_id": "s2", "asset_id": "missing", "seed": -1},
    {"sample_id": "s1", "asset_id": "table", "seed": 0},
]
allowed_asset_ids = {"chair", "table"}

# Expected output:
[
    {"index": 1, "sample_id": "s2",
     "errors": ["unknown_asset", "negative_seed"]},
    {"index": 2, "sample_id": "s1",
     "errors": ["duplicate_sample_id"]},
]
```

Before coding, explain the required output for an empty list and for a repeated ID whose first record was invalid. After coding, test those cases plus a record with all three errors. Explain runtime and additional memory in terms of number of records and distinct IDs; distinguish output memory from working memory.

After the initial solution, the coach chooses one follow-up:

- Input is a generator with millions of records. Yield errors incrementally. What memory remains necessary for exact duplicate detection?
- Add a configured maximum seed per asset. Equality with the maximum is valid. Use configuration rather than asset-specific branches, and agree how missing configuration is handled.

## Drill 2: asset dependency order

Implement `build_order(dependencies)` where a dictionary maps each unique asset ID to a list of asset IDs it depends on. Return each asset once with dependencies before dependents. Any valid order is acceptable. Do not modify input. Raise `ValueError` for a missing dependency or a cycle, including a self-cycle. Repeated dependency edges count once.

Example: `{"scene": ["chair", "light"], "chair": ["material"], "material": [], "light": []}`.

Explain the graph before coding. Test disconnected components, empty input, a repeated edge and a cycle. Follow-up: explain how you would identify assets requiring rebuild after a dependency changes; don't write a scheduler unless asked.

## Drill 3: transformed bounds

Given an axis-aligned box in local coordinates and a 4x4 affine transform, compute its world-space axis-aligned bounds. For this exercise use column vectors, `p_world = M @ p_local`, homogeneous point coordinate 1, and a final matrix row `[0, 0, 0, 1]`. Bounds are ordered and all values finite. Return three-component minimum and maximum tuples. NumPy is permitted for this practice exercise only, not assumed permitted in the assessment.

Test identity, translation, a 90-degree rotation and negative scale. Explain why transforming only the local minimum and maximum corners fails for a general rotation. Follow-up: parent transforms compose as `world_parent @ local_child`; show how you would detect a cycle in a malformed hierarchy.

## Drill 4: pipeline design, not a coding exercise

Practice scenario: generate one million annotated images within 24 hours. Each completed image averages 5 MB including annotations. Before choosing infrastructure, ask about measured rendering cost, resolution, annotation types, validity rate, available compute and whether samples are independent. These numbers are exercise assumptions, not Amazon requirements.

Estimate required successful output rate and storage, state unit conventions, then propose a small design. Discuss worker failure halfway through a task, duplicate delivery, corrupt assets, out-of-memory errors, backpressure, reproducible configuration, partial output and final dataset validation. State what you would measure first and how that measurement could change the design.

## Attempt log

Use `not observed` until an attempt is made. Clarification questions are welcome; record solution hints separately. Do not treat one coached success as evidence of independent readiness.

| Date / exercise | Input/output understood | Correct implementation | Edge cases / tests | Complexity explained | Solution hints | Changed-problem result |
|---|---|---|---|---|---|---|
| Not started | Not observed | Not observed | Not observed | Not observed | Not observed | Not observed |

After feedback, practice a differently worded problem with the same underlying skill. Include some problems outside the 3D domain so familiar terminology does not mask a gap in general problem solving.
