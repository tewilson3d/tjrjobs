# Data-driven asset validation drill

This is a **new practice problem** based on the skill tested at teamLFG, not a reconstruction of the unseen interview whiteboard. Work without AI or the reference solution on the first attempt. Fifteen minutes is a practice target, not a claim about the interview's deadline.

## Contract

Write `validate(assets, rules)` in Python or clear pseudocode. Return a list of readable violations. Each violation must identify the asset and the problem. Report all applicable violations per asset. Do not change the assets.

Inputs are structurally valid for this first exercise: each asset has `path`, `platform`, `group`, `size`, and `has_mips`; size is one positive integer; has_mips is a Boolean. Width/height, actual texture files, and engine APIs are out of scope.

- Select rules using the asset's platform and group.
- Size must be **less than or equal to** the group's limit.
- If that group requires mips and the asset lacks them, report a violation.
- An optional mip requirement does not prohibit an asset from having mips.
- Report an unknown platform or group explicitly; never silently call it valid.
- Adding a platform or group with these same rule types must require only a rules-data change, not another platform-specific branch.

```python
rules = {
    "Desktop": {
        "character": {"max_size": 4096, "require_mips": True},
        "effect": {"max_size": 2048, "require_mips": False},
    },
    "Handheld": {
        "character": {"max_size": 2048, "require_mips": True},
        "effect": {"max_size": 1024, "require_mips": True},
    },
}

assets = [
    {"path": "hero", "platform": "Desktop", "group": "character",
     "size": 4096, "has_mips": True},
    {"path": "burst", "platform": "Handheld", "group": "effect",
     "size": 2048, "has_mips": False},
    {"path": "button", "platform": "Desktop", "group": "interface",
     "size": 512, "has_mips": False},
    {"path": "smoke", "platform": "Desktop", "group": "effect",
     "size": 1024, "has_mips": True},
    {"path": "visitor", "platform": "NewDevice", "group": "character",
     "size": 1024, "has_mips": True},
]
```

## Before coding

Explain the input, output, and rule lookup in three sentences. Trace `hero` and `burst` aloud. Write the expected violations on paper. Only then implement the function.

## Check your reasoning

1. Does `burst` produce **two** violations?
2. Does `hero` pass exactly at the size limit?
3. Does `smoke` pass even though it has mips that are not required?
4. Do you report both kinds of unknown rule coverage?
5. Can a smaller valid asset pass without equaling the limit?
6. Does a new platform work when added only to the rules?
7. Are the input assets unchanged afterward?

For the supplied dataset, expect four violations total: two for `burst`, one for `button`, and one for `visitor`. No issue for `hero` or `smoke`.

## After your attempt

Read [the reference solution](validator_reference.py). Run it with:

```powershell
python interviews/2026-09-23-interview-coaching/validator_reference.py
```

Python dictionaries support direct lookup by key and `get()` for possibly missing keys; lists use `append()` to collect another item. Review the official [Python data structures tutorial](https://docs.python.org/3/tutorial/datastructures.html) if those operations do not feel automatic.

Explain what `rules[asset["platform"]]` returns in words. Then explain why `asset["size"] > rule["max_size"]` reports a failure, rather than testing equality. Understanding those two lines matters more than remembering a polished explanation of dictionaries.

## Next attempts

- Change the names and limits; add another group. Solve from an empty file.
- Return structured issues with a code, path, actual value, and expected constraint.
- Add malformed asset data and decide how to report it without crashing or hiding other valid checks.
- Add a genuinely new rule type, such as a permitted-format list. Discuss what code must change. Data-driven platforms do not magically make every new kind of check free.
- Explain how a separate, explicitly requested repair tool would differ from this validator. Keep reporting and changing assets distinct.

Practice is complete when you can solve a changed version, test the boundaries, and explain the choices without hints. A memorized solution to these exact inputs is not enough.
