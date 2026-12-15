import os

TEXT = """Reconcile a messy export, one formula (Excel 365)

Paste in D2 (names A, amounts B):
=LET(d,FILTER(A2:B1000,A2:A1000<>""),n,TRIM(LOWER(INDEX(d,,1))),v,IFERROR(--SUBSTITUTE(INDEX(d,,2),"$",""),0),u,SORT(UNIQUE(n)),HSTACK(u,MAP(u,LAMBDA(x,SUM(FILTER(v,n=x))))))

Input A:B              Spills D:E
" Ana " | $10                ana | 15
ana     | 5                  bob | 7
BOB     | $7
bob     | (blank)
(blank) | $99

When to use: a month-end export where one person is " Ana ", ANA and ana and amounts are text like $10. One paste cleans, dedupes and totals hundreds of rows instead of hand-fixing or rebuilding a pivot, and updates itself.

Error checks
- #SPILL!: clear below/right of D2.
- Total 0: an amount is unreadable text (other symbol, stray letters); fix that cell.
- Rows missing: extend both ranges; keep header out.
- Name twice: a non-breaking space survives TRIM; Find & Replace it with a space.
- Blank names drop; blank amounts count 0.
- Semicolon locale: commas become semicolons.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
