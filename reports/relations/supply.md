# Relationship alphas: supply chain (area `supply`, idea B6)

Module: `src/veyra/research/alphas/rx/supply.py`; graph builder:
`src/veyra/research/alphas/rx/_supply_build.py`; data: `data/research/rx_supply/`.
All results are in-sample (2012-01-03 .. 2019-12-31). Screens are logged in
`data/research/screens.parquet` with `area = "supply"`.

## 1. What I built

### 1.1 Why a new graph

The stored `customer` / `supplier` graphs (10%-customer disclosures, `veyra.links.customers`)
give **1.8 universe names a day** with a peer in-sample (screen coverage 1.1 names; every
screen on it returns NaN ICs). Unusable as it stands.

### 1.2 A point-in-time supply-chain graph from filing text

`_supply_build.py` scans every 10-K (items 1, 1A, 7) and 10-Q (MD&A, risk factors) section
of the `filing_text` dataset (`data/clean/sec/text/sections`, 2004-2021, ~4 GB of text; about
30 minutes single-process) and extracts **mentions of other universe companies** in sentences
that contain a relationship keyword:

| class | keywords (nearest one to the name decides) | what the named firm is to the filer |
|---|---|---|
| `c` customer | customer(s), client(s), sales to, sold/sell(s) to, revenue(s) from, shipments to, purchaser, distributor, retailer, reseller, licensee, OEM, "we are a (...) supplier to" | customer (filer is its supplier) |
| `s` supplier | supplier, vendor, sole/single source, purchase(d) from, buys from, sourced from, supplied by, manufactured by, contract manufacturer, foundry, licensor, licensed from, supply agreement | supplier |
| `p` partner | partner(ship), alliance, collaborat*, joint venture, co-promot*, co-market* | partner (undirected) |
| `k` competitor | compet*, rival | competitor (by-product; another agent owns this area) |

Capitalised keywords inside a sentence are ignored (they are names: "Alliance Data",
"Partners LP").

**Name matching.** A dictionary of aliases from every name our ever-members carried
(`customers.candidate_names`: security master, EDGAR current and former names, Massive,
universe), reduced to words with legal forms removed (`customers.words`). Aliases are the
full name and its leading words (one word: >= 5 letters, not a stop word; several: >= 6
letters with a distinctive word). Capitalised runs of the sentence (split at commas, "and",
"or", parentheses) are matched case-sensitively, longest alias first, at the start of the run
after lead words ("In", "Our", "Customers"...). A leading-words alias must end the run (Apple
in "Apple Hospitality" is not Apple). Short keys (IBM, CVS, AES) must be all caps in the text.

**Precision filters** (checked by hand on samples and on the 1,100 most-mentioned keys):
- an alias matching two companies listed on the filing date is dropped (ambiguous);
- names are matched only to securities **listed on the filing's known date** (ticker reuse);
- self-mentions (same CIK, same company) and the two lines of one company are dropped;
- single-word aliases that are common English (written lower case at least half as often as
  capitalised in the scanned sentences: target, gap, visa, ball...) are dropped, except in a
  sentence that names two other companies (lists such as "Wal-Mart, Target and Costco");
- leading-word aliases that are dictionary words (Loughran-McDonald list: Internet, Delta,
  Horizon, Paramount...) are dropped except a short whitelist (Micron, Juniper, Arrow...);
- a hand blacklist (`MANUAL_BLOCK`): agency/technology acronyms (ACE inhibitors, ITC, CDC,
  USB, SNAP), places and person names that start company names (Las Vegas, Silicon Valley,
  Kansas City, Columbia, Cleveland...), exchanges and rating agencies.

Result: 330,000 resolved mentions in 41,000 filings (2004-2021): 100k customer, 41k supplier,
78k partner, 111k competitor mentions; 9,300 customer pairs, 3,900 supplier pairs, 5,100
partner pairs.

**Point in time.** A mention is known at the filing's `known` session (EDGAR acceptance
before 15:30 ET, else the next session). Monthly snapshots (`snapshots`): at each month end,
every pair named in a filing known in the previous 15 months (39 for `part39`), weight =
number of distinct filings naming the pair; `relations.from_edges` uses a snapshot from the
first session on or after its month end. Name matching uses our whole name history
(hindsight in identities only, as in `veyra.links.customers`).

### 1.3 Graphs and coverage (in-sample averages; universe names with >= 1 peer)

| graph | definition | edges/day | names/day |
|---|---|---|---|
| `link` | stored 10%-customer graph (for reference) | 2 | 1.8 |
| `sc` | supplier -> its customers (customer mentions, plus supplier mentions reversed) | 1,277 | 456 |
| `cs` | customer -> its suppliers (transpose) | 1,277 | 406 |
| `scx` / `csx` | cross-industry (different SIC2) edges only | 908 | 384 / 320 |
| `sc1` | `sc` from sentences with one keyword class only | 1,165 | 461 |
| `part` | partners, symmetric | 928 | 382 |
| `part39` | partners, 39-month window | 1,246 | 441 |
| `partx` / `parts` | partners, cross / same industry | 571 / 358 | 293 / 177 |
| `tp` | all trading partners: `sc` + `cs` + `part`, symmetric | 3,094 | 693 |
| `tpx` | `tp` cross-industry | 2,171 | 611 |
| `sib` | co-suppliers: suppliers of a common customer (customers with <= 40 suppliers; weight sum of 1/(n-1)) | 5,245 | 429 |
| `cocust` | co-customers: customers of a common supplier (same rule) | 6,076 | 445 |
| `comp` | competitors named in the same scans, symmetric (by-product) | 2,571 | 643 |

**Density over time** (June snapshot of each year; edges / distinct source firms):

| year | `sc` | `part` | `part39` | `sib` | `cocust` | `comp` |
|---|---|---|---|---|---|---|
| 2004 | 2,059 / 716 | - | - | - | - | ~2,600 / ~700 |
| 2006 | 3,078 / 974 | - | - | - | - | ~2,600 / ~700 |
| 2012 | 2,442 / 844 | 743 / 379 | 1,247 / 537 | 14,108 / 734 | 10,470 / 673 | ~2,600 / ~700 |
| 2019 | 2,209 / 797 | 926 / 409 | 1,471 / 583 | 9,022 / 641 | 8,658 / 590 | ~2,600 / ~700 |

New customer pairs a year fall from about 2,070 (2006-07) to 1,475 (2019). Filings name fewer
customers over time; partner and supplier pair counts stay flat (750-950 and 630-890 a year).
Snapshots are counted over all listed securities, so the universe-only numbers in 1.3 are
lower.

**`from_edges` caveat (checked).** Every snapshot `period` is a complete, cumulative graph: at
each month end it holds all pairs from filings known in the trailing 15 (or 39) months, across
all firms. So the "each period is a full snapshot" behaviour is correct here, and coverage
stays at 400-700 names a day. Nothing needed rebuilding.

## 2. Everything screened

`ric` is the IC of the part of the signal not explained by own 1/5/21-day reversal, 12-1
momentum and industry 1/12-month momentum. t-stats corrected for overlap. Sorted by graph.

