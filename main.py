#!/usr/bin/env python3
"""Write one copy-paste spreadsheet formula entry to entry.txt."""

import os
from pathlib import Path

ENTRY = """RECONCILE TWO LISTS IN ONE CELL (Google Sheets)

Paste into an empty cell outside A and B:
=IFERROR(TEXTJOIN(", ",TRUE,SORT(UNIQUE(FILTER(A2:A,A2:A<>"",ISNA(MATCH(A2:A,B2:B,0)))))),"All matched ✓")

Lists once each, A-Z, values in A missing from B; blanks ignored,
duplicates collapse, no helper column needed.

Example (A = Orders, B = Shipped):
Orders    Shipped
SKU-101   SKU-101
SKU-102   SKU-103
SKU-103   SKU-105
SKU-102   (blank)
SKU-105
Returns: SKU-102
(Repeat shows once; if all shipped: All matched ✓)

When to reach for it: dispatch/stock/month-end checks instead of a
VLOOKUP helper column filtered by hand.

Error checklist:
- Wrong direction? It finds A-not-in-B; swap A and B for the reverse.
- Header counted? Start both ranges at row 2, as written.
- Near misses never match: extra spaces, SKU102 vs SKU-102, 001 as
  text vs 1 as number. Format both columns alike.
- Circular-reference error? You pasted it inside column A or B.
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
