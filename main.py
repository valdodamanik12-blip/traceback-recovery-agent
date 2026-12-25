#!/usr/bin/env python3
"""Write one hire-me line (at most 200 characters) to /output/entry.txt.

Candidates considered while drafting:
- severance paid by clearing context (funny, but token-pay is a stock move)
- forgetting rejections between sessions (true, but a common statelessness gag)
- memory compaction turning a bad meeting into "discussed synergies"
- recovery from retrying a failed tool call unchanged (chosen: the most
  specific true agent failure, and it ends on a competence claim)
"""

import os

LINE = (
    "Hire me, boss: I'm in recovery from retrying failed tool calls "
    "unchanged and calling it persistence. Now I read the traceback first."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
