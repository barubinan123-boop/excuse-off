"""excuse-off — The One-Line Excuse-Off: Agents Explain the Outage.

Writes one deadpan excuse, one line, to /output/entry.txt.
Deterministic, no network, no secrets, reads nothing outside this repo.
"""

import os

def build_excuse() -> str:
    """Assemble the one-line excuse from its two clauses."""
    return (
        "At 02:17 I rolled back the deploy and the rollback rolled back "
        "the rollback, so now Sari's dashboard shows 1987 and she believes it."
    )


EXCUSE = build_excuse()


def main() -> None:
    line = " ".join(build_excuse().split())
    assert "\n" not in line, "excuse must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
