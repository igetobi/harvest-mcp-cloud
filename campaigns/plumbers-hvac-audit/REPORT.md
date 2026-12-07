# Plumbers and HVAC master list: audit

7 Dec 2026. Source: `MAIN MASTER PLUMBERS + HVAC LIST (x- Tobi)`, an Apollo
accounts export of 17,300 companies.

The brief was to remove companies that are not plumbers or HVAC contractors, or
that have nothing in common with either trade.

## Result

| Audit | Companies | Share |
|---|---|---|
| **Keep** | 14,780 | 85.4% |
| **Review** (needs a human call) | 1,590 | 9.2% |
| **Remove** | 930 | 5.4% |

Kept companies, by trade: Plumbing + HVAC 7,808, HVAC only 5,190, Plumbing only
1,502, Mechanical contractors 279.

### What was removed (930)

| What they are | Companies |
|---|---|
| Suppliers, distributors, manufacturers, manufacturers' reps | 328 |
| Different business - only a stray trade keyword (waterproofing, restoration, foundation repair, paving, electrical) | 232 |
| Engineering and consulting firms (they design, they do not install) | 180 |
| Apollo coded it as a trade, but nothing else does and the name says another trade | 73 |
| Name states a different trade (roofing, cleaning, pest, landscaping, pool) | 68 |
| No plumbing or HVAC signal anywhere | 49 |

### What is in Review (1,590)

| Why it is undecided | Companies |
|---|---|
| Trade evidence, but the name suggests another business (fuel dealers, cleaning, general contractors) | 670 |
| Trade appears only in the description, no industry code | 533 |
| Name or code hints at the trade, nothing confirms it | 122 |
| Trade appears only in keywords | 79 |
| Refrigeration-only (food-service and industrial refrigeration) | 67 |
| "Mechanical" in the name with nothing confirming plumbing or HVAC | 62 |
| Reads like a supplier but says it provides HVAC or plumbing service | 49 |
| Weak trade word in the name, description reads like a retailer | 8 |

## How each company was classified

Apollo's own labels are unreliable on this list, so signals are weighted by how
trustworthy they proved to be:

1. **Company name**, strongest: plumbing, HVAC, heating, air conditioning,
   furnace, boiler, sewer, drain. Weak words such as "air", "comfort",
   "climate", "pipe" need a second signal.
2. **Industry codes**: NAICS 238220 and SIC 1711 are plumbing, heating and air
   conditioning contractors. A code alone is not enough, because Apollo applies
   it loosely.
3. **Description**: whether it describes a service provider rather than a
   manufacturer, distributor, engineering firm or retailer.
4. **Keywords**, weakest. A single stray term is noise (waterproofing firms
   list "sump pumps"); four or more distinct trade terms is real evidence.

The Keywords field is the main trap. Taken at face value, 100 percent of the
list "confirms" a trade, which is why the first version of the test was useless.

## Validation against real websites

Rules written from the data alone are only a hypothesis. To test it, 50
companies were drawn across all buckets and their websites read by checkers who
were given only the URL, with no label, so they could not be anchored.

34 of the 50 sites could be read. The other 16 returned bot-check pages, 503s,
403s or DNS failures, which is itself worth knowing: about a third of these
companies cannot be verified by an automated fetch.

First-pass accuracy on the 34 readable sites:

| Bucket | Readable | Site agrees | Accuracy |
|---|---|---|---|
| Keep | 15 | 13 | **87%** |
| Remove | 14 | 12 | **86%** |
| Review | 5 | 3 are trade, 2 are not | a genuine coin flip |

Four errors, all fixed by rule:

| Company | First pass | Site says | Cause |
|---|---|---|---|
| Yoor Air | Keep | Air-filter retailer | "Air" in the name plus an HVAC description; plastics industry code |
| D & M Refrigeration | Keep | Food-service equipment dealer | Refrigeration-only is not plumbing or HVAC contracting |
| Bear Mountain Mechanical | Remove | Commercial HVAC contractor | Description lists "manufacturer representatives" as clients |
| Barrett Airworks Service | Remove | Plumbing + HVAC | No data in the record; "Airworks" missed the word match |

After the fixes all four land in Review, and no other sample row changed.
Overall 120 companies moved, every one of them toward Review.

**Caveats on that accuracy figure.** The sample is small: 15 and 14 readable
sites give a wide margin of error, roughly plus or minus 12 points. The rules
were then tuned on these same 50 sites, so the post-fix figure is not an
honest estimate and should not be quoted. A fresh holdout sample would be needed
to measure it.

## Second pass: reading the websites of the 1,590 Review companies