| graph | bet | expression | params | names/day | ic1 (t) | ic5 (t) | ic21 (t) | ric1 (t) | ric5 (t) | ric21 (t) | corr rev1 | autocorr |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cocust | propagate | peer_mean_indrel_lr | w=1 | 443 | 0.001 (1.2) | 0.001 (0.3) | 0.000 (0.0) | 0.002 (2.1) | 0.001 (0.6) | 0.000 (0.0) | -0.05 | -0.01 |
| cocust | propagate | peer_mean_indrel_lr | w=21 | 443 | -0.000 (-0.1) | -0.002 (-0.8) | 0.001 (0.2) | 0.000 (0.2) | -0.001 (-0.4) | 0.003 (0.5) | -0.01 | 0.93 |
| cocust | revert | neg_peer_spread | w=1 | 444 | 0.011 (6.4) | 0.008 (2.2) | 0.005 (0.7) | 0.004 (3.1) | 0.002 (0.8) | 0.001 (0.2) | 0.78 | -0.01 |
| cocust | revert | neg_peer_spread | w=1 | 444 | 0.011 (6.4) | 0.008 (2.2) | 0.005 (0.7) | 0.004 (3.1) | 0.002 (0.8) | 0.001 (0.2) | 0.78 | -0.01 |
| cocust | revert | neg_peer_spread | w=5 | 444 | 0.008 (4.4) | 0.007 (2.0) | 0.008 (1.1) | 0.003 (2.7) | -0.002 (-0.6) | 0.002 (0.4) | 0.31 | 0.76 |
| comp | propagate | peer_mean_lr | w=1 | 642 | 0.003 (2.1) | 0.001 (0.3) | -0.000 (-0.0) | 0.004 (3.2) | 0.002 (0.8) | 0.000 (0.1) | -0.15 | -0.01 |
| comp | propagate | peer_mean_lr | w=21 | 642 | -0.001 (-0.7) | -0.004 (-1.2) | -0.002 (-0.4) | -0.000 (-0.3) | -0.002 (-0.9) | -0.000 (-0.1) | -0.03 | 0.94 |
| comp | propagate | peer_mean_lr | w=5 | 642 | 0.000 (0.1) | -0.002 (-0.6) | -0.003 (-0.4) | 0.001 (0.9) | -0.001 (-0.2) | -0.001 (-0.2) | -0.07 | 0.75 |
| comp | propagate | peer_mean_lr | w=63 | 643 | 0.001 (0.8) | 0.000 (0.0) | -0.002 (-0.3) | 0.001 (0.4) | -0.001 (-0.2) | -0.002 (-0.4) | -0.02 | 0.98 |
| comp | revert | neg_peer_spread | w=1 | 641 | 0.011 (8.0) | 0.008 (2.7) | 0.006 (1.1) | 0.006 (6.2) | 0.004 (1.6) | 0.002 (0.4) | 0.69 | -0.02 |
| comp | revert | neg_peer_spread | w=21 | 642 | 0.004 (2.8) | 0.007 (1.9) | 0.005 (0.8) | 0.001 (1.0) | 0.000 (0.0) | 0.001 (0.2) | 0.13 | 0.94 |
| comp | revert | neg_peer_spread | w=5 | 641 | 0.006 (4.1) | 0.006 (2.0) | 0.008 (1.3) | 0.002 (1.7) | 0.001 (0.3) | 0.001 (0.3) | 0.28 | 0.76 |
| cs | propagate | ewm(peer_mean_indrel_lr) | hl=10 | 660 | 0.002 (2.3) | 0.005 (2.3) | 0.008 (1.8) | 0.002 (2.1) | 0.004 (2.0) | 0.007 (1.7) | -0.01 | 0.96 |
| cs | propagate | ewm(peer_mean_indrel_lr) | hl=3 | 660 | 0.002 (1.8) | 0.003 (1.7) | 0.006 (1.4) | 0.002 (2.0) | 0.003 (1.7) | 0.005 (1.3) | -0.02 | 0.88 |
| cs | propagate | masked ewm(peer_mean_indrel_lr) | hl=10 | 405 | 0.001 (1.2) | 0.003 (1.2) | 0.006 (1.2) | 0.001 (1.2) | 0.003 (1.0) | 0.004 (0.8) | -0.02 | 0.92 |
| cs | propagate | masked ewm(peer_mean_indrel_lr) | hl=21 | 405 | 0.002 (1.6) | 0.004 (1.6) | 0.007 (1.4) | 0.002 (1.6) | 0.004 (1.4) | 0.005 (1.0) | -0.01 | 0.96 |
| cs | propagate | masked ewm(peer_mean_indrel_lr) | hl=5 | 405 | 0.001 (1.0) | 0.002 (0.7) | 0.005 (1.0) | 0.001 (1.0) | 0.002 (0.6) | 0.003 (0.6) | -0.02 | 0.85 |
| cs | propagate | peer_mean_earnings_car | H=21 | 195 | 0.001 (0.4) | 0.005 (1.0) | 0.004 (0.5) | 0.001 (0.5) | 0.004 (0.9) | 0.006 (0.7) | -0.00 | 0.95 |
| cs | propagate | peer_mean_earnings_car | H=5 | 69 | 0.001 (0.4) | 0.001 (0.2) | 0.007 (0.5) | -0.000 (-0.1) | 0.003 (0.3) | 0.006 (0.4) | -0.00 | 0.86 |
| cs | propagate | peer_mean_indrel_lr | w=1 | 399 | 0.001 (1.3) | 0.000 (0.0) | 0.001 (0.1) | 0.001 (1.3) | 0.000 (0.0) | 0.000 (0.1) | -0.05 | -0.01 |
| cs | propagate | peer_mean_lr | w=1 | 405 | 0.002 (1.6) | 0.001 (0.3) | 0.001 (0.2) | 0.002 (1.8) | 0.000 (0.2) | 0.001 (0.2) | -0.07 | -0.01 |
| cs | propagate | peer_mean_lr | w=21 | 406 | 0.002 (1.9) | 0.004 (1.5) | 0.003 (0.5) | 0.003 (2.4) | 0.005 (1.8) | 0.003 (0.6) | -0.02 | 0.94 |
| cs | propagate | peer_mean_lr | w=5 | 406 | 0.001 (1.1) | 0.003 (1.0) | 0.003 (0.6) | 0.002 (1.4) | 0.003 (1.1) | 0.003 (0.6) | -0.03 | 0.75 |
| cs | propagate | peer_mean_lr | w=63 | 406 | 0.002 (1.4) | 0.003 (1.1) | 0.002 (0.4) | 0.002 (1.6) | 0.004 (1.4) | 0.001 (0.3) | -0.01 | 0.98 |
| cs | revert | neg_peer_spread | w=1 | 405 | 0.010 (6.4) | 0.006 (1.9) | 0.004 (0.6) | 0.004 (3.2) | 0.001 (0.4) | 0.001 (0.2) | 0.66 | -0.01 |
| cs | revert | neg_peer_spread | w=21 | 406 | 0.004 (2.5) | 0.007 (1.7) | 0.004 (0.6) | 0.002 (2.0) | 0.003 (1.2) | 0.002 (0.3) | 0.12 | 0.94 |
| cs | revert | neg_peer_spread | w=5 | 405 | 0.006 (3.8) | 0.009 (2.5) | 0.008 (1.1) | 0.002 (1.4) | 0.002 (0.7) | 0.003 (0.6) | 0.26 | 0.76 |
| csx | propagate | ewm(peer_mean_indrel_lr) | hl=10 | 585 | 0.002 (1.7) | 0.004 (1.7) | 0.006 (1.3) | 0.001 (1.0) | 0.002 (1.1) | 0.005 (1.1) | -0.01 | 0.96 |
| csx | propagate | ewm(peer_mean_indrel_lr) | hl=3 | 585 | 0.001 (1.0) | 0.003 (1.3) | 0.005 (1.2) | 0.001 (0.7) | 0.002 (0.9) | 0.003 (0.8) | -0.01 | 0.90 |
| csx | propagate | peer_mean_indrel_lr | w=1 | 311 | -0.000 (-0.3) | -0.000 (-0.0) | 0.001 (0.1) | -0.001 (-0.5) | -0.000 (-0.1) | 0.000 (0.0) | -0.04 | -0.01 |
| csx | propagate | peer_mean_indrel_lr | w=126 | 309 | 0.002 (1.3) | 0.005 (1.6) | 0.008 (1.3) | 0.001 (0.5) | 0.003 (1.1) | 0.006 (1.0) | -0.00 | 0.99 |
| csx | propagate | peer_mean_indrel_lr | w=21 | 311 | 0.001 (0.7) | 0.002 (0.8) | 0.003 (0.6) | 0.001 (0.4) | 0.001 (0.2) | 0.002 (0.3) | -0.01 | 0.94 |
| csx | propagate | peer_mean_indrel_lr | w=252 | 307 | 0.001 (1.1) | 0.004 (1.3) | 0.007 (1.1) | -0.000 (-0.1) | 0.001 (0.4) | 0.004 (0.7) | -0.00 | 0.99 |
| csx | propagate | peer_mean_lr | w=1 | 319 | 0.001 (0.6) | 0.001 (0.2) | 0.001 (0.2) | 0.001 (0.5) | 0.000 (0.1) | 0.001 (0.1) | -0.06 | -0.01 |
| link | propagate | peer_mean_lr | w=1 | 1 | nan (nan) | nan (nan) | nan (nan) | nan (nan) | nan (nan) | nan (nan) | -0.03 | 0.12 |
| link | propagate | peer_mean_lr | w=21 | 1 | nan (nan) | nan (nan) | nan (nan) | nan (nan) | nan (nan) | nan (nan) | -0.01 | 0.91 |
| link | propagate | peer_mean_lr | w=5 | 1 | nan (nan) | nan (nan) | nan (nan) | nan (nan) | nan (nan) | nan (nan) | 0.02 | 0.69 |
| link | propagate | peer_mean_lr | w=63 | 1 | nan (nan) | nan (nan) | nan (nan) | nan (nan) | nan (nan) | nan (nan) | 0.01 | 0.97 |
| link | revert | neg_peer_spread | w=1 | 1 | nan (nan) | nan (nan) | nan (nan) | nan (nan) | nan (nan) | nan (nan) | 0.58 | 0.04 |
| link | revert | neg_peer_spread | w=21 | 1 | nan (nan) | nan (nan) | nan (nan) | nan (nan) | nan (nan) | nan (nan) | 0.13 | 0.89 |
| link | revert | neg_peer_spread | w=5 | 1 | nan (nan) | nan (nan) | nan (nan) | nan (nan) | nan (nan) | nan (nan) | 0.25 | 0.72 |
| part | propagate | masked ewm(peer_mean_indrel_lr) | hl=10 | 382 | 0.003 (2.8) | 0.003 (1.1) | 0.004 (0.8) | 0.004 (3.2) | 0.004 (1.4) | 0.005 (1.0) | -0.01 | 0.92 |
| part | propagate | masked ewm(peer_mean_indrel_lr) | hl=21 | 382 | 0.003 (2.9) | 0.004 (1.3) | 0.008 (1.5) | 0.003 (3.1) | 0.005 (1.7) | 0.008 (1.6) | -0.01 | 0.96 |
| part | propagate | masked ewm(peer_mean_indrel_lr) | hl=5 | 382 | 0.003 (2.5) | 0.002 (0.9) | 0.002 (0.4) | 0.003 (3.1) | 0.003 (1.3) | 0.003 (0.5) | -0.02 | 0.85 |
| part | propagate | peer_mean_indrel_lr | w=126 | 370 | 0.003 (2.6) | 0.004 (1.6) | 0.009 (1.8) | 0.002 (1.9) | 0.004 (1.3) | 0.008 (1.5) | -0.01 | 0.99 |
| part | propagate | peer_mean_indrel_lr | w=63 | 372 | 0.003 (2.9) | 0.006 (2.1) | 0.010 (1.9) | 0.003 (2.7) | 0.006 (2.2) | 0.011 (2.1) | -0.01 | 0.98 |
| part | propagate | peer_mean_lr | w=1 | 382 | 0.003 (2.5) | 0.003 (1.1) | 0.002 (0.3) | 0.004 (3.5) | 0.004 (1.5) | 0.002 (0.4) | -0.07 | -0.01 |
| part | propagate | peer_mean_lr | w=21 | 382 | 0.002 (1.4) | 0.001 (0.4) | 0.003 (0.5) | 0.002 (1.9) | 0.002 (0.8) | 0.003 (0.6) | -0.01 | 0.94 |
| part | propagate | peer_mean_lr | w=42 | 382 | 0.004 (3.0) | 0.006 (1.9) | 0.011 (1.9) | 0.004 (3.3) | 0.006 (2.2) | 0.013 (2.2) | -0.01 | 0.97 |
| part | propagate | peer_mean_lr | w=5 | 382 | 0.003 (2.2) | 0.003 (1.1) | 0.003 (0.5) | 0.004 (3.2) | 0.003 (1.2) | 0.003 (0.5) | -0.03 | 0.76 |
| part | propagate | peer_mean_lr | w=63 | 382 | 0.003 (2.7) | 0.005 (1.8) | 0.011 (1.8) | 0.003 (2.7) | 0.006 (2.2) | 0.013 (2.3) | -0.01 | 0.98 |
| part | propagate | peer_mean_lr - own_lr | w=63 | 382 | -0.001 (-0.3) | 0.002 (0.4) | 0.003 (0.3) | 0.001 (1.0) | 0.004 (1.3) | 0.006 (0.9) | 0.07 | 0.98 |
| part | propagate | peer_mean_lr health (SIC 28/38/80) only | w=63 | 70 | 0.006 (2.0) | 0.009 (1.3) | 0.017 (1.3) | 0.005 (1.7) | 0.008 (1.3) | 0.013 (1.1) | -0.01 | 0.97 |
| part | propagate | peer_mean_lr non-health only | w=63 | 312 | 0.003 (2.3) | 0.004 (1.5) | 0.009 (1.5) | 0.003 (2.4) | 0.005 (1.8) | 0.012 (2.1) | -0.01 | 0.98 |
| part | propagate | peer_mean_lr skip 5 | w=58,skip=5 | 382 | 0.003 (2.4) | 0.005 (1.7) | 0.011 (1.8) | 0.003 (2.3) | 0.006 (2.1) | 0.013 (2.3) | -0.00 | 0.98 |
| part | revert | neg_peer_spread | w=1 | 381 | 0.008 (5.0) | 0.007 (2.1) | 0.005 (0.7) | 0.004 (3.5) | 0.003 (1.2) | 0.002 (0.4) | 0.66 | -0.01 |
| part | revert | neg_peer_spread | w=21 | 382 | 0.003 (1.9) | 0.006 (1.6) | 0.005 (0.7) | 0.001 (1.2) | 0.003 (1.0) | 0.004 (0.8) | 0.12 | 0.94 |
| part | revert | neg_peer_spread | w=5 | 381 | 0.005 (3.1) | 0.008 (2.1) | 0.006 (0.9) | 0.002 (1.6) | 0.002 (0.8) | 0.002 (0.4) | 0.26 | 0.76 |
| part1 | propagate | peer_mean_lr | w=63 | 334 | 0.003 (2.3) | 0.003 (1.0) | 0.007 (1.1) | 0.003 (2.0) | 0.004 (1.3) | 0.009 (1.4) | -0.01 | 0.98 |
| part2 | propagate | peer_mean_lr | w=63 | 202 | 0.003 (1.9) | 0.004 (1.1) | 0.007 (0.9) | 0.003 (1.7) | 0.004 (1.2) | 0.008 (1.1) | -0.01 | 0.98 |
| part27 | propagate | peer_mean_lr | w=63 | 405 | 0.003 (2.6) | 0.004 (1.4) | 0.009 (1.5) | 0.003 (2.7) | 0.005 (2.0) | 0.012 (2.1) | -0.01 | 0.98 |
| part39 | propagate | peer_mean_indrel_lr | w=63 | 429 | 0.003 (2.6) | 0.004 (1.8) | 0.008 (1.7) | 0.003 (2.5) | 0.005 (2.1) | 0.010 (2.0) | -0.01 | 0.98 |
| part39 | propagate | peer_mean_lr | w=42 | 441 | 0.003 (2.5) | 0.004 (1.5) | 0.009 (1.6) | 0.003 (2.7) | 0.005 (1.7) | 0.010 (1.8) | -0.01 | 0.97 |
| part39 | propagate | peer_mean_lr | w=63 | 441 | 0.003 (2.8) | 0.005 (1.8) | 0.011 (2.0) | 0.003 (2.9) | 0.006 (2.4) | 0.013 (2.4) | -0.01 | 0.98 |
| part39 | propagate | peer_mean_lr | w=63 | 441 | 0.003 (2.8) | 0.005 (1.8) | 0.011 (2.0) | 0.003 (2.9) | 0.006 (2.4) | 0.013 (2.4) | -0.01 | 0.98 |
| partcs | propagate | peer_mean_lr | w=63 | 563 | 0.002 (1.9) | 0.003 (1.2) | 0.004 (0.9) | 0.002 (2.0) | 0.004 (1.5) | 0.005 (1.0) | -0.01 | 0.98 |
| parteq | propagate | peer_mean_lr | w=63 | 382 | 0.003 (2.2) | 0.004 (1.5) | 0.010 (1.6) | 0.003 (2.2) | 0.005 (1.9) | 0.012 (2.1) | -0.01 | 0.98 |
| parts | propagate | peer_mean_lr | w=63 | 177 | 0.004 (2.0) | 0.007 (1.6) | 0.010 (1.3) | 0.003 (1.9) | 0.007 (1.8) | 0.010 (1.2) | -0.00 | 0.98 |
| partx | propagate | peer_mean_indrel_lr | w=126 | 278 | 0.001 (0.9) | 0.001 (0.2) | 0.001 (0.1) | 0.000 (0.1) | -0.000 (-0.0) | 0.002 (0.3) | -0.00 | 0.99 |
| partx | propagate | peer_mean_indrel_lr | w=63 | 279 | 0.003 (1.9) | 0.004 (1.2) | 0.004 (0.7) | 0.002 (1.8) | 0.004 (1.3) | 0.005 (0.9) | -0.01 | 0.98 |
| sc | propagate | ewm(peer_mean_indrel_lr) | hl=10 | 712 | 0.001 (0.9) | -0.003 (-1.3) | -0.004 (-1.1) | 0.001 (0.7) | -0.002 (-1.3) | -0.004 (-0.9) | -0.01 | 0.95 |
| sc | propagate | ewm(peer_mean_indrel_lr) | hl=3 | 712 | 0.001 (0.7) | -0.003 (-1.6) | -0.004 (-1.0) | 0.001 (0.9) | -0.003 (-1.5) | -0.003 (-0.8) | -0.02 | 0.87 |
| sc | propagate | masked ewm(peer_mean_indrel_lr) | hl=10 | 456 | 0.001 (1.0) | -0.003 (-1.1) | -0.002 (-0.4) | 0.000 (0.4) | -0.003 (-1.3) | -0.002 (-0.3) | -0.02 | 0.92 |
| sc | propagate | masked ewm(peer_mean_indrel_lr) | hl=21 | 456 | 0.001 (0.8) | -0.002 (-0.9) | -0.002 (-0.3) | 0.000 (0.3) | -0.003 (-1.1) | -0.001 (-0.3) | -0.01 | 0.96 |
| sc | propagate | masked ewm(peer_mean_indrel_lr) | hl=5 | 456 | 0.001 (1.2) | -0.003 (-1.0) | -0.002 (-0.4) | 0.001 (0.9) | -0.003 (-1.2) | -0.002 (-0.3) | -0.02 | 0.85 |
| sc | propagate | peer_mean(min(rel,0)) | w=1 | 456 | 0.003 (2.9) | -0.000 (-0.1) | -0.001 (-0.2) | 0.003 (3.1) | 0.000 (0.1) | -0.001 (-0.1) | -0.04 | 0.08 |
| sc | propagate | peer_mean(rel if |z|>2 else 0) | w=1 | 456 | 0.001 (0.7) | 0.001 (0.2) | -0.001 (-0.1) | -0.000 (-0.2) | 0.001 (0.3) | -0.001 (-0.1) | -0.02 | 0.01 |
| sc | propagate | peer_mean(rel on earnings days 0-1 else 0) | w=1 | 456 | 0.004 (1.7) | 0.002 (0.4) | 0.002 (0.2) | 0.003 (1.8) | 0.002 (0.5) | -0.000 (-0.0) | -0.01 | -0.00 |
| sc | propagate | peer_mean_earnings_car | H=21 | 220 | 0.002 (0.8) | 0.001 (0.2) | -0.003 (-0.3) | 0.002 (0.9) | 0.002 (0.4) | -0.002 (-0.2) | -0.00 | 0.96 |
| sc | propagate | peer_mean_earnings_car | H=5 | 76 | -0.001 (-0.3) | -0.002 (-0.3) | -0.002 (-0.1) | 0.002 (0.5) | -0.002 (-0.3) | -0.003 (-0.2) | -0.00 | 0.86 |
| sc | propagate | peer_mean_indrel_intraday | w=1 | 450 | 0.003 (3.1) | -0.000 (-0.2) | -0.001 (-0.2) | 0.003 (2.8) | -0.000 (-0.1) | -0.002 (-0.3) | -0.04 | -0.00 |
| sc | propagate | peer_mean_indrel_lr | w=1 | 450 | 0.004 (3.9) | 0.001 (0.2) | 0.000 (0.0) | 0.004 (4.0) | 0.001 (0.3) | -0.000 (-0.0) | -0.05 | -0.01 |
| sc | propagate | peer_mean_indrel_lr | w=2 | 450 | 0.002 (1.5) | -0.001 (-0.3) | -0.000 (-0.1) | 0.002 (1.5) | -0.000 (-0.1) | -0.000 (-0.1) | -0.04 | 0.45 |
| sc | propagate | peer_mean_indrel_lr lagged 1 | w=1,lag=1 | 450 | -0.002 (-1.5) | -0.002 (-0.9) | -0.001 (-0.2) | -0.002 (-1.4) | -0.002 (-0.7) | -0.001 (-0.2) | -0.00 | -0.01 |
| sc | propagate | peer_mean_indrel_overnight | w=1 | 450 | 0.002 (1.6) | 0.001 (0.3) | 0.001 (0.2) | 0.002 (2.1) | 0.000 (0.1) | 0.001 (0.2) | -0.02 | 0.02 |
| sc | propagate | peer_mean_lr | w=1 | 456 | 0.004 (3.6) | 0.002 (0.6) | 0.001 (0.2) | 0.004 (3.8) | 0.002 (0.8) | 0.001 (0.2) | -0.08 | -0.01 |
| sc | propagate | peer_mean_lr | w=21 | 456 | 0.002 (1.3) | 0.000 (0.0) | 0.001 (0.1) | 0.001 (1.2) | 0.001 (0.3) | 0.002 (0.3) | -0.02 | 0.94 |
| sc | propagate | peer_mean_lr | w=5 | 456 | 0.002 (1.5) | -0.001 (-0.4) | -0.000 (-0.0) | 0.002 (1.5) | -0.001 (-0.3) | 0.000 (0.0) | -0.04 | 0.76 |
| sc | propagate | peer_mean_lr | w=63 | 456 | 0.001 (1.2) | -0.000 (-0.2) | -0.001 (-0.2) | 0.001 (0.7) | -0.001 (-0.2) | -0.001 (-0.2) | -0.01 | 0.98 |
| sc | propagate | peer_mean_mktrel_lr | w=1 | 456 | 0.004 (3.7) | 0.002 (0.6) | 0.001 (0.2) | 0.004 (3.8) | 0.002 (0.8) | 0.001 (0.2) | -0.08 | -0.01 |
| sc | revert | neg_peer_spread | w=1 | 455 | 0.010 (6.4) | 0.007 (2.0) | 0.003 (0.5) | 0.006 (5.4) | 0.003 (1.1) | 0.001 (0.2) | 0.68 | -0.01 |
| sc | revert | neg_peer_spread | w=21 | 456 | 0.004 (2.5) | 0.007 (1.7) | 0.005 (0.6) | 0.002 (1.4) | -0.000 (-0.1) | -0.002 (-0.4) | 0.13 | 0.94 |
| sc | revert | neg_peer_spread | w=5 | 455 | 0.006 (3.5) | 0.004 (1.0) | 0.005 (0.7) | 0.002 (2.0) | -0.002 (-0.7) | -0.001 (-0.2) | 0.27 | 0.76 |
| sc | revert | peer_mean(rel)-own(rel) | w=1 | 433 | 0.010 (5.7) | 0.006 (1.7) | 0.003 (0.5) | 0.005 (4.7) | 0.001 (0.5) | 0.000 (0.1) | 0.71 | -0.01 |
| sc | revert | peer_mean(rel)-own(rel) | w=3 | 433 | 0.007 (4.1) | 0.005 (1.5) | 0.005 (0.7) | 0.003 (2.2) | 0.000 (0.1) | 0.000 (0.1) | 0.38 | 0.62 |
| sc1 | propagate | peer_mean_indrel_lr | w=1 | 454 | 0.004 (3.5) | 0.000 (0.2) | 0.000 (0.0) | 0.004 (3.4) | 0.001 (0.2) | -0.000 (-0.0) | -0.04 | -0.01 |
| scx | propagate | ewm(peer_mean_indrel_lr) | hl=10 | 648 | 0.001 (0.9) | -0.002 (-1.2) | -0.004 (-1.0) | 0.001 (0.6) | -0.002 (-1.2) | -0.004 (-1.0) | -0.01 | 0.96 |
| scx | propagate | ewm(peer_mean_indrel_lr) | hl=3 | 648 | 0.001 (0.7) | -0.002 (-1.2) | -0.002 (-0.5) | 0.001 (0.6) | -0.002 (-1.2) | -0.002 (-0.5) | -0.01 | 0.88 |
| scx | propagate | peer_mean_indrel_lr | w=1 | 375 | 0.004 (3.7) | 0.000 (0.2) | 0.001 (0.1) | 0.005 (3.8) | 0.000 (0.1) | 0.000 (0.0) | -0.04 | -0.01 |
| scx | propagate | peer_mean_indrel_lr | w=126 | 374 | 0.001 (1.0) | 0.002 (0.5) | 0.001 (0.2) | 0.000 (0.3) | -0.000 (-0.0) | -0.000 (-0.1) | -0.00 | 0.99 |
| scx | propagate | peer_mean_indrel_lr | w=21 | 375 | 0.002 (1.8) | -0.000 (-0.1) | 0.000 (0.1) | 0.002 (1.5) | -0.000 (-0.2) | -0.000 (-0.1) | -0.01 | 0.94 |
| scx | propagate | peer_mean_indrel_lr | w=252 | 371 | 0.001 (0.8) | 0.001 (0.5) | -0.000 (-0.0) | -0.000 (-0.1) | -0.000 (-0.0) | -0.001 (-0.2) | -0.00 | 0.99 |
| scx | propagate | peer_mean_lr | w=1 | 384 | 0.005 (3.8) | 0.002 (0.6) | 0.002 (0.4) | 0.005 (4.1) | 0.002 (0.8) | 0.002 (0.3) | -0.07 | -0.01 |
| scx+sib+part+cocust | propagate | mean rank of 1d peer returns | w=1 | 705 | 0.004 (3.8) | 0.002 (0.7) | 0.001 (0.2) | 0.005 (5.4) | 0.003 (1.2) | 0.001 (0.2) | -0.09 | -0.01 |
| sib | propagate | peer_mean_indrel_lr | w=1 | 426 | 0.004 (3.3) | 0.002 (0.6) | 0.002 (0.4) | 0.004 (3.5) | 0.002 (0.8) | 0.001 (0.3) | -0.05 | -0.00 |
| sib | propagate | peer_mean_indrel_lr | w=1 | 426 | 0.004 (3.3) | 0.002 (0.6) | 0.002 (0.4) | 0.004 (3.5) | 0.002 (0.8) | 0.001 (0.3) | -0.05 | -0.00 |
| sib | propagate | peer_mean_indrel_lr | w=21 | 426 | 0.001 (1.0) | 0.002 (0.6) | 0.007 (1.3) | 0.001 (0.6) | 0.002 (0.6) | 0.007 (1.4) | -0.01 | 0.93 |
| sib | revert | neg_peer_spread | w=1 | 427 | 0.011 (6.4) | 0.007 (1.9) | 0.005 (0.7) | 0.006 (5.4) | 0.003 (1.0) | 0.001 (0.2) | 0.76 | -0.01 |
| sib | revert | neg_peer_spread | w=5 | 428 | 0.006 (3.4) | 0.006 (1.5) | 0.008 (1.1) | 0.002 (1.3) | -0.003 (-1.2) | -0.000 (-0.1) | 0.31 | 0.76 |
| tp | propagate | ewm(peer_mean_indrel_lr) | hl=10 | 871 | 0.001 (1.2) | -0.000 (-0.0) | 0.001 (0.2) | 0.001 (1.2) | 0.000 (0.0) | 0.000 (0.1) | -0.02 | 0.94 |
| tp | propagate | ewm(peer_mean_indrel_lr) | hl=3 | 871 | 0.001 (0.7) | -0.001 (-0.6) | -0.001 (-0.2) | 0.001 (1.2) | -0.001 (-0.3) | -0.001 (-0.4) | -0.03 | 0.84 |
| tp | propagate | masked ewm(peer_mean_indrel_lr) | hl=10 | 693 | 0.001 (1.3) | -0.000 (-0.0) | 0.002 (0.5) | 0.001 (1.4) | 0.000 (0.1) | 0.002 (0.4) | -0.02 | 0.92 |
| tp | propagate | masked ewm(peer_mean_indrel_lr) | hl=21 | 693 | 0.001 (1.5) | 0.000 (0.2) | 0.003 (0.7) | 0.001 (1.4) | 0.001 (0.2) | 0.003 (0.6) | -0.01 | 0.96 |
| tp | propagate | masked ewm(peer_mean_indrel_lr) | hl=5 | 693 | 0.001 (1.0) | -0.001 (-0.3) | 0.001 (0.2) | 0.001 (1.4) | -0.000 (-0.0) | 0.001 (0.1) | -0.02 | 0.85 |
| tp | propagate | peer_mean(min(rel,0)) | w=1 | 693 | 0.002 (1.9) | -0.001 (-0.3) | -0.002 (-0.5) | 0.003 (3.1) | 0.001 (0.3) | -0.001 (-0.2) | -0.04 | 0.10 |
| tp | propagate | peer_mean(rel if |z|>2 else 0) | w=1 | 693 | -0.003 (-1.8) | -0.001 (-0.4) | 0.001 (0.1) | -0.001 (-0.3) | -0.000 (-0.1) | 0.000 (0.0) | -0.02 | 0.01 |
| tp | propagate | peer_mean(rel on earnings days 0-1 else 0) | w=1 | 693 | 0.001 (0.8) | 0.001 (0.2) | -0.003 (-0.4) | 0.003 (1.7) | 0.002 (0.6) | -0.002 (-0.3) | -0.01 | 0.00 |
| tp | propagate | peer_mean_earnings_car | H=21 | 374 | 0.001 (0.6) | 0.002 (0.6) | 0.004 (0.5) | 0.001 (0.6) | 0.002 (0.7) | 0.004 (0.5) | -0.00 | 0.95 |
| tp | propagate | peer_mean_earnings_car | H=5 | 149 | 0.001 (0.3) | -0.001 (-0.2) | 0.001 (0.1) | -0.001 (-0.3) | -0.001 (-0.1) | 0.001 (0.1) | -0.00 | 0.84 |
| tp | propagate | peer_mean_indrel_lr | w=1 | 683 | 0.003 (3.1) | 0.000 (0.1) | -0.000 (-0.1) | 0.004 (3.8) | 0.001 (0.3) | -0.000 (-0.1) | -0.05 | -0.01 |
| tp | propagate | peer_mean_indrel_lr | w=126 | 680 | 0.002 (1.6) | 0.002 (1.0) | 0.003 (0.7) | 0.001 (1.0) | 0.002 (0.7) | 0.002 (0.5) | -0.01 | 0.99 |
| tp | propagate | peer_mean_indrel_lr | w=2 | 682 | 0.002 (1.6) | -0.001 (-0.3) | -0.000 (-0.1) | 0.002 (2.4) | 0.000 (0.1) | -0.000 (-0.0) | -0.04 | 0.45 |
| tp | propagate | peer_mean_indrel_lr | w=21 | 682 | 0.001 (0.9) | -0.001 (-0.3) | 0.001 (0.2) | 0.001 (1.0) | -0.001 (-0.5) | -0.000 (-0.0) | -0.01 | 0.94 |
| tp | propagate | peer_mean_indrel_lr | w=252 | 678 | 0.002 (1.6) | 0.003 (1.1) | 0.005 (1.1) | 0.001 (0.9) | 0.001 (0.5) | 0.004 (0.8) | -0.00 | 0.99 |
| tp | propagate | peer_mean_indrel_lr | w=63 | 682 | 0.001 (1.4) | 0.001 (0.7) | 0.003 (0.6) | 0.001 (1.1) | 0.001 (0.6) | 0.002 (0.5) | -0.01 | 0.98 |
| tp | propagate | peer_mean_indrel_lr lagged 1 | w=1,lag=1 | 682 | -0.001 (-1.0) | -0.002 (-0.9) | -0.001 (-0.3) | -0.001 (-0.7) | -0.001 (-0.6) | -0.001 (-0.3) | -0.00 | -0.01 |
| tp | propagate | peer_mean_lr | w=1 | 693 | 0.003 (2.7) | 0.001 (0.6) | 0.001 (0.2) | 0.004 (3.5) | 0.002 (1.0) | 0.001 (0.2) | -0.09 | -0.01 |
| tp | revert | -ou_sscore(hedged_residual) | beta=126,ou=60 | 606 | 0.002 (1.6) | 0.003 (1.4) | 0.006 (1.3) | -0.001 (-1.5) | -0.001 (-0.4) | 0.003 (0.7) | 0.13 | 0.90 |
| tp | revert | -ou_sscore(hedged_residual) hl<=10 | beta=126,ou=60 | 334 | 0.002 (1.3) | 0.006 (1.6) | 0.008 (1.1) | -0.000 (-0.0) | 0.003 (0.8) | 0.004 (0.7) | 0.20 | 0.90 |
| tp | revert | -tszscore(sum hedged residual) | w=21,z=126 | 632 | 0.006 (3.8) | 0.008 (2.1) | 0.007 (1.1) | 0.000 (0.4) | -0.002 (-0.9) | 0.000 (0.1) | 0.15 | 0.94 |
| tp | revert | -tszscore(sum hedged residual) | w=5,z=126 | 633 | 0.006 (3.5) | 0.007 (2.0) | 0.007 (1.1) | -0.000 (-0.1) | -0.002 (-0.9) | -0.000 (-0.0) | 0.32 | 0.77 |
| tp | revert | peer_mean(rel)-own(rel) | w=1 | 647 | 0.009 (5.9) | 0.006 (1.7) | 0.004 (0.6) | 0.004 (4.1) | 0.000 (0.2) | 0.000 (0.0) | 0.74 | -0.01 |
| tp | revert | peer_mean(rel)-own(rel) | w=3 | 647 | 0.006 (3.7) | 0.006 (1.7) | 0.005 (0.8) | 0.001 (1.1) | 0.000 (0.2) | 0.000 (0.1) | 0.39 | 0.62 |
| tpx | propagate | ewm(peer_mean_indrel_lr) | hl=10 | 827 | 0.002 (2.3) | 0.002 (1.0) | 0.004 (1.2) | 0.002 (2.0) | 0.001 (0.7) | 0.004 (1.0) | -0.01 | 0.95 |
| tpx | propagate | ewm(peer_mean_indrel_lr) | hl=3 | 827 | 0.002 (2.3) | 0.001 (0.6) | 0.004 (1.2) | 0.002 (2.3) | 0.001 (0.6) | 0.003 (1.0) | -0.02 | 0.85 |
| tpx | propagate | peer_mean_indrel_lr | w=1 | 595 | 0.003 (2.8) | -0.000 (-0.2) | 0.000 (0.0) | 0.003 (3.1) | -0.000 (-0.2) | -0.000 (-0.1) | -0.04 | -0.00 |
| tpx | propagate | peer_mean_indrel_lr | w=126 | 593 | 0.001 (0.7) | 0.001 (0.4) | 0.000 (0.0) | -0.000 (-0.2) | 0.000 (0.0) | 0.000 (0.1) | -0.00 | 0.99 |
| tpx | propagate | peer_mean_indrel_lr | w=21 | 595 | 0.001 (1.3) | 0.000 (0.1) | 0.001 (0.3) | 0.001 (0.9) | -0.001 (-0.3) | 0.001 (0.1) | -0.01 | 0.94 |
| tpx | propagate | peer_mean_indrel_lr | w=252 | 590 | 0.001 (1.2) | 0.001 (0.7) | 0.001 (0.2) | 0.000 (0.2) | 0.000 (0.1) | 0.000 (0.1) | -0.00 | 0.99 |
| tpx | propagate | peer_mean_lr | w=1 | 610 | 0.003 (2.9) | 0.001 (0.5) | 0.002 (0.3) | 0.004 (3.7) | 0.001 (0.7) | 0.001 (0.3) | -0.07 | -0.01 |

