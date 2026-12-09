# Roofing list audit (Apollo export, 15,954 companies)

Goal: keep only companies that do roofing, either as their main trade or as a
listed service.

## Method

1. **Read every website.** All 15,924 domains were fetched (one request per site,
   honest user-agent, TLS verified, no bot-check bypassing). Failures were
   retried with `www.`, and 1,797 blank, garbled or erroring pages were opened
   in a headless browser.
2. **Page classifier** (`scripts/classify_roof.py`). Roofing words in the title,
   description, headings and menu are weighted above body text. Phrases like
   "under one roof" and HVAC "rooftop units" are stripped first. Suppliers,
   manufacturers, reps, consultants, software/marketing, roof-cleaning-only
   firms and hijacked or parked domains are excluded.
3. **Apollo fallback** (`scripts/apollo_signals.py`). For unreadable sites, the
   company name, NAICS 238160, SIC 1761, description and keywords decide whether
   the row is kept as *unverified*.
4. **Hand review.** All 159 companies with "roofing" in the name that the
   website check rejected were read by hand. 17 roofing contractors were put back
   (`scripts/manual.json`).

## Result

| File | Rows | Meaning |
|---|---|---|
| ROOFING_verified | 10,063 | Website shows roofing as main trade or a listed service |
| ROOFING_unverified_site_unreadable | 1,986 | Site unreadable; Apollo strongly says roofing (1,708 have "roof" in the name) |
| HOLD_dead_or_no_evidence | 2,575 | 1,725 domains don't resolve, 419 parked/hijacked/for sale, 431 unreadable with weak evidence |
| EXCLUDE_not_roofing | 1,330 | Suppliers/manufacturers, consultants, other trades, 190 non-US websites (mostly UK, Canada, Australia) |

## Accuracy

* First blind sample of 48 sites: 37/48 (77%) before fixes. Rules were then
  tuned on it, so that figure is retired.
* Fresh blind sample of 48: 41/48 (85%) as run. Of the 7 disagreements, 2 were my
  own misreads, and 3 more led to small rule fixes (manufacturer cues, storm-damage
  wording), so after those fixes 45/48 (94%) agree on that sample. The fixes used it,
  so treat this as optimistic.
* Rows whose company name has "roof" (about 7,900 of the verified rows): spot checks
  were almost all correct.
* Verified rows *without* "roof" in the name (2,149): two spot checks of 30
  found 4–6 wrong each (manufacturers, metal-panel sellers, inspectors). Expect
  roughly 85% precision in that segment, about 300 errors.
* Overall verified precision is estimated at about 94%.

Lead data is not committed.
