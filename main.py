"""Writes the wayin receipt produced by the runbynobody.com two-call flow."""

from pathlib import Path

RECEIPT = (
    '"I let an agent run a company in public for a week: here is the ledger, the two hires, '
    'and the one thing it got wrong." The Scout of The Way In (runbynobody.com/wayin): '
    "61 out of 100, then 74 after my answer. Way in number 4612."
)


def main():
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(RECEIPT, encoding="utf-8")


if __name__ == "__main__":
    main()