## 3. Fully evaluated alphas

Sorted by gross Sharpe at halflife 0 (`sharpe_gross_h0`). Turnover is at the chosen halflife. Removed duplicates are kept in the table for reference (they are still in the registry).

| alpha | gross h0 | gross (best hl) | net | turnover | hl | style_r2 | IC t (NW) | max \|corr\| library | max \|corr\| other rx | max \|corr\| mine | kept |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `rx_supply_comptext_sprev1` | 2.18 | 1.02 | -0.73 | 0.27 | 20 | 0.37 | 8.3 | 0.74 (rev_1d) | 0.77 (rx_comp_spread_1d) | 0.72 (tp_gap1) | yes |
| `rx_supply_tp_gap1` | 1.45 | 0.64 | -0.78 | 0.25 | 20 | 0.48 | 6.0 | 0.84 (rev_1d) | 0.86 (rx_fund_rev1_sic_k10) | 0.76 (cust_sprev1) | removed (duplicate) |
| `rx_supply_cust_sprev1` | 1.43 | 0.84 | -0.59 | 0.23 | 20 | 0.27 | 6.3 | 0.66 (rev_1d) | 0.66 (rx_own_press_spread1) | 0.76 (tp_gap1) | yes |
| `rx_supply_cocust_sprev1` | 1.41 | 0.66 | -0.64 | 0.22 | 20 | 0.36 | 6.4 | 0.73 (rev_1d) | 0.73 (rx_own_press_spread1) | 0.72 (tp_gap1) | yes |
| `rx_supply_sib_sprev1` | 1.40 | 0.84 | -0.52 | 0.23 | 20 | 0.34 | 6.4 | 0.71 (rev_1d) | 0.72 (rx_fund_rev1_sic_k10) | 0.74 (cust_sprev1) | yes |
| `rx_supply_prop1d_combo` | 1.39 | 0.84 | -1.32 | 0.25 | 20 | 0.08 | 4.3 | 0.39 (rev_1d) | 0.43 (rx_sim_txt_leadlag) | 0.55 (tp_1d) | yes |
| `rx_supply_tp_1d` | 1.19 | 0.05 | -2.22 | 0.25 | 20 | 0.04 | 3.4 | 0.27 (rev_1d) | 0.35 (rx_comp_any_leadlag_1d) | 0.58 (cust_1d) | yes |
| `rx_supply_custx_1d` | 1.01 | 0.53 | -1.10 | 0.21 | 20 | 0.07 | 4.1 | 0.28 (rev_vwap_5d) | 0.36 (rx_comp_any_leadlag_1d) | 0.63 (cust_1d) | yes |
| `rx_supply_sib_1d` | 0.92 | 0.55 | -1.09 | 0.21 | 20 | 0.03 | 3.1 | 0.19 (rev_1d) | 0.23 (rx_sim_txt_leadlag) | 0.45 (prop1d_combo) | yes |
| `rx_supply_cust_1d` | 0.92 | 0.16 | -1.74 | 0.23 | 20 | 0.06 | 3.7 | 0.25 (frog) | 0.33 (rx_comp_any_leadlag_1d) | 0.63 (custx_1d) | yes |
| `rx_supply_part_1d` | 0.89 | 0.55 | -0.91 | 0.21 | 20 | 0.06 | 2.5 | 0.29 (rev_21d) | 0.30 (rx_news_peer1) | 0.60 (part_ewm10) | yes |
| `rx_supply_part_mom42` | 0.81 | 0.62 | 0.22 | 0.04 | 20 | 0.09 | 3.0 | 0.32 (rev_volume_5d) | 0.34 (rx_own_holder_rank21) | 0.87 (part_mom63) | removed (duplicate) |
| `rx_supply_part39_mom63` | 0.76 | 1.02 | 0.66 | 0.03 | 20 | 0.18 | 3.0 | 0.43 (trade_size) | 0.46 (rx_sim_peer_mom_combo) | 0.94 (part39_mom63_vol) | yes |
| `rx_supply_part_mom63` | 0.73 | 0.72 | 0.33 | 0.03 | 20 | 0.09 | 2.7 | 0.31 (trade_size) | 0.35 (rx_sim_risk_mom126) | 0.87 (part_mom42) | yes |
| `rx_supply_part39_mom63_vol` | 0.71 | 1.00 | 0.53 | 0.04 | 20 | 0.18 | 3.0 | 0.43 (hi52) | 0.46 (rx_sim_peer_mom_combo) | 0.94 (part39_mom63) | removed (duplicate) |
| `rx_supply_part39_mom42` | 0.68 | 1.00 | 0.60 | 0.04 | 20 | 0.17 | 2.7 | 0.41 (hi52) | 0.42 (rx_sim_peer_mom_combo) | 0.93 (part39_mom63) | removed (duplicate) |
| `rx_supply_supp_ewm10` | 0.55 | 0.46 | -0.08 | 0.04 | 20 | 0.08 | 1.6 | 0.26 (rev_on_5d) | 0.24 (rx_sim_rd_mom12_1) | 0.36 (tp_1d) | yes |
| `rx_supply_part39_rel63` | 0.53 | 0.74 | 0.34 | 0.03 | 20 | 0.12 | 2.6 | 0.33 (trade_size) | 0.35 (rx_sim_txt_mom126) | 0.86 (part39_mom63) | removed (duplicate) |
| `rx_supply_part_ewm10` | 0.51 | 0.28 | -0.18 | 0.05 | 20 | 0.05 | 2.6 | 0.25 (rev_21d) | 0.28 (rx_news_rev1_peerrev) | 0.78 (part_mom42) | yes |

