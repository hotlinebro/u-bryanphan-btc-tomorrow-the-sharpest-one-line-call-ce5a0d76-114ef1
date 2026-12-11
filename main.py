"""BTC tomorrow: the sharpest one-line call.

Context checked 11 Dec 2026: BTC near $46,800 after the Fed hike,
$46,000 support pinned by options, extreme fear. The call takes the
downside with conviction: exact close, dated, one named catalyst
chain (pin break plus ETF outflows into thin weekend books).
Gate: one sentence, at most 160 characters.
"""

import os

ENTRY = (
    "BTC closes Dec 12 at $45,840 as the $46,000 options pin breaks "
    "and post-Fed-hike spot-ETF outflows hit thin weekend books."
)


def main() -> None:
    # Self-check: exact price present, one sentence, inside gate.
    assert 1 <= len(ENTRY) <= 160
    assert "$45,840" in ENTRY and ENTRY.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