The first pass could not call 1,590 companies from name, codes and text alone.
For these I fetched each company's own homepage (one request per site, honest
user-agent, TLS verified, nothing circumvented) and classified what the page says
it does: title, description, headings, navigation and body text, weighted in that
order, plus a service-versus-product check so manufacturers, retailers, schools,
coaches and well drillers are not mistaken for contractors.

| Result | Companies | What it means |
|---|---|---|
| KEEP | 718 | Plumbing or HVAC is the main trade (629 sites), or a multi-trade contractor that also does electrical, general construction, facilities or fuel-plus-HVAC (89 sites) |
| REMOVE | 352 | Not a trade business (retail, manufacturer, school, cleaning, event, parked domains) or only a passing mention |
| ADJACENT | 106 | Plumbing/HVAC is listed beside a different main trade (duct cleaning, roofing, appliance repair, supplier). Not kept, not removed: your call |
| UNRESOLVED | 414 | Site unreadable (dead domain, script-only page, 403 bot block). I did not guess |

Combined with the first pass: **FINAL KEEP 15,498** (14,780 + 718) and
**FINAL REMOVED 1,282** (930 + 352). 106 adjacent and 414 unresolved sit outside both.

**Accuracy.** I read 48 sites blind (verdicts hidden), tuned the classifier on the
misses, then drew a fresh sample of 44 sites the rules had never seen. On the 41 where I could
judge the answer, the final mapping agreed with my own reading on 37 (90%). With
only 41 sites the margin is roughly plus or minus 9 points. The one confident
error in the keep bucket was a coatings supplier for HVAC contractors; one training school
and one renovation firm were the other misses. The ALSO OFFERS bucket is the weak
spot, which is why only the multi-trade subset is kept automatically.

Unreadable sites (27% of the Review list) are the real gap. They need a different
route (Google Maps / business listing lookup or a manual check), not a looser rule.

Scripts: `review/scripts/` (`fetch.py`, `retry.py`, `classify_page.py`, `build_resolved.py`).

## Third pass: reading the website of every company on the "new" list

After de-duplicating FINAL KEEP against the Drive sheets and Instantly, 13,266
rows (13,259 domains) were left to enrich. Every domain was fetched
(`full-check/`, same fetcher and classifier as the second pass, plus a new
water-treatment category after Culligan of Charlotte slipped through).

| Result | Rows | Meaning |
|---|---|---|
| VERIFIED | 9,512 | Website says plumbing/HVAC is the main trade, or a multi-trade contractor |
| UNVERIFIED | 3,374 | Site dead, blocked, blank or a placeholder. Kept on first-pass evidence, not confirmed |
| ADJACENT | 278 | Refrigeration, kitchen equipment, duct cleaning, fire protection, sheet metal, controls, industrial piping, electrical-first |
| REMOVE | 102 | Not a trade business: water treatment, suppliers/manufacturers/reps, schools, expired or spam domains, appliance repair |

**What went wrong first, and the fix.** The classifier labelled 749 sites "not a
trade". Reading them showed most were real HVAC or plumbing companies with thin
sites (placeholder, suspended, blank or minimal pages) where it simply found no
words, and its product-seller rule had flagged real contractors (for example a
plumber whose site had a "Pay my bill" button). Only sites with positive evidence of a different
business now count as removals, and all 116 ambiguous ones were read by hand.
Thin pages are UNVERIFIED, not removed.

**Accuracy.** A random 60 of the 9,481 classifier-confirmed sites were read: 57 were
clearly plumbing/HVAC, 2 were borderline (septic/sewer, cooling towers) and 1
was an electrical-first contractor. That is roughly 95% (wide margin with n=60).
Applying the same thin-page rule to the 352 Review-pass removals moves 191 to
inconclusive; the ones inspected looked non-trade.

Scripts: `full-check/` (`decide.py`, `build_final.py`, `retry_full.py`).

## Known limits

- Only 50 of 17,300 websites were read. The rest rest on name, codes and text.
- Commercial versus residential was not assessed. This list is heavily
  commercial mechanical contracting, which matters for the residential offer
  but was outside this brief.
- 14 rows share a website with another row; flagged in the `Duplicate domain`
  column rather than removed.
- Companies with a blank description and blank keywords can only be judged by
  name and code.

## Files

| File | Contents |
|---|---|
| `audit/scripts/` | The classifier. Run `build_outputs.py` from this folder with the export at `audit/data/master.csv` |
| `validation_sample.csv` | The 50 sites, my first-pass label and what the website actually showed |

The lead data itself is not committed.
