"""Reference for technical-drill.md; uses a deliberately small, documented schema."""

from copy import deepcopy


def validate(assets, rules):
    """Report all applicable issues; do not mutate assets or fix their contents."""
    violations = []
    for asset in assets:
        platform_rules = rules.get(asset["platform"])
        if platform_rules is None:
            violations.append(
                f"{asset['path']}: unknown platform {asset['platform']}"
            )
            continue  # No platform rules exist to check this asset against.

        group_rule = platform_rules.get(asset["group"])
        if group_rule is None:
            violations.append(f"{asset['path']}: unknown group {asset['group']}")
            continue

        if asset["size"] > group_rule["max_size"]:
            violations.append(
                f"{asset['path']}: size {asset['size']} exceeds "
                f"limit {group_rule['max_size']}"
            )

        # Independent check: an oversized asset can also have missing mips.
        if group_rule["require_mips"] and not asset["has_mips"]:
            violations.append(f"{asset['path']}: required mips are missing")

    return violations


def self_check():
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
        dict(path="hero", platform="Desktop", group="character",
             size=4096, has_mips=True),
        dict(path="burst", platform="Handheld", group="effect",
             size=2048, has_mips=False),
        dict(path="button", platform="Desktop", group="interface",
             size=512, has_mips=False),
        dict(path="smoke", platform="Desktop", group="effect",
             size=1024, has_mips=True),
        dict(path="visitor", platform="NewDevice", group="character",
             size=1024, has_mips=True),
    ]
    before_assets, before_rules = deepcopy(assets), deepcopy(rules)
    issues = validate(assets, rules)
    assert issues == [
        "burst: size 2048 exceeds limit 1024",
        "burst: required mips are missing",
        "button: unknown group interface",
        "visitor: unknown platform NewDevice",
    ]
    assert assets == before_assets and rules == before_rules
    assert validate([], rules) == []

    # New platform/group, equal limit, and smaller size: no validator changes.
    extended_rules = deepcopy(rules)
    extended_rules["FutureDevice"] = {
        "prop": {"max_size": 512, "require_mips": False}
    }
    for size in (256, 512):
        assert validate([
            dict(path="crate", platform="FutureDevice", group="prop",
                 size=size, has_mips=False)
        ], extended_rules) == []
    assert validate([
        dict(path="crate", platform="FutureDevice", group="prop",
             size=1024, has_mips=False)
    ], extended_rules) == ["crate: size 1024 exceeds limit 512"]
    print("Reference checks passed: multiple issues, boundary sizes, optional mips,")
    print("unknown coverage, non-mutation, empty input, and data-only extension.")


if __name__ == "__main__":
    self_check()
