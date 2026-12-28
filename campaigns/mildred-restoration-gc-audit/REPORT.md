# Mildred lists audit: water & damage restoration, general contractors

Goal: check that each company actually does what its list says.

## Method

1. Fetched the homepage of every company with a website (11,325 domains), retried
   failures with `www.`, and rendered 1,430 blank or erroring pages in a headless
   browser. One request per site, honest user-agent, no bot-check bypassing.
2. Page classifiers (`scripts/classify_mild.py`):
   * **Restoration:** water damage, mitigation, fire/smoke, mold, sewage, IICRC and
     franchise names. Before scoring it strips other kinds of "restoration" (concrete,
     masonry, historic, auto, furniture, floor, stone and others). Roofers who call
     themselves "Roofing & Restoration" without any water, fire or mold work are excluded.
   * **General contractors:** general contracting, construction company, builders,
     design-build, construction management, remodeling and renovation. Specialty trades,
     architects and engineers, real estate, suppliers, consultants and staffing are excluded.
3. Apollo fallback (`scripts/apollo_mild.py`) for unreadable sites and rows with no
   website: company name, keywords, description and industry codes.
4. Hand review:
   * The 713 unclear general-contractor sites, where the site mentions general
     contracting next to a specialty trade, were all read by four reviewers working in
     parallel, then spot-checked.
   * The last 57 were read by hand.
   * All 303 restoration exclusions were read; 21 restoration companies were put back.
   * Decisions are in `scripts/manual.json`.

## Result

| | Restoration (4,530) | General contractors (7,351) |
|---|---|---|
| VERIFIED | 2,647 | 5,351 |
| UNVERIFIED (unreadable site or no website, Apollo says yes) | 1,068 | 1,215 |
| HOLD (dead domain, parked or weak evidence) | 512 | 429 |
| EXCLUDE (wrong industry) | 303 | 356 |

## Accuracy

* Blind samples of 48 per list, read before the rules were final: restoration 41/48, GC 34/48.
  Most GC misses were real GCs with generic wording, which the review step then caught.
* Fresh random samples of 30 VERIFIED rows each, after the final build: restoration 29/30
  (the miss was a contents-restoration company), GC 30/30.
* Heavy civil general contractors (roads, bridges, water plants) count as GCs.

Lead data is not committed.