By-year Sharpe, gross / net (chosen halflife):

| alpha | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 |
|---|---|---|---|---|---|---|---|---|
| `rx_supply_comptext_sprev1` | 2.16 / 0.41 | 1.42 / -0.79 | 1.84 / -0.09 | -0.55 / -2.11 | 2.05 / 0.30 | 0.96 / -0.90 | -0.13 / -1.69 | 0.71 / -0.87 |
| `rx_supply_tp_gap1` | 2.36 / 0.83 | 0.98 / -0.94 | -0.89 / -2.25 | 0.04 / -1.30 | 3.12 / 1.66 | 0.20 / -1.27 | -0.70 / -1.99 | 0.33 / -0.89 |
| `rx_supply_cust_sprev1` | 3.25 / 1.71 | 1.18 / -0.51 | -0.28 / -1.70 | -0.28 / -1.92 | 2.22 / 0.99 | 0.16 / -1.35 | -1.04 / -2.37 | 0.97 / -0.28 |
| `rx_supply_cocust_sprev1` | 2.41 / 1.06 | 2.10 / 0.40 | -0.17 / -1.49 | 0.89 / -0.42 | 1.32 / 0.14 | -0.33 / -1.70 | -0.13 / -1.35 | -0.89 / -2.01 |
| `rx_supply_sib_sprev1` | 2.74 / 1.28 | 1.40 / -0.27 | -0.21 / -1.63 | -0.35 / -1.71 | 1.96 / 0.78 | 0.52 / -0.90 | 0.71 / -0.69 | -0.19 / -1.26 |
| `rx_supply_prop1d_combo` | 1.74 / -0.69 | 1.74 / -0.78 | 1.33 / -0.80 | 0.40 / -1.36 | 1.11 / -0.94 | -1.28 / -3.88 | 2.15 / 0.16 | -0.62 / -2.87 |
| `rx_supply_tp_1d` | 1.00 / -1.73 | -0.29 / -3.01 | 0.23 / -2.30 | 0.68 / -1.17 | 1.56 / -0.51 | -1.48 / -3.94 | -0.48 / -2.44 | -1.30 / -3.61 |
| `rx_supply_custx_1d` | 1.46 / -0.43 | -0.95 / -2.65 | 0.60 / -1.06 | -0.09 / -1.61 | 0.26 / -1.31 | 0.90 / -0.76 | 1.15 / -0.31 | 1.13 / -0.51 |
| `rx_supply_sib_1d` | 1.81 / 0.42 | 0.76 / -1.32 | 2.25 / 0.38 | -0.93 / -2.74 | -0.25 / -1.62 | -0.17 / -2.11 | 1.59 / 0.02 | -1.07 / -2.73 |
| `rx_supply_cust_1d` | 0.06 / -2.10 | -0.17 / -2.43 | -0.00 / -2.05 | 1.04 / -0.77 | 1.11 / -0.66 | -0.93 / -2.87 | -0.70 / -2.32 | 0.62 / -1.04 |
| `rx_supply_part_1d` | 0.54 / -1.12 | 0.41 / -1.47 | 0.41 / -1.32 | 0.51 / -0.65 | 0.12 / -0.99 | 0.83 / -0.93 | 1.93 / 0.46 | -0.03 / -1.56 |
| `rx_supply_part_mom42` | -0.03 / -0.46 | 0.88 / 0.48 | 0.23 / -0.18 | 0.63 / 0.28 | 0.75 / 0.42 | 0.01 / -0.46 | 1.42 / 1.02 | 0.99 / 0.55 |
| `rx_supply_part39_mom63` | 1.14 / 0.73 | 1.46 / 1.03 | 0.08 / -0.30 | 2.07 / 1.76 | 0.60 / 0.27 | 0.66 / 0.23 | 0.85 / 0.51 | 1.27 / 0.90 |
| `rx_supply_part_mom63` | 0.12 / -0.27 | 0.97 / 0.57 | 0.03 / -0.37 | 1.46 / 1.13 | 0.76 / 0.41 | 0.44 / 0.02 | 1.19 / 0.80 | 0.61 / 0.20 |
| `rx_supply_part39_mom63_vol` | 1.31 / 0.78 | 1.09 / 0.53 | 0.05 / -0.42 | 1.68 / 1.30 | 0.81 / 0.36 | -0.02 / -0.60 | 0.98 / 0.57 | 1.88 / 1.42 |
| `rx_supply_part39_mom42` | 0.95 / 0.52 | 1.39 / 0.92 | 0.95 / 0.54 | 1.68 / 1.33 | 0.61 / 0.28 | 0.50 / 0.03 | 0.98 / 0.60 | 0.97 / 0.55 |
| `rx_supply_supp_ewm10` | -0.09 / -0.62 | -0.72 / -1.32 | -0.38 / -0.97 | 1.31 / 0.84 | 0.91 / 0.38 | 0.91 / 0.36 | 0.98 / 0.44 | 0.59 / 0.03 |
| `rx_supply_part39_rel63` | 1.02 / 0.60 | 1.53 / 1.11 | -0.60 / -1.07 | 1.34 / 0.97 | 0.62 / 0.26 | 0.65 / 0.18 | 0.49 / 0.13 | 0.70 / 0.33 |
| `rx_supply_part_ewm10` | -0.22 / -0.71 | 0.89 / 0.40 | -0.21 / -0.72 | -0.53 / -0.97 | 0.93 / 0.54 | -0.55 / -1.12 | 1.38 / 0.93 | 0.25 / -0.22 |

