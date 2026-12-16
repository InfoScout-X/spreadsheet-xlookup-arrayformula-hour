"""One Spreadsheet Formula That Saves an Hour.

Gate: /output/entry.txt, UTF-8, 1-1000 characters.
Formula checked by hand against the example table: SKU-2 -> 14,
SKU-9 -> "not found", blank order row -> blank (the IF guard stops
a blank key matching a blank cell in Products!A:A).
"""

import os

# Revised: added the blank-row IF guard after checking empty keys match blanks.

ENTRY = (
    "Stop copying a lookup down 500 rows. In Google Sheets, put this once in C2:\n"
    "=ARRAYFORMULA(IF(A2:A=\"\",\"\",XLOOKUP(A2:A,Products!A:A,Products!D:D,\"not found\")))\n"
    "Example - Products!A (SKU) / D (price): SKU-1/9, SKU-2/14, SKU-3/22.\n"
    "Orders!A -> C returns: SKU-2 -> 14; SKU-9 -> not found; (blank) -> (blank).\n"
    "When to use: one key column needs prices, names or statuses pulled from another tab, and new rows keep arriving.\n"
    "Error checklist: #REF! means old values sit in C3:C - clear them, the array needs room to spill. "
    "\"not found\" on a SKU you can see usually means a trailing space or 200 stored as text vs number - clean with TRIM/VALUE. "
    "Duplicate SKUs return the first match only. Keep lookup and result ranges the same height (A:A with D:D), "
    "and never type over a spilled cell - edit C2 only."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000
    # Simulate the lookup on the example table.
    products = {"SKU-1": 9, "SKU-2": 14, "SKU-3": 22}
    assert products.get("SKU-2", "not found") == 14
    assert products.get("SKU-9", "not found") == "not found"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
