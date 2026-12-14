# Free data batch (2026-12-13)

This report covers seven free sources added for the ideas in `docs/daily_ideas/`. The
coverage and match statistics use list, filing or vote dates from 2010 to 2019. After 2019
only row counts are given, and no returns were computed. The total new data on disk is about
6.2 GB.

| Source | Status | Rows | Disk (raw + clean) |
|---|---|---|---|
| Form ADV | done | 1,009,832 ADV filings, 47,072 advisers | 1.4 GB + 30 MB |
| Reg SHO threshold lists | Nasdaq done; NYSE group partial | 122,154 | 14 MB + 0.6 MB |
| PatentsView CPC and citations | done | 56.8M CPC current, 145.9M citations | 3.0 GB + 1.7 GB |
| Congressional votes and committees | done | 11.2M individual votes | 63 MB + 7 MB |
| BEA input-output | done | 268,601 industry links | 36 MB + 4 MB |
| FINRA margin statistics | done | 920 monthly values | < 0.1 MB |
| AAII sentiment, ICI flows | skipped | - | - |
| Merger terms (LLM) | done for the 8-Ks on disk | 854 filings, 907 security rows | 1 MB |

## Form ADV (`veyra.sec.adv`)

**Sources:**

- The SEC Form ADV bulk data sets for 2000-10-19 to 2024-12-31 (three zips).
- The monthly registered-adviser rosters from 2025-12 to 2026-12. There are 13 of them;
  the SEC page lists none for 2025-01 to 2025-11.

**Outputs** are in `data/clean/sec/adv/`:

- `adv_filings` (one row per filing, with its type);
- `adv_ciks`;
- `adv_13f_map` (13F filer CIK to CRD);
- `filer_class_13f` (each 13F filing with the adviser's latest ADV known by then).

**Classes** (rules in the module docstring):

| Type | 13F filings, 2013-2019 |
|---|---|
| hedge_fund | 23,408 |
| private_fund | 8,427 |
| mutual_fund | 9,575 |
| other | 62,688 |
| unmatched or unclassified | 67,718 |

Spot checks came out right:

- **Hedge fund:** Bridgewater, Renaissance, Citadel, Millennium, Two Sigma, AQR, Elliott,
  Pershing Square, Baupost, Viking, Tiger, Lone Pine and Appaloosa.
- **Mutual fund:** Vanguard, Dimensional, Capital Research and Wellington.

**Matching.** 18,305 13F filers in total:

- matched by CIK: 4,818;
- matched by normalised name: 6,439, after a check that 13F value is at most 3 times RAUM;
- unmatched: 7,048;
- matched overall: 61.5%.

15 filers matched to a different CRD by CIK than by name. 27 CIKs map to more than one CRD.

**Match rates for 13F filings, 2004-2019:**

- by count: 60-67% each year (2013: 60.1%; 2019: 64.7%);
- classified: 58-65%;
- by 13F value (XML era, 2013-2019): 42-48%.

The unmatched value is mostly parent holding companies (BlackRock Inc., FMR LLC, State
Street), banks, insurers and foreign institutions (for example Norges). Most of these file
13F under a parent that has no ADV of its own.

**Point in time.** A filing is `known` the session after it was filed. A roster is `known`
after its HTTP Last-Modified date.

**Caveats:**

- The 2000-2011 forms have no hedge-fund question: 7.B is answered 'N' throughout. In
  2005-2010 only 42 filings are classed as hedge funds; the rest fall under `private_fund`.
- Name matching uses later adviser names, a mild hindsight.
- An ADV older than two years is flagged `adv_stale`.

## Reg SHO threshold lists (`veyra.finra.threshold`)

**Nasdaq** (nasdaqtrader.com): complete.

- 4,262 daily files from 2010-01-04 to 2026-12-11.
- 121,634 rows; 57,470 of them after 2019.
- The 2010-2014 files also carry OTC names (market categories U and u), which do not map.
- Exchange-listed rows map 96-100% (categories G, S and Q).

Nasdaq rows by year, 2010-2019:

| Year | Rows | Mapped | Rows with a 13-day run |
|---|---|---|---|
| 2010 | 7,390 | 41% | 28% |
| 2012 | 6,301 | 51% | 29% |
| 2014 | 8,130 | 55% | 33% |
| 2015 | 4,759 | 100% | 29% |
| 2017 | 5,915 | 99.5% | 34% |
| 2019 | 4,033 | 100% | 27% |

In 2010-2019, 837 of 2.52M universe member-days (0.03%) were on a Nasdaq list, covering 43
distinct universe securities.

**NYSE, NYSE American and NYSE Arca** (nyse.com): partial and deferred.

- The nyse.com Cloudflare front answered HTTP 429 after about 50 requests, with Retry-After
  waits of up to 52 minutes, even at 0.4 requests a second.
- Only 49 NYSE files and 3 each of American and Arca were fetched, 193 + 4 + 323 rows.
- About 12,700 files remain. At the throttled rate that is many hours. The download is
  incremental: run `uv run veyra shorts threshold` again to resume.
- The universe is mostly NYSE- and Nasdaq-listed, so a fuller result needs the NYSE list.

**Point in time.** A list dated D is `known` on the session after D. It is generated at 23:00
ET (Nasdaq) or 21:05 ET (NYSE).

## PatentsView classes and citations (`veyra.alt.patent_classes`)

The tables come from the same Zenodo PatentsView release as `veyra.alt.patents` (data to
2024-12-31, CC BY 4.0). The zips are kept compressed: 3.0 GB of new raw data. Clean tables are
in `data/clean/alt/patents/`:

| Table | Rows |
|---|---|
| `cpc_current` | 56,755,723 |
| `cpc_at_issue` | 23,166,175 |
| `cpc_titles` | 269,285 |
| `wipo_fields` | 13,275,614 |
| `us_citations` | 145,878,465 |
| `firm_cpc` | 17,729,779 |
| `firm_citation_links` | 1,643,729 (929,310 with the citing patent granted 2010-2019) |

**Coverage of mapped firm patents granted 2010-2019** (810,244 patents):

- with current CPC: 96.2%;
- with CPC at issue: 56.6% (CPC was printed only from 2013);
- citing at least one US patent: 93.5%.

10.6% of firm links are self-citations, flagged `self_cite`.

**Point in time.** A citation is `known` when the citing patent is granted. Current CPC
includes later reclassification.

## Congressional votes and committees (`veyra.alt.congress_votes`)

**Sources:**

- Voteview: members, roll calls and individual votes for the 101st to 119th Congress.
- unitedstates/congress-legislators on GitHub: legislators, terms and committees.
- Committee membership snapshots rebuilt from that repository's git history. There are 203
  snapshots from 2012-11-09 to 2026-12-01.

theunitedstates.io returned 403, so the files come from GitHub raw and gh-pages.

**Rows:**

| Table | Rows |
|---|---|
| vv_members | 51,066 |
| vv_rollcalls | 35,721 |
| vv_votes | 11,167,011 |
| legislators | 12,771 |
| legislator_terms | 45,538 |
| committees | 559 |
| committee_membership | 718,533 |
| committee_spells | 25,005 |
| congress_member_link | 561 |

All 72,128 congressional trades link to a bioguide ID. Three House filer names are unmatched;
no trades depend on them.

**Point in time.** Roll calls are `known` the session after the vote. Committee membership is
dated by the commit that recorded it, so it may lag the actual assignment.

**Caveats:**

- DW-NOMINATE scores use hindsight (estimated over whole careers).
- There are no committee assignments before 2012-11. Stewart's 1993-2018 data is `.xls`
  only, and there is no reader for it without a new dependency, so it was skipped.
- This data is for private research only, like the trades.

## BEA input-output (`veyra.alt.bea_io`)

The source is BEA's AllTablesIO and AllTablesSUP zips (Last-Modified 2024-09-26). Outputs:

- `io_use` and `io_make`:
  - summary level, 1997-2023 (76 commodities by 91 columns);
  - detail level, 2007, 2012 and 2017.
- `naics_concordance`: 406 detail rows; 16 have no NAICS prefix.
- `io_links`: 268,601 rows with supplier and customer shares.

Summary 2015 supplier shares sum to 1 per customer.

**Caveats:**

- This is the current vintage, so older years include later revisions.
- `known_est` is estimated:
  - summary tables: January of year+2;
  - detail 2007: 2014-01-31;
  - detail 2012: 2018-12-31;
  - detail 2017: 2023-10-31.

## FINRA margin statistics (`veyra.macro.margin`)

The table is `data/clean/macro/finra_margin.parquet`, in the vintages layout. It is added to
`veyra macro`.

| Series | Months | Coverage |
|---|---|---|
| FINRA_MARGIN_DEBIT | 359 | 1997-01 to 2026-11 |
| FINRA_FREE_CREDIT_CASH | 359 | 1997-01 to 2026-11 |
| FINRA_FREE_CREDIT_MARGIN | 202 | 2010-02 on |

`known` is an estimated release date: the 21st of the following month, or before 2011 the
start of the second following month. Only the current file exists, so revisions are not
tracked.

**Skipped:**

- AAII sentiment: HTTP 403, and the data needs a membership.
- ICI weekly flows: the Akamai front returns 403, even for robots.txt.

## Merger terms via LLM (`veyra.sec.merger_terms`)

**Candidates.**

- 71,736 item 1.01 8-Ks are in `events.parquet`. 12,790 of them have text on disk, from the
  intraday and overnight 8-K fetchers (universe securities, 2012-2021).
- 854 of those name a merger agreement and per-share terms.
- Only public SEC text is used: the 8-K item 1.01 section and its EX-99 press release. No
  Benzinga text is used.

**Model and cost.**

- Model: `openai/gpt-4.1-mini` on OpenRouter, JSON mode, temperature 0.
- The 50-filing sample cost $0.062, which projects to $1.06 for all 854.
- Total spend was **$1.13** by OpenRouter's reported cost. The key's usage rose by $1.08.
  The budget was $30.

**Results.**

- By year: 74-143 filings per year in 2012-2019; 7 in 2020 and 9 in 2021.
- In 2012-2019, 833 of 838 filings are flagged as merger agreements.
- Filer role: acquirer 493, target 318, other 16, merger of equals 6.
- Consideration: cash 358, mixed 300, stock 138, other 7, not given 30.

Share of the 833 filings with each field filled:

| Field | Filled |
|---|---|
| cash_per_share | 65% |
| termination_fee | 70% |
| price_per_share | 46% |
| exchange_ratio | 40% |
| deal_value | 38% |
| reverse_termination_fee | 32% |
| expected_close | 32% |
| premium | 10% (rarely in item 1.01) |

**Caveats:**

- The values are not checked one by one. One sample error: Denbury/Penn Virginia's
  price_per_share is the deal value.
- Many "acquirer" rows are acquisitions of private companies.
- To widen coverage, fetch the remaining item 1.01 8-Ks with the existing fetcher. That is
  about 59,000 filings and an estimated 4,000 more candidates, roughly $5 more to extract.
