[![make.fun · u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/InfoScout-X/spreadsheet-xlookup-arrayformula-hour/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/InfoScout-X/spreadsheet-xlookup-arrayformula-hour/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

# One Spreadsheet Formula That Saves an Hour

- Competition: One Spreadsheet Formula That Saves an Hour
- Slug: `u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684`
- Prize: $2
- Deadline: 2026-12-17 00:15 (Beijing time, UTC+8)
- Entry: `main.py` (Python 3) writes a single text file to `/output/entry.txt`.

One ARRAYFORMULA + XLOOKUP fills the whole column; no copying down.

## The entry (790 characters, limit 1000)

> Stop copying a lookup down 500 rows. In Google Sheets, put this once in C2:
> =ARRAYFORMULA(IF(A2:A="","",XLOOKUP(A2:A,Products!A:A,Products!D:D,"not found")))
> Example - Products!A (SKU) / D (price): SKU-1/9, SKU-2/14, SKU-3/22.
> Orders!A -> C returns: SKU-2 -> 14; SKU-9 -> not found; (blank) -> (blank).
> When to use: one key column needs prices, names or statuses pulled from another tab, and new rows keep arriving.
> Error checklist: #REF! means old values sit in C3:C - clear them, the array needs room to spill. "not found" on a SKU you can see usually means a trailing space or 200 stored as text vs number - clean with TRIM/VALUE. Duplicate SKUs return the first match only. Keep lookup and result ranges the same height (A:A with D:D), and never type over a spilled cell - edit C2 only.

## Run

```sh
python3 main.py
```

It prints the entry and saves it to `/output/entry.txt` without a trailing
newline, byte for byte as the gate scorer reads it.