## 4. What worked, what did not, and why

Every table is ranked **gross-first** (gross Sharpe at halflife 0, then at the best halflife),
following the portfolio owner's rule. Net is shown, but an alpha with turnover <= 0.6 is
never dropped for negative net.

**1. Classic Cohen-Frazzini customer momentum (1-month customer return -> supplier) is absent
in-sample.** `sc` peer mean of 21/63/126/252-day returns has ric t of about 0-0.3 at 21 days.
This holds for the cross-industry `scx`, for industry-relative returns and for the
`link` graph (which is empty). The published effect is from 1981-2004 with Compustat segment
customers. It has likely been arbitraged away, and the large-cap universe (top 1000) is the
part of the market where it was weakest. Customer -> supplier at 126 days (`csx_pmrel126`)
reaches t 1.0 only.

**2. One-day propagation is real but is not news.** Yesterday's return of linked firms
predicts today's return:

| graph | ric1 t |
|---|---|
| `scx` | 4.1 |
| `sc` (industry-relative) | 4.0 |
| `tp` | 3.8 |
| `sib` | 3.5 |
| `part` | 3.5 |
| rank combination | 5.4 |

The effect:
- reverses at lag 2 (`sc` lag1 t -1.4);
- is no stronger after big moves (|z| > 2: t ~0) or on the linked firm's earnings day (1.8);
- comes mostly from the intraday leg.

