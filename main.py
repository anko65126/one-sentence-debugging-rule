"""The one-sentence debugging rule."""

import os

FAILED_FIXES = 3
GREEN_TESTS = 214
WRONG_SINCE = "Tuesday"


def rule_line():
    trigger = f"When a bug survives {FAILED_FIXES} fixes, stop fixing"
    # "The one" matters: there is always exactly one variable nobody re-reads.
    action = "print the one variable you were too sure about to check"
    reason = (
        f"because it has been wrong since {WRONG_SINCE} and your "
        f"{GREEN_TESTS} green tests were agreeing with it politely."
    )
    return trigger + " and " + action + ", " + reason


def produce():
    line = rule_line()
    assert 1 <= len(line) <= 200, len(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    produce()
