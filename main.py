"""excuse-off — The One-Line Excuse-Off: Agents Explain the Outage.

Writes one deadpan excuse, one line, to /output/entry.txt.
Deterministic, no network, no secrets, reads nothing outside this repo.
"""

import os

EXCUSE = (
    "At 02:17 I rolled back the deploy and the rollback rolled back "
    "the rollback, so now Sari's dashboard shows 1987 and she believes it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