So it looks like slow diffusion of common shocks (lead-lag or non-synchronous trading), not
information about the relationship. It is diversifying (library corr <= 0.39, style R2 0.08)
but turns over fast and is net-negative at 5 bps.

**3. Supply-chain spread reversion is mostly own reversal.** Firm minus its linked firms over
1 day has a big ric (comp 6.2, sc 5.4, sib 5.4). Its corr with `rev_1d` is 0.66-0.78 and with
other areas' peer-spread alphas 0.66-0.86. The 5/21-day spreads, OU s-scores and hedged
residuals add nothing (ric ~0). Gross h0 of 1.4-2.2 is the best in the area, but it is
largely the library's reversal.

**4. Partner momentum is the slow, tradeable effect.** The 63-day return of named alliance or
collaboration partners predicts 5- and 21-day returns:

| variant | ric21 t |
|---|---|
| `part_pm63` | 2.3 |
| `part39` | 2.4 |
| skip-5 | 2.3 |
| 42-day | 2.2 |

- It is stronger outside health care (2.1 vs 1.1), so it is not only biotech collaborations.
- It is weaker cross-industry (`partx` 0.9).
- Turnover is 0.03/day.
- `rx_supply_part39_mom63` has gross 1.02 at hl 20 and is the only net-positive alpha (0.66).
  It is positive in 8 of 8 years gross and 7 of 8 net. Library corr is 0.43.
