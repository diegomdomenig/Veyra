# Relationship alphas: named competitors (`comp`)

Area owner: researcher `comp`. Module `src/veyra/research/alphas/rx/comp.py`, builder `src/veyra/research/alphas/rx/_comp_build.py`, cache `data/research/rx_comp/`. All results are in-sample (2012-01-03..2019-12-31). Nothing after 2019 was screened or evaluated.

## 1. The relationship: a point-in-time competitor graph from 10-K text

**Source.** Item 1 (business) and Item 1A (risk factors) of every 10-K in the local `filing_text` sections (`data/clean/sec/text/sections`, 2004 onwards), filed by a CIK of our securities. An edge is known from the filing's `known` session: the EDGAR acceptance, used the same day if it is before 15:30 New York time, else the next session. The filer is mapped to its security through the validated CIK history (`links.customers.supplier_ids`).

**Name matching** (`_comp_build.Matcher`):
- **Runs.** Every run of capitalised words in a sentence is a candidate. Lowercase connectors are allowed inside a run ("Bank of America", "Bed Bath & Beyond"), and so are hyphens, dots and `&` ("AT&T", "Hewlett-Packard", "Amazon.com").
- **Longest match.** Each run is normalised like the security master (`ciks.words`: legal forms, share classes and punctuation dropped). It is then matched, longest first, against an alias dictionary built from every name our ever-member securities carried: EDGAR current and former names, Massive names and universe names.
- **Aliases** come in three kinds:
  - `full`: the whole name;
  - `short`: the name with trailing generic words dropped (Cisco Systems → Cisco; Wal-Mart Stores → Wal Mart; Hewlett Packard Enterprise → Hewlett Packard, which loses to HP's own full name);
  - initials that are also the company's ticker (IBM, AMD, UPS), plus eight hand-added ones: HP, GE, 3M, GM, Exxon, ExxonMobil, P&G and J&J.
- **Common-word filters.** These are data-driven, from a sample of 3,200 10-Ks:
  - a one-word alias is dropped if its lowercase form appears in more than 1% of filings (target, gap, express, discovery, post);
  - it is also dropped if its capitalised form appears in more than 15% of filings (Texas, American, United);
  - aliases of three letters or fewer must appear in capitals and in fewer than 3% of filings (this drops API and CA);
  - a hand list removes US states, places, months, weekdays and common surnames (Smith, Harris, Cooper);
  - a `POST_BAN` list was added after reading the most frequent matches: S&P, Moody's, NYSE, "Bank of", "Advisory Board", "Public Service", Delta, "Palo Alto" and similar;
  - per-filing conflicts are handled too: AMD is skipped in a filing that mentions "macular degeneration".
- **Point-in-time identities and ticker reuse.** An alias resolves only to securities listed on the filing's known date. If two companies share the alias at the same level, the mention is ambiguous and skipped.
- **Self-mentions** are dropped, along with mentions of the filer's other share lines and predecessor CIKs (`links.common.company_pairs`). A named company with several share lines gets an edge to each, with the weight split between them.
- **Subsidiaries and brands** (Frito-Lay, Wind River, "Trane (Ingersoll Rand)") count only when the parent's name appears in the text, which it often does in parentheses.

**Context.** Each mention is tagged with one of four contexts:
- `sent`: the sentence contains compet* or rival;
- `list`: the bullet lines that follow such a sentence ending in ":" or "include";
- `block`: under a "Competition"/"Competitors" heading of Item 1;
- `other`: anywhere else.

**Graphs.** All graphs are laid on the panel as weekly snapshots (`_comp_build.snapshots`). Each source's latest 10-K known on or before the snapshot date is used, and an edge is dropped 450 days after its filing. A snapshot is used from its own date on, so it holds nothing that was not yet known.
- `comp`: i → j when i's latest 10-K names j in a competition context. The weight is the number of such sentences.
- `comp_T`: the reverse (the firms that name i).
- `comp_sym`: the union of both directions.
- `comp_mut`: both firms name each other.
- `comp_xsic` / `comp_samesic`: competitor pairs in a different or the same 2-digit SIC.
- `comp_and_tnic` / `comp_not_tnic`: competitor pairs inside or outside TNIC-3.
- `any`: any universe firm named anywhere in Item 1/1A (the contrast).
- `other_mentions`: named, but never in a competition context.

### Coverage

**Precision.** I spot-checked 80 random competitor-context edges, each with the sentence that produced it (`data/research/rx_comp/spotcheck.parquet`). 73 are right: a named rival or a rival's division. 6 are wrong:
- Boeing named as a customer;
- Tiffany as a customer;
- SunEdison as a sponsor;
- "Delta Downs" racetrack matched to Delta Air Lines;
- "AOS" operating system matched to A.O. Smith;
- "SMG" venue manager matched to Scotts.

1 is ambiguous (Apple Pay). That puts precision at about 91%. Delta, AOS and SMG were then banned. Customers named next to the word "competitive" are the main remaining error.

**Recall.** This is not measured. Private and foreign rivals (Samsung, Siemens, SAP, Roche, ADRs outside the universe) cannot match by design. Pharma and tech name the most competitors; utilities, banks and REIT-like firms name few.

**Counts per filing year (universe filers).** Edges are distinct filer → named-security pairs, after `POST_BAN`.

| filing year | filers naming any universe firm | filers naming a competitor | competitor edges | distinct named firms | any-mention edges |
|---|---|---|---|---|---|
| 2004 | 1180 | 657 | 2762 | 770 | 8600 |
| 2005 | 1279 | 751 | 3305 | 852 | 9826 |
| 2006 | 1345 | 790 | 3485 | 892 | 10266 |
| 2007 | 1387 | 795 | 3779 | 938 | 10814 |
| 2008 | 1382 | 804 | 3751 | 925 | 10767 |
| 2009 | 1337 | 793 | 3565 | 922 | 10489 |
| 2010 | 1356 | 787 | 3499 | 918 | 10108 |
| 2011 | 1351 | 786 | 3564 | 937 | 10227 |
| 2012 | 1359 | 778 | 3635 | 948 | 10454 |
| 2013 | 1363 | 790 | 3760 | 959 | 10520 |
| 2014 | 1377 | 798 | 3791 | 965 | 10713 |
| 2015 | 1393 | 825 | 3901 | 1009 | 10733 |
| 2016 | 1391 | 826 | 3886 | 998 | 10711 |
| 2017 | 1369 | 792 | 3728 | 942 | 10227 |
| 2018 | 1357 | 777 | 3688 | 936 | 10271 |
| 2019 | 1351 | 769 | 3537 | 914 | 9710 |

**Average graph size on in-sample sessions** (universe members only):

| graph | names with ≥ 1 peer per day | mean degree | edges per day |
|---|---|---|---|
| comp (i names j) | 433 | 4.1 | 1,791 |
| comp_T (named by) | 535 | 3.3 | 1,791 |
| comp_sym | 683 | 4.6 | 3,211 |
| comp_mut | 205 | 1.8 | 371 |
| comp_xsic | 299 | 2.6 | 797 |
| comp_samesic | 341 | 2.9 | 994 |
| comp_and_tnic | 322 | 2.6 | 854 |
| comp_not_tnic | 343 | 2.7 | 937 |
| any mention | 789 | 6.2 | 4,974 |
| other_mentions | 744 | 4.3 | 3,253 |
| sic, top-10 (`from_links`) | 933 | 9.1 | 8,512 |
| tnic3, top-10 | 813 | 7.6 | 6,222 |

About 55% of universe filers name at least one universe competitor in a given year, and the count is stable over 2004–2019 (650–830 filers a year, about 3,700 edges a year). About 55% of competitor edges are same-SIC2 (45% cross-industry), and about half lie outside TNIC-3. Named competitors are a different graph from the industry graphs.

## 2. Everything screened

Returns are market-residual log returns: `lr − β·log(1+mkt)`, with a 252-session β. Signs are as traded. "revert" signals are own-minus-peer spreads, negated. "propagate" signals are peer aggregates. `ric`/`rt` is the IC after removing the six controls (own 1/5/21-day reversal, 12-1 momentum, industry 1-month and 12-month momentum).

The `sic_all` rows use every same-SIC peer, as a contrast. Every row is also logged in `data/research/screens.parquet` (area = comp).

| graph | bet | expression | params | cov | ic1 | t1 | ric1 | rt1 | ic5 | t5 | ric5 | rt5 | ic21 | t21 | ric21 | rt21 | corr rev1 | corr rev5 | autocorr |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| any | propagate | peer_mom_res | w=1 | 789 | 0.0042 | 3.7 | 0.0046 | 4.6 | 0.0019 | 0.8 | 0.0026 | 1.2 | 0.0009 | 0.2 | 0.0015 | 0.3 | -0.11 | -0.05 | -0.01 |
| any | propagate | peer_mom_res | w=10 | 789 | 0.0005 | 0.4 | 0.0008 | 0.9 | -0.0010 | -0.4 | -0.0001 | -0.0 | -0.0004 | -0.1 | 0.0010 | 0.2 | -0.04 | -0.08 | 0.87 |
| any | propagate | peer_mom_res | w=126 | 789 | 0.0033 | 2.7 | 0.0024 | 2.3 | 0.0049 | 1.7 | 0.0041 | 1.8 | 0.0106 | 1.8 | 0.0106 | 2.1 | -0.01 | -0.03 | 0.99 |
| any | propagate | peer_mom_res | w=21 | 789 | 0.0009 | 0.8 | 0.0015 | 1.5 | -0.0016 | -0.6 | -0.0002 | -0.1 | 0.0020 | 0.4 | 0.0026 | 0.6 | -0.02 | -0.05 | 0.94 |
| any | propagate | peer_mom_res | w=252,skip21 | 789 | 0.0053 | 4.0 | 0.0035 | 3.3 | 0.0079 | 2.7 | 0.0056 | 2.5 | 0.0141 | 2.3 | 0.0119 | 2.4 | -0.01 | -0.01 | 0.99 |
| any | propagate | peer_mom_res | w=5 | 789 | 0.0008 | 0.7 | 0.0014 | 1.4 | -0.0017 | -0.7 | -0.0002 | -0.1 | -0.0001 | -0.0 | 0.0013 | 0.3 | -0.05 | -0.12 | 0.76 |
| comp | propagate | peer_bad_only | w=1 | 433 | 0.0051 | 3.4 | 0.0064 | 4.9 | 0.0010 | 0.3 | 0.0024 | 0.8 | 0.0014 | 0.2 | 0.0025 | 0.4 | -0.14 | -0.06 | 0.08 |
| comp | propagate | peer_bad_only | w=21 | 433 | 0.0020 | 1.4 | 0.0028 | 2.1 | -0.0003 | -0.1 | 0.0015 | 0.5 | 0.0051 | 0.8 | 0.0064 | 1.0 | -0.03 | -0.07 | 0.92 |
| comp | propagate | peer_bad_only | w=5 | 433 | 0.0004 | 0.3 | 0.0012 | 0.9 | -0.0045 | -1.4 | -0.0025 | -0.9 | 0.0000 | 0.0 | 0.0020 | 0.3 | -0.06 | -0.14 | 0.73 |
| comp | propagate | peer_earn_ret | w=1 | 433 | -0.0010 | -0.5 | -0.0015 | -0.8 | -0.0022 | -0.5 | 0.0003 | 0.1 | -0.0029 | -0.3 | -0.0010 | -0.1 | -0.03 | -0.01 | -0.00 |
| comp | propagate | peer_earn_ret | w=10 | 433 | 0.0011 | 0.8 | 0.0017 | 1.2 | -0.0004 | -0.1 | 0.0038 | 1.2 | 0.0012 | 0.2 | 0.0024 | 0.4 | -0.01 | -0.02 | 0.86 |
| comp | propagate | peer_earn_ret | w=21 | 433 | 0.0018 | 1.5 | 0.0025 | 2.1 | 0.0016 | 0.6 | 0.0030 | 1.1 | 0.0047 | 0.8 | 0.0038 | 0.7 | -0.01 | -0.02 | 0.93 |
| comp | propagate | peer_earn_ret | w=5 | 433 | -0.0001 | -0.0 | -0.0004 | -0.3 | -0.0026 | -0.7 | 0.0011 | 0.3 | -0.0031 | -0.4 | -0.0015 | -0.2 | -0.01 | -0.03 | 0.76 |
| comp | propagate | peer_earn_ret_own_quiet | w=10 | 362 | 0.0017 | 1.1 | 0.0029 | 2.0 | -0.0020 | -0.6 | 0.0027 | 0.8 | 0.0002 | 0.0 | 0.0022 | 0.3 | -0.01 | -0.03 | 0.86 |
| comp | propagate | peer_good_only | w=1 | 433 | 0.0026 | 1.8 | 0.0041 | 3.1 | -0.0009 | -0.3 | 0.0004 | 0.1 | -0.0034 | -0.5 | -0.0014 | -0.2 | -0.13 | -0.06 | 0.06 |
| comp | propagate | peer_good_only | w=21 | 433 | -0.0007 | -0.5 | 0.0007 | 0.5 | -0.0037 | -1.1 | -0.0009 | -0.3 | -0.0026 | -0.4 | 0.0010 | 0.2 | -0.03 | -0.06 | 0.92 |
| comp | propagate | peer_good_only | w=5 | 433 | -0.0011 | -0.8 | 0.0003 | 0.2 | -0.0067 | -2.1 | -0.0045 | -1.6 | -0.0064 | -1.0 | -0.0033 | -0.6 | -0.06 | -0.14 | 0.72 |
| comp | propagate | peer_mom_ewm | hl=2 | 433 | 0.0011 | 0.7 | 0.0028 | 2.1 | -0.0048 | -1.4 | -0.0023 | -0.8 | -0.0029 | -0.5 | 0.0001 | 0.0 | -0.11 | -0.15 | 0.68 |
| comp | propagate | peer_mom_ewm | hl=5 | 433 | -0.0002 | -0.1 | 0.0012 | 0.9 | -0.0052 | -1.5 | -0.0024 | -0.8 | -0.0011 | -0.2 | 0.0019 | 0.3 | -0.08 | -0.14 | 0.85 |
| comp | propagate | peer_mom_raw | w=1 | 433 | 0.0049 | 3.1 | 0.0065 | 4.7 | 0.0005 | 0.1 | 0.0020 | 0.7 | -0.0012 | -0.2 | 0.0006 | 0.1 | -0.17 | -0.07 | -0.01 |
| comp | propagate | peer_mom_res | w=1 | 433 | 0.0049 | 3.2 | 0.0066 | 4.8 | 0.0008 | 0.2 | 0.0024 | 0.8 | -0.0010 | -0.2 | 0.0008 | 0.1 | -0.16 | -0.07 | -0.01 |
| comp | propagate | peer_mom_res | w=1,lag1 | 433 | -0.0018 | -1.2 | -0.0017 | -1.3 | -0.0029 | -0.9 | -0.0018 | -0.6 | -0.0027 | -0.4 | -0.0016 | -0.3 | -0.01 | -0.07 | -0.01 |
| comp | propagate | peer_mom_res | w=10 | 433 | -0.0007 | -0.5 | 0.0002 | 0.1 | -0.0042 | -1.3 | -0.0017 | -0.6 | -0.0028 | -0.4 | 0.0005 | 0.1 | -0.05 | -0.11 | 0.87 |
| comp | propagate | peer_mom_res | w=126 | 433 | 0.0045 | 2.8 | 0.0032 | 2.4 | 0.0050 | 1.4 | 0.0038 | 1.3 | 0.0135 | 1.9 | 0.0133 | 2.1 | -0.02 | -0.03 | 0.99 |
| comp | propagate | peer_mom_res | w=21 | 433 | 0.0007 | 0.4 | 0.0019 | 1.4 | -0.0030 | -0.9 | -0.0004 | -0.1 | 0.0021 | 0.3 | 0.0046 | 0.7 | -0.03 | -0.08 | 0.94 |
| comp | propagate | peer_mom_res | w=252,skip21 | 433 | 0.0070 | 4.0 | 0.0046 | 3.4 | 0.0108 | 2.8 | 0.0076 | 2.5 | 0.0177 | 2.2 | 0.0152 | 2.4 | -0.01 | -0.01 | 0.99 |
| comp | propagate | peer_mom_res | w=5 | 433 | 0.0000 | 0.0 | 0.0013 | 0.9 | -0.0061 | -1.8 | -0.0037 | -1.2 | -0.0029 | -0.4 | -0.0001 | -0.0 | -0.07 | -0.17 | 0.76 |
| comp | propagate | peer_mom_res_volscaled | w=1 | 433 | 0.0050 | 3.3 | 0.0066 | 4.9 | 0.0005 | 0.2 | 0.0022 | 0.7 | -0.0007 | -0.1 | 0.0011 | 0.2 | -0.16 | -0.07 | -0.01 |
| comp | propagate | peer_shock | w=1,2.5sd | 433 | -0.0015 | -0.8 | 0.0009 | 0.5 | -0.0014 | -0.3 | -0.0002 | -0.1 | -0.0011 | -0.1 | 0.0012 | 0.2 | -0.06 | -0.03 | 0.01 |
| comp | propagate | peer_shock | w=21,2.5sd | 433 | 0.0006 | 0.5 | 0.0011 | 0.9 | -0.0000 | -0.0 | 0.0008 | 0.3 | 0.0045 | 0.8 | 0.0042 | 0.7 | -0.01 | -0.03 | 0.94 |
| comp | propagate | peer_shock | w=5,2.5sd | 433 | -0.0001 | -0.1 | -0.0003 | -0.2 | -0.0008 | -0.3 | -0.0007 | -0.3 | 0.0000 | 0.0 | -0.0002 | -0.0 | -0.03 | -0.07 | 0.76 |
| comp+any | propagate | peer_mom_res | w=1 | 433 | 0.0052 | 3.3 | 0.0068 | 4.8 | 0.0013 | 0.4 | 0.0028 | 0.9 | -0.0006 | -0.1 | 0.0011 | 0.2 | -0.17 | -0.07 | -0.01 |
| comp_T | propagate | peer_mom_res | w=1 | 534 | 0.0012 | 0.8 | 0.0021 | 1.6 | 0.0014 | 0.4 | 0.0022 | 0.8 | 0.0000 | 0.0 | 0.0006 | 0.1 | -0.16 | -0.07 | -0.01 |
| comp_T | propagate | peer_mom_res | w=10 | 534 | 0.0007 | 0.4 | 0.0010 | 0.8 | -0.0001 | -0.0 | 0.0003 | 0.1 | -0.0006 | -0.1 | -0.0003 | -0.1 | -0.05 | -0.11 | 0.87 |
| comp_T | propagate | peer_mom_res | w=126 | 535 | 0.0038 | 2.4 | 0.0027 | 2.1 | 0.0072 | 2.0 | 0.0058 | 1.9 | 0.0134 | 1.8 | 0.0125 | 2.0 | -0.02 | -0.03 | 0.99 |
| comp_T | propagate | peer_mom_res | w=21 | 534 | -0.0009 | -0.6 | -0.0001 | -0.1 | -0.0016 | -0.5 | -0.0000 | -0.0 | 0.0004 | 0.1 | 0.0005 | 0.1 | -0.03 | -0.08 | 0.93 |
| comp_T | propagate | peer_mom_res | w=252,skip21 | 534 | 0.0056 | 3.4 | 0.0036 | 2.7 | 0.0091 | 2.5 | 0.0063 | 2.2 | 0.0142 | 1.9 | 0.0114 | 2.0 | -0.01 | -0.01 | 0.99 |
| comp_T | propagate | peer_mom_res | w=5 | 534 | 0.0002 | 0.2 | 0.0012 | 1.0 | -0.0012 | -0.4 | 0.0001 | 0.0 | -0.0006 | -0.1 | 0.0004 | 0.1 | -0.07 | -0.16 | 0.75 |
| comp_and_tnic | propagate | peer_mom_res | w=1 | 321 | 0.0044 | 2.7 | 0.0056 | 3.8 | 0.0011 | 0.3 | 0.0029 | 0.9 | -0.0005 | -0.1 | 0.0013 | 0.2 | -0.16 | -0.07 | -0.01 |
| comp_eq | propagate | peer_mom_res | w=1 | 433 | 0.0045 | 2.9 | 0.0061 | 4.4 | 0.0007 | 0.2 | 0.0020 | 0.7 | -0.0009 | -0.1 | 0.0008 | 0.1 | -0.16 | -0.07 | -0.01 |
| comp_leaders | propagate | peer_mom_res | w=1 | 387 | 0.0043 | 2.8 | 0.0055 | 3.9 | 0.0013 | 0.4 | 0.0026 | 0.8 | -0.0009 | -0.1 | 0.0006 | 0.1 | -0.14 | -0.06 | -0.01 |
| comp_mut | propagate | peer_minus_own | w=126 | 205 | -0.0012 | -0.6 | 0.0011 | 0.7 | 0.0022 | 0.5 | 0.0042 | 1.2 | 0.0062 | 0.7 | 0.0097 | 1.5 | 0.04 | 0.10 | 0.99 |
| comp_mut | propagate | peer_mom_raw | w=126 | 205 | 0.0061 | 3.1 | 0.0048 | 2.7 | 0.0110 | 2.5 | 0.0103 | 2.6 | 0.0173 | 1.9 | 0.0193 | 2.4 | -0.02 | -0.03 | 0.99 |
| comp_mut | propagate | peer_mom_res | w=1 | 204 | 0.0026 | 1.4 | 0.0030 | 1.8 | 0.0016 | 0.4 | 0.0030 | 0.8 | -0.0003 | -0.0 | 0.0017 | 0.2 | -0.12 | -0.05 | -0.01 |
| comp_mut | propagate | peer_mom_res | w=10 | 205 | 0.0021 | 1.1 | 0.0021 | 1.2 | 0.0022 | 0.5 | 0.0022 | 0.6 | 0.0028 | 0.3 | 0.0050 | 0.6 | -0.04 | -0.09 | 0.87 |
| comp_mut | propagate | peer_mom_res | w=126 | 205 | 0.0067 | 3.4 | 0.0050 | 2.8 | 0.0121 | 2.8 | 0.0104 | 2.7 | 0.0198 | 2.2 | 0.0201 | 2.5 | -0.01 | -0.03 | 0.99 |
| comp_mut | propagate | peer_mom_res | w=126,skip21 | 205 | 0.0060 | 3.1 | 0.0043 | 2.4 | 0.0103 | 2.4 | 0.0089 | 2.2 | 0.0167 | 1.9 | 0.0164 | 2.0 | -0.01 | -0.01 | 0.99 |
| comp_mut | propagate | peer_mom_res | w=21 | 205 | 0.0013 | 0.7 | 0.0024 | 1.4 | 0.0034 | 0.8 | 0.0050 | 1.4 | 0.0061 | 0.8 | 0.0100 | 1.3 | -0.03 | -0.06 | 0.93 |
| comp_mut | propagate | peer_mom_res | w=252 | 205 | 0.0062 | 3.1 | 0.0047 | 2.7 | 0.0100 | 2.3 | 0.0083 | 2.1 | 0.0164 | 1.7 | 0.0159 | 1.9 | -0.01 | -0.03 | 0.99 |
| comp_mut | propagate | peer_mom_res | w=252,skip21 | 205 | 0.0060 | 3.0 | 0.0042 | 2.4 | 0.0100 | 2.3 | 0.0074 | 1.9 | 0.0163 | 1.8 | 0.0139 | 1.7 | -0.01 | -0.01 | 0.99 |
| comp_mut | propagate | peer_mom_res | w=5 | 204 | 0.0000 | 0.0 | 0.0008 | 0.5 | 0.0002 | 0.1 | 0.0016 | 0.4 | 0.0014 | 0.2 | 0.0035 | 0.5 | -0.05 | -0.12 | 0.75 |
| comp_mut | propagate | peer_mom_res | w=63 | 205 | 0.0035 | 1.9 | 0.0022 | 1.3 | 0.0045 | 1.1 | 0.0038 | 1.0 | 0.0070 | 0.8 | 0.0080 | 1.0 | -0.02 | -0.04 | 0.98 |
| comp_not_tnic | propagate | peer_mom_res | w=1 | 343 | 0.0029 | 2.0 | 0.0040 | 2.9 | -0.0002 | -0.1 | 0.0009 | 0.3 | -0.0004 | -0.1 | 0.0008 | 0.1 | -0.09 | -0.04 | -0.01 |
| comp_samesic | propagate | peer_mom_res | w=1 | 341 | 0.0030 | 1.8 | 0.0043 | 3.0 | -0.0007 | -0.2 | 0.0007 | 0.2 | -0.0019 | -0.3 | 0.0001 | 0.0 | -0.15 | -0.07 | -0.01 |
| comp_sentonly | propagate | peer_mom_res | w=1 | 410 | 0.0049 | 3.2 | 0.0065 | 4.8 | 0.0008 | 0.2 | 0.0025 | 0.8 | -0.0007 | -0.1 | 0.0010 | 0.2 | -0.16 | -0.07 | -0.01 |
| comp_smaller | propagate | peer_mom_res | w=1 | 218 | 0.0028 | 1.6 | 0.0052 | 3.3 | -0.0029 | -0.7 | -0.0011 | -0.3 | -0.0030 | -0.4 | -0.0005 | -0.1 | -0.17 | -0.08 | -0.01 |
| comp_sym | propagate | peer_minus_own | w=126 | 683 | -0.0033 | -1.8 | -0.0010 | -0.9 | -0.0017 | -0.4 | -0.0001 | -0.1 | -0.0005 | -0.1 | 0.0023 | 0.4 | 0.05 | 0.12 | 0.99 |
| comp_sym | propagate | peer_mom_raw | w=126 | 683 | 0.0036 | 2.5 | 0.0027 | 2.2 | 0.0049 | 1.5 | 0.0039 | 1.5 | 0.0095 | 1.5 | 0.0091 | 1.6 | -0.02 | -0.03 | 0.99 |
| comp_sym | propagate | peer_mom_res | w=1 | 682 | 0.0029 | 2.0 | 0.0041 | 3.4 | 0.0011 | 0.4 | 0.0022 | 0.8 | -0.0002 | -0.0 | 0.0005 | 0.1 | -0.15 | -0.07 | -0.01 |
| comp_sym | propagate | peer_mom_res | w=10 | 682 | -0.0002 | -0.1 | 0.0004 | 0.3 | -0.0027 | -0.9 | -0.0015 | -0.6 | -0.0022 | -0.4 | -0.0007 | -0.1 | -0.05 | -0.10 | 0.87 |
| comp_sym | propagate | peer_mom_res | w=126 | 683 | 0.0039 | 2.7 | 0.0031 | 2.5 | 0.0058 | 1.8 | 0.0046 | 1.7 | 0.0120 | 1.9 | 0.0113 | 2.0 | -0.02 | -0.03 | 0.99 |
| comp_sym | propagate | peer_mom_res | w=126,skip21 | 682 | 0.0043 | 3.0 | 0.0028 | 2.3 | 0.0072 | 2.3 | 0.0048 | 1.8 | 0.0127 | 2.0 | 0.0110 | 2.0 | -0.00 | -0.01 | 0.99 |
| comp_sym | propagate | peer_mom_res | w=21 | 682 | -0.0007 | -0.5 | 0.0002 | 0.2 | -0.0030 | -1.0 | -0.0015 | -0.6 | 0.0006 | 0.1 | 0.0009 | 0.2 | -0.03 | -0.07 | 0.93 |
| comp_sym | propagate | peer_mom_res | w=252 | 683 | 0.0056 | 3.6 | 0.0043 | 3.5 | 0.0082 | 2.3 | 0.0066 | 2.4 | 0.0137 | 2.0 | 0.0125 | 2.2 | -0.01 | -0.03 | 0.99 |
| comp_sym | propagate | peer_mom_res | w=252,skip21 | 682 | 0.0061 | 3.9 | 0.0043 | 3.5 | 0.0094 | 2.8 | 0.0068 | 2.5 | 0.0146 | 2.2 | 0.0125 | 2.3 | -0.01 | -0.01 | 0.99 |
| comp_sym | propagate | peer_mom_res | w=5 | 682 | -0.0000 | -0.0 | 0.0010 | 0.9 | -0.0033 | -1.1 | -0.0017 | -0.7 | -0.0017 | -0.3 | -0.0000 | -0.0 | -0.07 | -0.15 | 0.75 |
| comp_sym | propagate | peer_mom_res | w=63 | 683 | 0.0014 | 1.0 | 0.0009 | 0.8 | 0.0014 | 0.5 | 0.0009 | 0.3 | 0.0040 | 0.6 | 0.0025 | 0.5 | -0.02 | -0.04 | 0.98 |
| comp_sym_xsic | propagate | peer_mom_res | w=1 | 473 | 0.0024 | 1.9 | 0.0036 | 3.1 | 0.0010 | 0.3 | 0.0020 | 0.8 | 0.0011 | 0.2 | 0.0013 | 0.3 | -0.11 | -0.05 | -0.01 |
| comp_sym_xsic | propagate | peer_mom_res | w=126 | 473 | 0.0033 | 2.4 | 0.0018 | 1.5 | 0.0047 | 1.6 | 0.0018 | 0.7 | 0.0112 | 1.8 | 0.0075 | 1.3 | -0.01 | -0.02 | 0.99 |
| comp_sym_xsic | propagate | peer_mom_res | w=252,skip21 | 473 | 0.0043 | 3.1 | 0.0020 | 1.7 | 0.0065 | 2.1 | 0.0030 | 1.1 | 0.0120 | 1.9 | 0.0079 | 1.4 | -0.00 | -0.01 | 0.99 |
| comp_xsic | propagate | peer_mom_res | w=1 | 298 | 0.0054 | 3.6 | 0.0068 | 4.7 | 0.0019 | 0.6 | 0.0032 | 1.0 | 0.0017 | 0.2 | 0.0024 | 0.4 | -0.11 | -0.04 | -0.01 |
| other_mentions | propagate | peer_mom_res | w=1 | 744 | 0.0028 | 2.8 | 0.0032 | 3.5 | 0.0020 | 0.9 | 0.0025 | 1.2 | 0.0012 | 0.3 | 0.0016 | 0.4 | -0.07 | -0.03 | -0.01 |
| sic10 | propagate | peer_mom_res | w=1 | 933 | 0.0018 | 1.4 | 0.0014 | 1.2 | 0.0011 | 0.4 | 0.0006 | 0.2 | 0.0002 | 0.0 | -0.0005 | -0.1 | 0.03 | 0.02 | -0.00 |
| sic10 | propagate | peer_mom_res | w=10 | 933 | 0.0001 | 0.1 | -0.0008 | -0.7 | -0.0002 | -0.1 | -0.0009 | -0.4 | -0.0052 | -1.0 | -0.0052 | -1.0 | 0.01 | 0.03 | 0.86 |
| sic10 | propagate | peer_mom_res | w=126 | 933 | -0.0005 | -0.4 | -0.0005 | -0.4 | 0.0000 | 0.0 | -0.0003 | -0.1 | -0.0011 | -0.2 | -0.0006 | -0.1 | 0.00 | 0.01 | 0.98 |
| sic10 | propagate | peer_mom_res | w=21 | 933 | -0.0019 | -1.6 | -0.0024 | -2.0 | -0.0049 | -1.8 | -0.0047 | -1.8 | -0.0068 | -1.3 | -0.0067 | -1.3 | 0.01 | 0.02 | 0.92 |
| sic10 | propagate | peer_mom_res | w=252,skip21 | 933 | 0.0005 | 0.4 | 0.0011 | 0.9 | 0.0002 | 0.1 | 0.0010 | 0.4 | -0.0009 | -0.2 | 0.0012 | 0.2 | -0.00 | -0.00 | 0.99 |
| sic10 | propagate | peer_mom_res | w=5 | 933 | 0.0010 | 0.8 | 0.0007 | 0.6 | 0.0018 | 0.6 | 0.0009 | 0.3 | -0.0026 | -0.5 | -0.0032 | -0.6 | 0.01 | 0.04 | 0.74 |
| sic10_not_comp | propagate | peer_mom_res | w=1 | 929 | 0.0014 | 1.3 | 0.0003 | 0.3 | 0.0015 | 0.6 | 0.0008 | 0.3 | 0.0005 | 0.1 | 0.0000 | 0.0 | 0.07 | 0.03 | -0.00 |
| sic10_not_comp | propagate | peer_mom_res | w=126 | 929 | -0.0005 | -0.4 | -0.0003 | -0.3 | 0.0005 | 0.2 | 0.0003 | 0.1 | 0.0003 | 0.0 | 0.0008 | 0.2 | 0.00 | 0.01 | 0.98 |
| sic10_not_comp | propagate | peer_mom_res | w=252,skip21 | 929 | 0.0004 | 0.4 | 0.0013 | 1.2 | 0.0005 | 0.2 | 0.0018 | 0.7 | 0.0007 | 0.1 | 0.0033 | 0.7 | -0.00 | -0.00 | 0.99 |
| sic_all | propagate | peer_earn_ret | w=1 | 933 | 0.0001 | 0.1 | -0.0048 | -2.8 | 0.0008 | 0.2 | -0.0060 | -1.6 | -0.0027 | -0.4 | -0.0051 | -0.7 | 0.08 | 0.06 | 0.00 |
| sic_all | propagate | peer_earn_ret | w=10 | 933 | -0.0006 | -0.5 | -0.0027 | -2.2 | -0.0033 | -1.2 | -0.0049 | -1.8 | -0.0038 | -0.7 | -0.0054 | -1.0 | 0.02 | 0.08 | 0.80 |
| sic_all | propagate | peer_earn_ret | w=21 | 933 | -0.0016 | -1.5 | -0.0036 | -3.0 | -0.0038 | -1.5 | -0.0063 | -2.4 | -0.0066 | -1.4 | -0.0094 | -1.9 | 0.02 | 0.07 | 0.88 |
| sic_all | propagate | peer_earn_ret | w=5 | 933 | 0.0007 | 0.5 | -0.0023 | -1.7 | 0.0007 | 0.2 | -0.0024 | -0.8 | -0.0030 | -0.5 | -0.0044 | -0.8 | 0.03 | 0.12 | 0.68 |
| tnic10 | propagate | peer_mom_res | w=1 | 813 | 0.0028 | 1.8 | 0.0038 | 3.0 | 0.0015 | 0.4 | 0.0023 | 0.8 | -0.0000 | -0.0 | 0.0009 | 0.2 | -0.18 | -0.08 | -0.01 |
| tnic10 | propagate | peer_mom_res | w=10 | 813 | 0.0011 | 0.7 | 0.0014 | 1.0 | -0.0003 | -0.1 | 0.0008 | 0.3 | -0.0018 | -0.3 | -0.0005 | -0.1 | -0.06 | -0.13 | 0.87 |
| tnic10 | propagate | peer_mom_res | w=126 | 813 | 0.0034 | 2.0 | 0.0022 | 1.6 | 0.0060 | 1.6 | 0.0047 | 1.6 | 0.0114 | 1.6 | 0.0106 | 1.9 | -0.02 | -0.04 | 0.99 |
| tnic10 | propagate | peer_mom_res | w=21 | 813 | -0.0005 | -0.3 | -0.0001 | -0.1 | -0.0023 | -0.7 | -0.0007 | -0.3 | 0.0005 | 0.1 | 0.0011 | 0.2 | -0.04 | -0.09 | 0.93 |
| tnic10 | propagate | peer_mom_res | w=252,skip21 | 813 | 0.0050 | 2.7 | 0.0027 | 2.1 | 0.0077 | 2.0 | 0.0043 | 1.5 | 0.0107 | 1.4 | 0.0080 | 1.4 | -0.01 | -0.01 | 0.99 |
| tnic10 | propagate | peer_mom_res | w=5 | 813 | 0.0012 | 0.8 | 0.0016 | 1.3 | -0.0007 | -0.2 | 0.0009 | 0.3 | -0.0013 | -0.2 | 0.0001 | 0.0 | -0.08 | -0.19 | 0.75 |
| tnic10_not_comp | propagate | peer_mom_res | w=1 | 776 | 0.0014 | 1.0 | 0.0021 | 1.7 | 0.0008 | 0.2 | 0.0014 | 0.5 | -0.0002 | -0.0 | 0.0007 | 0.1 | -0.14 | -0.06 | -0.01 |
| tnic10_not_comp | propagate | peer_mom_res | w=126 | 776 | 0.0026 | 1.6 | 0.0015 | 1.1 | 0.0046 | 1.3 | 0.0032 | 1.1 | 0.0105 | 1.6 | 0.0091 | 1.6 | -0.01 | -0.03 | 0.99 |
| tnic10_not_comp | propagate | peer_mom_res | w=252,skip21 | 776 | 0.0042 | 2.5 | 0.0021 | 1.6 | 0.0063 | 1.7 | 0.0030 | 1.1 | 0.0095 | 1.3 | 0.0068 | 1.2 | -0.00 | -0.01 | 0.99 |
| any | revert | spread_res | w=1 | 787 | 0.0098 | 7.3 | 0.0057 | 5.3 | 0.0052 | 1.9 | 0.0012 | 0.5 | 0.0050 | 1.0 | 0.0010 | 0.2 | 0.77 | 0.31 | -0.01 |
| any | revert | spread_res | w=10 | 788 | 0.0032 | 2.1 | 0.0006 | 0.6 | 0.0050 | 1.5 | -0.0001 | -0.0 | 0.0064 | 1.0 | 0.0012 | 0.3 | 0.21 | 0.52 | 0.87 |
| any | revert | spread_res | w=2 | 787 | 0.0068 | 5.0 | 0.0029 | 2.9 | 0.0040 | 1.4 | -0.0002 | -0.1 | 0.0056 | 1.0 | 0.0015 | 0.4 | 0.51 | 0.45 | 0.45 |
| any | revert | spread_res | w=21 | 789 | 0.0038 | 2.5 | 0.0011 | 1.0 | 0.0054 | 1.5 | -0.0012 | -0.5 | 0.0040 | 0.6 | -0.0020 | -0.5 | 0.14 | 0.35 | 0.94 |
| any | revert | spread_res | w=5 | 788 | 0.0035 | 2.4 | -0.0009 | -0.9 | 0.0035 | 1.1 | -0.0036 | -1.5 | 0.0064 | 1.1 | -0.0002 | -0.0 | 0.31 | 0.77 | 0.76 |
| comp | revert | spread_ewm | hl=2 | 432 | 0.0080 | 5.0 | 0.0025 | 2.0 | 0.0046 | 1.4 | -0.0041 | -1.5 | 0.0071 | 1.1 | -0.0026 | -0.5 | 0.47 | 0.64 | 0.68 |
| comp | revert | spread_ewm | hl=5 | 432 | 0.0049 | 3.0 | -0.0005 | -0.4 | 0.0046 | 1.3 | -0.0063 | -2.3 | 0.0069 | 1.0 | -0.0028 | -0.5 | 0.31 | 0.59 | 0.85 |
| comp | revert | spread_res | w=1 | 432 | 0.0121 | 8.0 | 0.0065 | 5.1 | 0.0065 | 2.1 | 0.0011 | 0.4 | 0.0052 | 0.9 | -0.0013 | -0.2 | 0.73 | 0.30 | -0.02 |
| comp | revert | spread_res | w=10 | 433 | 0.0037 | 2.4 | 0.0001 | 0.1 | 0.0043 | 1.3 | -0.0043 | -1.6 | 0.0065 | 0.9 | -0.0020 | -0.3 | 0.20 | 0.50 | 0.87 |
| comp | revert | spread_res | w=2 | 432 | 0.0091 | 6.1 | 0.0043 | 3.5 | 0.0049 | 1.6 | -0.0004 | -0.2 | 0.0057 | 0.9 | -0.0009 | -0.2 | 0.48 | 0.43 | 0.45 |
| comp | revert | spread_res | w=21 | 433 | 0.0040 | 2.5 | -0.0002 | -0.1 | 0.0060 | 1.6 | -0.0042 | -1.5 | 0.0053 | 0.7 | -0.0022 | -0.4 | 0.14 | 0.33 | 0.94 |
| comp | revert | spread_res | w=5 | 432 | 0.0043 | 2.8 | -0.0001 | -0.0 | 0.0026 | 0.8 | -0.0064 | -2.2 | 0.0063 | 1.0 | -0.0039 | -0.7 | 0.30 | 0.74 | 0.76 |
| comp_T | revert | spread_res | w=1 | 533 | 0.0099 | 8.0 | 0.0033 | 2.8 | 0.0060 | 2.3 | 0.0014 | 0.5 | 0.0045 | 0.9 | 0.0005 | 0.1 | 0.60 | 0.25 | -0.02 |
| comp_T | revert | spread_res | w=10 | 533 | 0.0050 | 4.0 | 0.0012 | 1.1 | 0.0069 | 2.4 | 0.0008 | 0.3 | 0.0070 | 1.3 | 0.0013 | 0.3 | 0.17 | 0.41 | 0.87 |
| comp_T | revert | spread_res | w=2 | 533 | 0.0080 | 6.3 | 0.0022 | 1.9 | 0.0058 | 2.2 | 0.0005 | 0.2 | 0.0047 | 0.9 | 0.0000 | 0.0 | 0.40 | 0.36 | 0.45 |
| comp_T | revert | spread_res | w=21 | 534 | 0.0044 | 3.3 | 0.0011 | 0.9 | 0.0069 | 2.2 | 0.0008 | 0.3 | 0.0047 | 0.8 | 0.0005 | 0.1 | 0.11 | 0.27 | 0.94 |
| comp_T | revert | spread_res | w=5 | 533 | 0.0054 | 4.3 | 0.0004 | 0.4 | 0.0057 | 2.1 | -0.0006 | -0.2 | 0.0059 | 1.1 | -0.0003 | -0.1 | 0.25 | 0.61 | 0.76 |
| comp_mut | revert | hedged_resid | w=21,beta=126 | 192 | 0.0056 | 2.8 | 0.0002 | 0.1 | 0.0102 | 2.2 | 0.0021 | 0.5 | 0.0074 | 0.9 | 0.0012 | 0.1 | 0.15 | 0.36 | 0.94 |
| comp_mut | revert | hedged_resid | w=5,beta=126 | 193 | 0.0066 | 3.4 | -0.0003 | -0.2 | 0.0055 | 1.3 | -0.0033 | -0.8 | 0.0089 | 1.1 | -0.0008 | -0.1 | 0.32 | 0.80 | 0.75 |
| comp_mut | revert | ou_sscore | win=60 | 174 | 0.0032 | 1.9 | -0.0020 | -1.2 | 0.0023 | 0.6 | -0.0058 | -1.6 | 0.0056 | 0.7 | -0.0017 | -0.2 | 0.13 | 0.29 | 0.90 |
| comp_mut | revert | ou_sscore | win=60,hl<=10 | 98 | 0.0049 | 2.1 | 0.0022 | 0.9 | 0.0066 | 1.3 | 0.0020 | 0.4 | 0.0095 | 0.9 | 0.0078 | 0.8 | 0.19 | 0.40 | 0.89 |
| comp_mut | revert | spread_res | w=1 | 204 | 0.0113 | 6.9 | 0.0040 | 2.5 | 0.0081 | 2.4 | 0.0025 | 0.7 | 0.0057 | 0.8 | 0.0008 | 0.1 | 0.59 | 0.25 | -0.02 |
| comp_mut | revert | spread_res | w=10 | 204 | 0.0067 | 4.1 | 0.0017 | 1.1 | 0.0085 | 2.4 | 0.0001 | 0.0 | 0.0117 | 1.6 | 0.0027 | 0.4 | 0.16 | 0.40 | 0.87 |
| comp_mut | revert | spread_res | w=2 | 204 | 0.0090 | 5.5 | 0.0032 | 2.1 | 0.0070 | 2.1 | 0.0021 | 0.6 | 0.0068 | 1.0 | 0.0005 | 0.1 | 0.39 | 0.35 | 0.45 |
| comp_mut | revert | spread_res | w=21 | 204 | 0.0063 | 3.8 | 0.0023 | 1.4 | 0.0110 | 2.9 | 0.0034 | 0.9 | 0.0115 | 1.6 | 0.0050 | 0.7 | 0.11 | 0.27 | 0.93 |
| comp_mut | revert | spread_res | w=5 | 204 | 0.0069 | 4.3 | 0.0022 | 1.3 | 0.0066 | 1.9 | 0.0002 | 0.0 | 0.0091 | 1.3 | -0.0000 | -0.0 | 0.24 | 0.60 | 0.75 |
| comp_mut | revert | spread_z | w=5,z=63 | 198 | 0.0064 | 4.1 | 0.0008 | 0.5 | 0.0047 | 1.4 | -0.0020 | -0.6 | 0.0077 | 1.2 | -0.0015 | -0.2 | 0.23 | 0.55 | 0.76 |
| comp_sym | revert | hedged_resid | w=21,beta=126 | 655 | 0.0040 | 2.3 | -0.0018 | -1.3 | 0.0078 | 1.9 | -0.0041 | -1.4 | 0.0043 | 0.6 | -0.0036 | -0.6 | 0.16 | 0.38 | 0.94 |
| comp_sym | revert | hedged_resid | w=5,beta=126 | 657 | 0.0047 | 2.9 | -0.0015 | -1.1 | 0.0056 | 1.6 | -0.0044 | -1.5 | 0.0075 | 1.2 | -0.0033 | -0.6 | 0.35 | 0.86 | 0.76 |
| comp_sym | revert | ou_sscore | win=60 | 606 | 0.0027 | 2.4 | -0.0012 | -1.3 | 0.0041 | 1.6 | -0.0011 | -0.5 | 0.0033 | 0.7 | -0.0003 | -0.1 | 0.14 | 0.30 | 0.90 |
| comp_sym | revert | ou_sscore | win=60,hl<=10 | 337 | 0.0015 | 0.9 | -0.0023 | -1.6 | 0.0051 | 1.4 | -0.0010 | -0.3 | 0.0038 | 0.6 | 0.0013 | 0.2 | 0.21 | 0.44 | 0.90 |
| comp_sym | revert | spread_res | w=1 | 681 | 0.0110 | 8.7 | 0.0049 | 4.5 | 0.0059 | 2.3 | 0.0013 | 0.6 | 0.0049 | 1.0 | 0.0003 | 0.1 | 0.69 | 0.28 | -0.02 |
| comp_sym | revert | spread_res | w=10 | 681 | 0.0042 | 3.1 | 0.0007 | 0.7 | 0.0051 | 1.7 | -0.0017 | -0.7 | 0.0059 | 1.0 | -0.0002 | -0.0 | 0.19 | 0.47 | 0.87 |
| comp_sym | revert | spread_res | w=2 | 681 | 0.0086 | 6.7 | 0.0035 | 3.3 | 0.0048 | 1.8 | -0.0001 | -0.1 | 0.0051 | 1.0 | 0.0003 | 0.1 | 0.46 | 0.41 | 0.45 |
| comp_sym | revert | spread_res | w=21 | 682 | 0.0036 | 2.5 | 0.0001 | 0.1 | 0.0057 | 1.7 | -0.0021 | -0.9 | 0.0034 | 0.5 | -0.0014 | -0.3 | 0.13 | 0.31 | 0.94 |
| comp_sym | revert | spread_res | w=5 | 681 | 0.0044 | 3.3 | -0.0002 | -0.2 | 0.0040 | 1.4 | -0.0032 | -1.4 | 0.0061 | 1.1 | -0.0011 | -0.2 | 0.28 | 0.70 | 0.76 |
| comp_sym | revert | spread_z | w=5,z=63 | 668 | 0.0055 | 4.4 | -0.0000 | -0.0 | 0.0044 | 1.7 | -0.0021 | -0.9 | 0.0068 | 1.3 | 0.0000 | 0.0 | 0.27 | 0.64 | 0.77 |
| sic10 | revert | spread_res | w=1 | 931 | 0.0079 | 5.5 | 0.0001 | 0.1 | 0.0055 | 1.9 | -0.0018 | -0.6 | 0.0046 | 0.9 | -0.0005 | -0.1 | 0.86 | 0.36 | -0.01 |
| sic10 | revert | spread_res | w=10 | 931 | 0.0032 | 2.1 | -0.0012 | -1.1 | 0.0061 | 1.8 | -0.0009 | -0.4 | 0.0044 | 0.7 | -0.0025 | -0.5 | 0.24 | 0.59 | 0.87 |
| sic10 | revert | spread_res | w=2 | 931 | 0.0057 | 3.9 | 0.0002 | 0.2 | 0.0053 | 1.7 | -0.0010 | -0.4 | 0.0049 | 0.9 | -0.0001 | -0.0 | 0.57 | 0.52 | 0.45 |
| sic10 | revert | spread_res | w=21 | 932 | 0.0025 | 1.5 | -0.0029 | -2.1 | 0.0047 | 1.2 | -0.0052 | -1.8 | 0.0007 | 0.1 | -0.0086 | -1.4 | 0.16 | 0.39 | 0.94 |
| sic10 | revert | spread_res | w=5 | 931 | 0.0038 | 2.5 | -0.0025 | -1.8 | 0.0058 | 1.8 | -0.0039 | -1.3 | 0.0049 | 0.8 | -0.0038 | -0.7 | 0.35 | 0.87 | 0.76 |
| tnic10 | revert | spread_res | w=1 | 811 | 0.0085 | 7.6 | 0.0032 | 2.8 | 0.0057 | 2.5 | 0.0008 | 0.3 | 0.0051 | 1.2 | 0.0015 | 0.3 | 0.73 | 0.30 | -0.01 |
| tnic10 | revert | spread_res | w=10 | 811 | 0.0030 | 2.5 | -0.0004 | -0.4 | 0.0048 | 1.8 | -0.0008 | -0.3 | 0.0055 | 1.0 | -0.0006 | -0.1 | 0.21 | 0.50 | 0.87 |
| tnic10 | revert | spread_res | w=2 | 811 | 0.0062 | 5.4 | 0.0014 | 1.4 | 0.0041 | 1.7 | -0.0010 | -0.5 | 0.0051 | 1.2 | 0.0008 | 0.2 | 0.49 | 0.44 | 0.45 |
| tnic10 | revert | spread_res | w=21 | 812 | 0.0028 | 2.2 | -0.0004 | -0.3 | 0.0045 | 1.4 | -0.0019 | -0.8 | 0.0044 | 0.7 | -0.0014 | -0.3 | 0.14 | 0.34 | 0.94 |
| tnic10 | revert | spread_res | w=5 | 811 | 0.0030 | 2.6 | -0.0019 | -1.7 | 0.0034 | 1.3 | -0.0038 | -1.6 | 0.0051 | 1.1 | -0.0019 | -0.4 | 0.30 | 0.74 | 0.76 |

## 3. Fully evaluated alphas

These were evaluated with `veyra alpha eval` (5 bps a side, 50 bps a year of borrow, `industry+style` neutral unless noted). Following the owner's update, the table is sorted by gross Sharpe.
- `sharpe_gross`, `sharpe_net`, `turnover` and `halflife` are at the halflife the evaluator chose, which it picks by net.
- `sharpe_gross_h0` is unsmoothed.
- Correlations are of daily `net_best` P&L, 2012–2019. "Other rx" means other agents' `rx_*` alphas.

**Kept in the module:**

| alpha | sharpe_gross | sharpe_gross_h0 | sharpe_net | turnover | halflife | style_r2 | max lib corr | max corr mine | max corr other rx | net Sharpe by year 2012..2019 |
|---|---|---|---|---|---|---|---|---|---|---|
| rx_comp_sym_mom_12_1 | 1.04 | 1.11 | 0.71 | 0.030 | 5 | 0.40 | mom_12_1 0.625 | rx_comp_sym_mom_12_1_xown 0.86 | rx_sim_txt_mom12_1 0.745 | 0.14 1.47 0.95 1.08 -0.25 1.96 0.21 -0.10 |
| rx_comp_any_mom_12_1 | 1.02 | 1.10 | 0.71 | 0.023 | 20 | 0.37 | mom_resid 0.6 | rx_comp_sym_mom_12_1 0.696 | rx_sim_txt_mom12_1 0.715 | 0.64 1.28 0.56 1.22 -0.60 1.48 1.00 0.22 |
| rx_comp_sym_mom_12_1_xown | 0.98 | 1.03 | 0.58 | 0.026 | 10 | 0.07 | mom_ind_12_1 0.273 | rx_comp_sym_mom_12_1 0.86 | rx_sim_txt_mom12_1 0.488 | 0.31 1.26 0.82 0.61 0.07 1.74 -0.32 0.12 |
| rx_comp_spread_1d | 0.89 | 1.97 | -0.51 | 0.267 | 20 | 0.32 | rev_1d 0.717 | rx_comp_sym_mom_12_1 -0.204 | rx_supply_comptext_sprev1 0.768 | 0.99 -0.53 -1.00 -2.53 1.12 -0.14 -1.89 -0.10 |
| rx_comp_mut_mom_6m | 0.86 | 0.87 | 0.58 | 0.037 | 5 | 0.16 | trade_size 0.406 | rx_comp_sym_mom_12_1 0.449 | rx_sim_txt_mom126 0.496 | 0.29 1.02 1.56 0.57 0.28 0.30 0.12 0.64 |
| rx_comp_any_leadlag_1d | 0.51 | 1.73 | -1.68 | 0.265 | 20 | 0.16 | rev_1d -0.451 | rx_comp_leadlag_1d 0.613 | rx_sim_txt_leadlag 0.568 | -2.53 -1.51 -0.93 -1.57 -1.11 -1.32 -2.75 -2.12 |
| rx_comp_xsic_leadlag_1d | 0.50 | 1.18 | -0.92 | 0.240 | 20 | 0.07 | rev_1d -0.25 | rx_comp_leadlag_1d 0.587 | rx_sim_txt_leadlag 0.309 | -1.61 -2.25 -1.91 0.03 0.02 -2.36 -0.09 0.40 |
| rx_comp_bad_leadlag_1d | 0.50 | 1.40 | -0.37 | 0.110 | 20 | 0.11 | rev_volume_5d -0.199 | rx_comp_leadlag_1d 0.492 | rx_sim_txt_leadlag 0.237 | -0.67 -1.04 -1.17 0.16 0.34 -0.11 -0.70 0.02 |
| rx_comp_leadlag_1d | 0.29 | 1.42 | -1.26 | 0.254 | 20 | 0.12 | rev_1d -0.431 | rx_comp_any_leadlag_1d 0.613 | rx_sim_txt_leadlag 0.516 | -1.65 -0.69 -1.93 -0.95 -1.25 -0.86 -1.35 -1.41 |

**Gross Sharpe and daily turnover at each halflife** (from `registry/runs.parquet`), for the fast signals:

| alpha | h0 | h2 | h5 | h10 | h20 |
|---|---|---|---|---|---|
| rx_comp_spread_1d | 1.97 / 1.34 | 1.71 / 0.71 | **1.54 / 0.49** | 1.27 / 0.36 | 0.89 / 0.27 |
| rx_comp_any_leadlag_1d | 1.73 / 1.35 | 1.06 / 0.74 | 0.63 / 0.51 | 0.45 / 0.37 | 0.51 / 0.27 |
| rx_comp_leadlag_1d | 1.42 / 1.36 | 0.65 / 0.70 | 0.36 / 0.48 | 0.26 / 0.35 | 0.29 / 0.25 |
| rx_comp_bad_leadlag_1d | 1.40 / 1.29 | 0.74 / 0.56 | 0.53 / 0.31 | 0.49 / 0.19 | 0.50 / 0.11 |
| rx_comp_xsic_leadlag_1d | 1.18 / 1.35 | 0.89 / 0.64 | 0.80 / 0.44 | 0.66 / 0.32 | 0.50 / 0.24 |

The slow signals barely change with smoothing: gross 1.0–1.1 at every halflife, with turnover of 0.02–0.09.

**Turnover flags** (owner rule: ≤ 0.6 a day):
- The four 1-day lead-lag alphas turn over about 1.3 a day unsmoothed. They are kept because their unsmoothed gross is 1.2–1.7, but the gross collapses at turnover ≤ 0.6. They are only worth anything as fast inputs to the cost-aware combiner.
- `rx_comp_spread_1d` keeps a gross of 1.54 at a turnover of 0.49 (h = 5).

**Evaluated and removed from the module.** Their registry rows stay.

| alpha | gross | gross h0 | net | turnover | why removed |
|---|---|---|---|---|---|
| rx_comp_mom_12_1 (directed comp, 12-1) | 1.01 | 1.06 | 0.71 | 0.031 | 0.82 P&L correlation with rx_comp_sym_mom_12_1, lower gross |
| rx_comp_mut_mom_6m_xown | 0.85 | 0.86 | 0.54 | 0.038 | 0.95 with rx_comp_mut_mom_6m |
| rx_comp_spread_ewm2 (EWMA hl 2 of the spread) | 0.82 | 1.33 | −0.06 | 0.148 | 0.89 with rx_comp_spread_1d; the evaluator's smoothing does the same |
| rx_comp_mut_mom_6m_ind (industry-only neutral) | 0.65 | 0.79 | 0.40 | 0.031 | 0.89 with rx_comp_mut_mom_6m, lower gross |
| rx_comp_earn_21d (competitors' 8-K earnings-day returns, 21d) | 0.02 | 0.14 | −0.51 | 0.057 | no gross |

## 4. What worked, what didn't, and why

**The sign: contagion, not competition.**
- At every horizon, a competitor's residual return predicts i's return with a **positive** sign: shared demand and technology shocks dominate business stealing.
- Bad competitor news propagates more than good news. At 1 day, `peer_bad_only` has rt1 4.9 and `peer_good_only` 3.1. At 21 days, the bad-only leg is still positive (rt1 2.1) while the good-only leg is not.
- Large competitor shocks (|resid| > 2.5σ) carry no extra information (rt ≈ 0). The effect lives in ordinary daily moves, not in events.
- Competitors' earnings-day returns (8-K item 2.02) are weakly positive for i (rt1 2.1 at w = 21), but the full alpha has no gross. The same expression over **all same-SIC peers is negative** (rt1 −3.0, rt5 −2.4 at w = 21): SIC peers' announcement reactions reverse, as in B13's over-extrapolation story. That is a lead for whoever owns SIC/earnings spillovers, not for this graph.

**1-day lead-lag (propagation).**
- Today's residual return of the firms i names predicts i tomorrow: ric1 t ≈ 4.8. It disappears at lag 2 (rt1 −1.3).
- It is directional. The firms i names lead i (rt1 4.8). The firms that name i lead i much less (rt1 1.6): followers name leaders.
- It survives the industry controls. Cross-SIC pairs are as strong as same-SIC pairs (rt1 4.7 vs 3.0). Pairs outside TNIC-3 still give rt1 2.9, while plain SIC top-10 peers give rt1 1.2 and TNIC top-10 peers 3.0.
- It is only 1 day long, so smoothing kills it. The unsmoothed gross is 1.2–1.7, but no halflife gives a positive net.

**1-day spread reversal.**
- `rx_comp_spread_1d` (competitors' minus own residual return today) is the strongest gross signal: 1.97 unsmoothed, 1.54 at turnover 0.49.
- Most of it is own 1-day reversal (P&L correlation 0.72 with `rev_1d`). The residual part (ric1 t 5.1) is the lead-lag leg.
- Longer spreads (2–21 days), z-scores, β-hedged residuals and OU s-scores on the symmetric or mutual graph add nothing beyond own reversal: every ric is ≤ 0 or insignificant.

**Slow competitor momentum (6–12 months).**
- The competitors' 12-1 month residual return predicts i's next month: rt21 about 2.3, rt5 2.5 on `comp_sym`. Mutual competitors work best at 6 months (ric21 0.020, rt21 2.5).
- Full evaluation: gross 0.86–1.04, net 0.58–0.71, turnover 0.03.
- On the same expression, **SIC peers give nothing** (rt21 0.2) and **TNIC-3 peers are weaker** (rt21 1.4–1.9). TNIC peers that are not named competitors are weaker still (rt21 1.2–1.6).
- So named competitors add something over SIC and TNIC. They add nothing over the broad "any firm mentioned in i's 10-K" graph, which does as well (gross 1.02 vs 1.04; P&L correlation 0.70). The information seems to be "firms i chooses to talk about", not competition specifically.
- The risk is momentum: `rx_comp_sym_mom_12_1` has a 0.63 P&L correlation with `mom_12_1` and a style R² of 0.40. Orthogonalising to own 12-1 momentum each session (`_xown`) costs little gross (0.98) and cuts the library correlation to 0.27 and the style R² to 0.07. That is the version to combine.

**Overlap with other agents.**
- The slow-momentum alphas correlate 0.5–0.75 with `rx_sim_txt_mom12_1`, another agent's text-similarity momentum.
- `rx_comp_spread_1d` correlates 0.77 with `rx_supply_comptext_sprev1`, the supply agent's competitor-text spread. That agent appears to have built a similar competitor-text graph.
- The coordinator should pick one per cluster.

## 5. Pitfalls, data gaps, ideas not done

**Point in time.** Edges are dated by the 10-K's acceptance-based `known` session. Snapshots are weekly and backward-looking, so the lag is at most 7 days. Name identities use our full name history: the hindsight is in identities only, as in `links.customers`. The common-word statistics come from a sample of 10-Ks across 2006–2018: they are only used to choose aliases, a mild look-ahead in the dictionary, not in returns.

**Precision.** About 91% on 80 samples. Customers and partners named in sentences that contain "competitive" are the main error. A stricter rule ("compete with", "competitors include", "such as" lists) would trade recall for precision; I did not test it.

**Coverage bias.** Only about 430 names a day have an outgoing competitor edge, about 680 on the symmetric graph and about 205 on the mutual graph. Large tech and pharma firms are named most (Google 214 filers, Microsoft 184, IBM 179, Pfizer 144), so peer means lean on a few mega-caps.

**Toolkit notes** (not edited, since they are shared files):
- `relations.from_edges` treats `period` as a global snapshot key: only the latest period's edges are used at t. Per-firm 10-K edges with firm-specific fiscal periods therefore have to be re-cut into dated snapshots first. `_comp_build.snapshots` does that and could move into the toolkit.
- `session()` waited 22–33 minutes for a slot each time, with 3 slots for 8 agents.

**Not done:**
- A stricter competitor-sentence parser.
- 10-Q Item 1A updates, for fresher edges.
- Edge age and new-edge events ("i newly names j": does j's return then matter more?).
- Weighting by the named firm's size or attention.
- Hou-style leader → follower β-hedged propagation on this graph.
- Using the graph to hedge pairs within the PCA residual model.
- Competitors named in 8-K earnings releases or in conference calls (not in our data).

## 6. Top 3

1. **`rx_comp_sym_mom_12_1_xown`**: competitors' 12-1 month residual return, orthogonal to own momentum. Gross 0.98 (1.03 at h0), net 0.58, turnover 0.026, style R² 0.07, max library correlation 0.27. It is the most diversifying slow signal. The raw `rx_comp_sym_mom_12_1` has a higher gross (1.04 / 1.11, net 0.71) but a 0.63 correlation with `mom_12_1`.
2. **`rx_comp_spread_1d`**: competitors' minus own residual return today. Gross 1.97 at h0 and 1.54 at h5 (turnover 0.49), net −0.51. It is largely `rev_1d` (correlation 0.72) plus the competitor lead-lag.
3. **`rx_comp_mut_mom_6m`**: mutual competitors' 6-month residual return. Gross 0.86 (0.87 at h0), net 0.58, turnover 0.037, style R² 0.16, max library correlation 0.41 (`trade_size`). It is the cleanest "named competitors" signal; it only covers about 205 names a day.

Runner-up: `rx_comp_any_leadlag_1d` / `rx_comp_leadlag_1d`, the 1-day propagation. Unsmoothed gross is 1.73 / 1.42 at a turnover of about 1.35 a day (flagged), and net is strongly negative.