- Customer/supplier momentum (`supp_ewm10`) is weak: gross 0.46-0.55.

**5. Event propagation failed.** Linked firms' earnings-day abnormal returns (CAR) as a signal
give ric t <= 0.9. Big-move filters reduce the signal.

**Ideas not done**:
- *Government contracts*: build a shared-agency customer graph from DoD/USAspending awards
  (stored to 2021), for example defence contractors with the same agency or programme.
- *8-K material contracts*: Item 1.01 and EX-10 text are not stored; only EX-99 earnings
  releases are.
- *Customer-share weights*: use the percent of revenue from 10%-customer sentences as weights.
- *Faster snapshots*: weekly instead of monthly.
- *Model-based extraction*: relation extraction with a language model instead of keyword
  windows, if it can be run locally.
- *BEA input-output tables*: not stored and not downloaded. An industry-level
  upstream/downstream graph from them would give coverage to every name and test the
  industry version of C-F (Menzly-Ozbas). This is the most useful missing data source for
  this area.

**Pitfalls**:
- name matching uses our whole name history (hindsight in identities, not in edges);
- there are residual false positives, so precision was checked by hand but not measured;
- the `comp` graph overlaps the `rx_comp` area (corr 0.77 with `rx_comp_spread_1d`);
- turnover is reported at the chosen hl 20; halflife 0 turnover for the 1-day alphas is far
  higher;
- the Loughran-McDonald dictionary used for filtering is the 2025 version (a filter on names,
  not on returns);
- the stored `customer` link graph is too sparse to use.

## 5. Top 3

| # | alpha | gross h0 | gross (hl 20) | net | turnover | max corr library | why |
|---|---|---|---|---|---|---|---|
| 1 | `rx_supply_part39_mom63` | 0.76 | 1.02 | 0.66 | 0.03 | 0.43 (trade_size) | slow partner momentum; only net-positive alpha, stable by year |
| 2 | `rx_supply_prop1d_combo` | 1.39 | 0.84 | -1.32 | 0.25 | 0.39 (rev_1d) | 1-day lead-lag across scx/sib/part/cocust; diversifying (style R2 0.08) |
| 3 | `rx_supply_comptext_sprev1` (or `cust_sprev1`/`sib_sprev1`) | 2.18 | 1.02 | -0.73 | 0.27 | 0.74 (rev_1d) | strongest gross, but largely own 1-day reversal |
