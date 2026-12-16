# Data card: company links

*Facts about the data, for the ideation agent. Built from the code (`src/veyra/links/`, `src/veyra/research/relations.py` and the builders in `src/veyra/research/alphas/rx/`) and the clean tables on 2026-12-16.*

> **Coverage note.**
> - The stored edge files (section 1) were rebuilt for the top 2,000 on 2026-12-16.
> - The graphs built from filing text (customers in section 1; competitors, supply chain and text similarity in section 2) depend on the filing-text table. It currently covers about 1,600 companies a year (the companies ever in the top 1,000) and is being extended to the top 2,000.
> - The research-code graphs of section 2 haven't been built for the top 2,000 yet. Their sizes below come from the top-1,000 build and are marked so. That build's caches (`data/research/rx_*`) end in December 2021. They are rebuilt through 2023 for the top 2,000 after the current downloads ([decision 6](../decisions.md)).
> - **Text links for ranks 1,001-2,000.** Until the filing-text extension is complete, the text-built graphs barely reach the smaller half: its firms appear mostly as names in larger firms' filings, not as filers. Text was fetched only for companies ever in the old top 1,000, so the lower half is a biased sample. No text-graph alpha is tested before the extension finishes ([decision 3](../decisions.md)).
>
> Structure, fields and timing rules are final. Counts are approximate and will grow.

## General rules

- **A link is an edge** `src_id → dst_id` with a `weight`: "`dst` is a peer of `src`". Edges are directed rows; symmetric kinds list both directions.
- **Nodes** are securities that were ever universe members. When a graph is used on a session, both ends are restricted to that session's members.
- **Same company.** Two share classes of one company (same CIK) are never linked.
- **Decision time ([decision 1](../decisions.md)).** A score for session *t* is computed at 15:30 ET (12:30 on early closes) and filled at the close of *t*. An edge counts for *t* if it was public by 15:30 of *t* (`known` on or before *t*). Day *t*'s own prices, for the stock and its peers, come only from the 15:30 snapshot (see the [intraday card](intraday.md)): the open of *t*, the overnight return into it and the return from the close of *t*−1 to 15:30 are usable. Earlier sessions use full daily bars.
  - **Old one-day results used same-close timing.** The old `rx_` and `dx_` link ideas computed the score from session *t*'s close and filled at that same close. Their one-day results (`rx_*_1d`, `rx_*_rev1*`, `rx_news_peer1`, `rx_own_press_*1`, `rx_stat_lagbeta_*`) are not comparable with 15:30 timing.
- **When an edge becomes usable** (`known`): every edge table has `period` (the end of the data window the edge was built from) and `known` (the first session a 15:30 decision may use it). On session *t*, use the latest period whose `known` is on or before *t*. Never use `period`.
- **Staleness.** The toolkit drops a graph whose latest usable period is too old (`veyra.links.graph.MAX_AGE_DAYS`):
  - 45 days for SIC and news graphs;
  - 190 days for 13F ownership;
  - 550 days for TNIC, FIC and customers.
- **Hindsight in identities, not in values.** Several graphs match names, gvkeys or CUSIPs to our securities with dictionaries built on the full history:
  - company-name dictionaries for customers, competitors and the supply chain;
  - the gvkey-CIK bridge for Hoberg-Phillips data;
  - the CUSIP map for 13F.

  Who a name refers to uses hindsight; when the link was public does not.
- **Hindsight in the cleaning rules too.** The text graphs (2a, 2b) drop aliases by rules fitted on the whole history: the hand blacklists (`_supply_build.BLACKLIST`, `MANUAL_BLOCK`; `_comp_build.BAN`) were written by reading the most frequent matches over all years, and the common-word filters count how often a word is written in lower case over all scanned filings (`_supply_build.common_words`) or over a sample of 10-Ks from 2006, 2010, 2014 and 2018 (`_comp_build.word_stats`). No date or value leaks, but which links exist in early years is shaped by later filings.
- **What travels along links.** Linked firms' returns, volume and price-derived events come from the price card and are part of this cluster. Events from other sources (earnings, news events, analyst actions, insider trades) are cross-source.
- **Research window.** 2012-2023. Earlier data may be used for lookbacks. Nothing from 2024 on may be used.

## 1. The stored firm graph

**Files:** `clean/links/edges_<kind>.parquet`. Common columns: `src_id`, `dst_id`, `weight`, `period`, `known`, `rank` (1 = the source's heaviest edge in that period).

| Kind | How edges are formed | Rebuilt | `known` | History |
|---|---|---|---|---|
| `sic` | members sharing a 2-digit SIC; weight 0.5 / 0.75 / 1 for 2 / 3 / 4 shared digits | monthly, at universe formation | first session of the month | 2004-12 on |
| `news_bz` | Benzinga articles tagging both firms; an article with *n* mapped tickers (2 ≤ *n* ≤ 5) adds 1/(*n*−1) to each pair; summed over a trailing 12 months | monthly | the session after the month end | 2009-04 on |
| `news_massive` | the same from Massive news | monthly | the session after the month end | dense from 2021-04 |
| `own13f` | common 13F ownership (Antón-Polk 2014): sum over filers holding both of (V_fi + V_fj) / (MC_i + MC_j); only filers with at most 500 positions | quarterly | the 2nd session after the 45-day 13F deadline: 47-50 days after the quarter end | 2003-Q4 on |
| `tnic3` | Hoberg-Phillips TNIC-3: cosine similarity of 10-K business descriptions, minus the inclusion threshold | yearly | 1 July of the following year | years 2003-2023 |
| `fic` | Hoberg-Phillips fixed FIC-300 industries: same industry | yearly | 1 July of the following year | years 2003-2015 only |
| `customer` | 10-K major-customer disclosures (customers over 10% of revenue): supplier → customer; weight = % of revenue | per 10-K | the 10-K's acceptance session | 2004 on |

`supplier` is the `customer` file read the other way round (customer → its suppliers).

**Extra columns:**
- `sic`:
  - `level` (2, 3 or 4 shared digits), `sic_src`, `sic_dst`;
  - `tie`: the peer's 60-session median dollar volume, used to break ties;
  - `pit`: false when either code was carried forward or backfilled (6% of 2012-2023 edges; backfilled codes use hindsight).
- `news_bz`, `news_massive`:
  - `n_articles`: unweighted article count;
  - `pmi`: log of the pair weight over what chance would give;
  - `share`: the pair's share of the source's total weight;
  - `window_start`, `full_window`.
- `own13f`:
  - `cos`: cosine of the two ownership vectors;
  - `n_common`: number of common filers;
  - `mcap_proxy`: either end's market cap was estimated from 13F holdings. This is true of **all edges before 2009, about half in 2011, and 18-26% in 2012-2023**.
- `tnic3`:
  - `year`, `gvkey1`, `gvkey2`;
  - `shared_text`: score above 0.5, i.e. near-identical descriptions (parent and subsidiary, tracking stocks, or source errors). 0.03% of edges.
- `fic`: `year`, `fic` (the industry code).
- `customer`:
  - `customer` (the name as written), `percent`, `accn`;
  - `rule`: how the name matched, `exact` (83%), `prefix` or `tokens`;
  - `score`;
  - `pct_imputed`: the percent was missing and set to the 10% threshold (no edge in the current file).
- **Unmatched customers.** The edges hold only customers matched to our securities. The table behind them, `clean/sec/text/major_customers.parquet`, holds every disclosure: 8,173 rows from 10-Ks and 10-KTs, with `cik`, `accn`, `form`, `filed`, `known` (as the edges), `period`, `fiscal_year`, `customer` (as written), `pct` (percent of revenue), `combined` (the percent covers several customers together; 8% of rows), `section` and `sentence`. Of 7,170 distinct customer names checked (`clean/links/customer_matches.parquet`, field `status`), 2,968 matched a security, 3,894 matched nothing (private and foreign firms), 288 are not companies (governments, agencies, "Customer A") and 20 are ambiguous. So customer concentration, government dependence and the number of major customers can be measured for every filer with text, not only for matched pairs.

**Caps.** `news_*`, `own13f` and `tnic3` keep each source's 100 heaviest edges per period. `sic` keeps every same-SIC2 pair.

**Coverage on the top 2,000** (share of members with at least one member peer, first session of each year; median member peers per name among those with any):

| Kind | 2012 | 2014 | 2016 | 2018 | 2020 | 2022 | 2023 | Median peers, 2013-2023 |
|---|---|---|---|---|---|---|---|---|
| `sic` | 0.90 | 0.91 | 0.94 | 0.94 | 0.94 | 0.94 | 0.94 | 74-81 |
| `news_bz` | 0.94 | 0.89 | 0.89 | 0.77 | 0.62 | 0.75 | 0.80 | 6-9 |
| `news_massive` | 0 | 0 | 0 | 0.01 | 0.02 | 0.95 | 0.98 | 27-34 (2022-2023) |
| `own13f` | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 87-91 |
| `tnic3` | 0.79 | 0.81 | 0.84 | 0.86 | 0.86 | 0.83 | 0.85 | 16-21 |
| `fic` | 0.83 | 0.84 | 0.87 | 0.85 | 0 | 0 | 0 | 20-22 |

**Caveats per kind:**
- **`news_bz`** coverage dips in 2018-2021 (0.62-0.68 in 2019-2021). Benzinga's ticker lists are each article's current version (edits after 2012 are rare).
- **`news_massive`** is usable in the research window only from 2022: Massive's archive is nearly empty before April 2021.
- **Massive's per-ticker `sentiment` is unusable.** It is null for every article before 2024-07-02 (checked on `clean/news/massive_article_tickers.parquet`), so a signed co-mention graph from it cannot be built in 2012-2023.
- **`own13f`** is nearly complete: almost every pair of stocks shares some active holder, so weights matter more than whether an edge exists.
- **`tnic3`:**
  - TNIC year *t* is built from 10-Ks for fiscal years ending in *t*, so it is usable only from July of *t*+1. In the research window the latest usable year is 2022, from July 2023.
  - Hoberg and Phillips re-estimate the library with each release, so old years are the current vintage, not as first posted.
  - 14-21% of members have no TNIC peer, e.g. no Compustat/CRSP record that year, or no peer above the threshold.
- **`fic`** stops with year 2015. It goes stale in early 2018, so it covers 2012-2017 only.
- **`customer`** is very sparse: 2,663 edges in all, falling from about 150 new edges a year in 2004-2009 to about 75-85 in 2021-2023.
  - On a given in-sample day only **57-89 member suppliers** (44-57 member customers) have an edge from a 10-K filed in the last 15 months.
  - Read it per supplier (each supplier's latest 10-K, `relations.from_edges(..., per_source=True)`). `graph.neighbors` and `relations.from_links` treat each period as a full snapshot and return only 1-3 names a day for this kind.

**Overlap between kinds** (top 1,000, top-10 peer sets on 2014-01-02, `clean/links/report.md`):
- **Different kinds find different peers.** The Jaccard overlap of top-10 sets is 0.17 between SIC and TNIC, 0.10 between SIC and Benzinga news, and 0.02 or less between 13F ownership and any other kind.
- **Share of top-10 peers in the source's own 2-digit SIC:**

| Kind | Same SIC2 |
|---|---|
| TNIC | 60% |
| FIC | 56% |
| Benzinga news | 27% |
| 13F ownership | 8% |

`veyra.links.graph.combined` blends kinds after normalising each one's weights per source.

## 2. Graphs built by the research code

These graphs are built on demand by the relationship-alpha builders in `src/veyra/research/alphas/rx/`.

**Caches.** The disk caches are per universe and per panel end, `data/research/u2000/rx_<name>_2023-12-31/`:
- they hold only data known up to the panel end;
- a cache built for another universe size or window is never read;
- for the top 2,000 they haven't been built yet.

**Sizes** below are in-sample averages from the top-1,000 build (universe members only).

### 2a. Competitors named in 10-Ks (`_comp_build.py`, cache `rx_comp`)

- **Source:** Items 1 (business) and 1A (risk factors) of every 10-K filed by our companies.
- **Name matching:** every run of capitalised words is matched against an alias dictionary of every name our securities carried:
  - the full name;
  - a short form with generic trailing words dropped ("Cisco");
  - the ticker, when it is the name's initials and 3+ letters ("IBM").

  Common-word aliases, ambiguous aliases and self-mentions are dropped.
- **Context of each mention:**
  - `sent`: a sentence about competition;
  - `list`: the bullets following such a sentence;
  - `block`: under a "Competition" heading;
  - `other`: anywhere else.

  In the top-1,000 build, about a third of mention rows are in a competition context and the rest are `other`.
- **Edges:** filer → named company; weight = number of sentences naming it.
- **Timing:** `known` is the 10-K's acceptance session. Each filer keeps the edges of its latest 10-K, dropped 450 days after filing. Snapshots are weekly.
- **Variants:**
  - `comp`: *i* names *j*;
  - the transpose: *j* is named by *i*;
  - `sym`: either direction;
  - `mut`: both name each other;
  - cross-industry or same-industry only;
  - `any`: named anywhere.

| Graph (top 1,000) | Names with a peer per day | Mean degree |
|---|---|---|
| `comp` (names) | 433 | 4.1 |
| named by | 535 | 3.3 |
| `sym` | 683 | 4.6 |
| `mut` | 205 | 1.8 |
| any mention | 789 | 6.2 |

- **Mega-caps dominate.** Large tech and pharma firms are named by the most filers, so peer means lean on a few names.
- **Mention table** (`rx_comp/mentions.parquet`): one row per 10-K × named security × context, about 203k rows in the top-1,000 build (filings known 2004-01 to 2021-12). Fields: `accn`, `cik`, `src_id` (filer), `dst_id` and `dst_company` (named firm), `alias` (the alias that matched), `known`, `period` (fiscal period), `form`, `ctx` (0 `sent`, 1 `list`, 2 `block`, 3 `other`), `n_comp` (sentences naming it in a competition context), `n_all` (all sentences naming it), `n_lines`, `sections` (`1`, `1A` or `1,1A`). In that build 25% of rows are `sent`, 3% `list`, 5% `block` and 67% `other`.

### 2b. Supply chain and partners from filing text (`_supply_build.py`, cache `rx_supply`)

- **Source:**
  - 10-K Items 1, 1A and 7;
  - 10-Q MD&A and risk factors.
- **Sentence classes:** a sentence is scanned when it has a keyword of one of four classes:
  - customer: customer, client, sales to, distributor, OEM, ...;
  - supplier: supplier, vendor, sole source, purchased from, foundry, ...;
  - partner: partner, alliance, collaboration, joint venture, co-promote;
  - competitor: compete, rival.
- **Name matching:** capitalised names in those sentences are matched to our companies with an alias dictionary, as in 2a.
- **Snapshots:** monthly. Each holds every pair named in a filing known in the last 15 months; weight = number of distinct filings. A snapshot is usable from its `known` for up to 60 days.
- **Relations:**
  - `sc`: supplier → its customers (customer mentions, plus supplier mentions reversed);
  - `cs`: the transpose;
  - `part`: partners, symmetric (also with a 39-month window, `part39`);
  - `tp`: all trading partners;
  - `comp`: competitors, a by-product of the same scan;
  - `x` suffix: only pairs in different 2-digit SICs.
- **Second-degree graphs:**
  - `sib`: co-suppliers, i.e. suppliers of a common customer;
  - `cocust`: co-customers, i.e. customers of a common supplier;
  - hubs with more than 40 links are skipped; weight = sum of 1/(degree − 1).

| Graph (top 1,000) | Edges per day | Names with a peer |
|---|---|---|
| `sc` | 1,277 | 456 |
| `cs` | 1,277 | 406 |
| `part` | 928 | 382 |
| `tp` | 3,094 | 693 |
| `sib` | 5,245 | 429 |
| `cocust` | 6,076 | 445 |
| `comp` | 2,571 | 643 |

- **Mention table** (`rx_supply/resolved.parquet`): one row per mention, about 330k rows in the top-1,000 build (filings known 2004-01 to 2021-12). Fields:
  - `cik`, `accn`, `form_type` (10-K or 10-Q), `known`, `section` (10-K `1`, `1A`, `7`; 10-Q `I-2` MD&A, `II-1A` risk factors), `sid` (sentence number within the section);
  - `src_id` (filer), `dst_id` and `company` (named firm), `key` (the alias), `kind` (full name or leading words), `common` (the alias is a common word, kept only in a sentence naming two other companies);
  - `cls` (class of the nearest keyword: `c`, `s`, `p`, `k`), `rel` (what the named firm is to the filer: `cust` 30%, `supp` 12%, `part` 24%, `comp` 34%), `flags` (every keyword class in the sentence), `single` (only one class in the sentence; 89% of rows);
  - `pct`: true if the sentence contains "%" or "percent" (8% of rows). A flag only; the number is not parsed;
  - `snippet`: up to 120 characters either side of the name's position, 240 at most. The keyword that triggered the scan is not stored and may lie outside the snippet.
- Rows by section: 10-K Item 1 36%, Item 1A 14%, Item 7 10%; 10-Q MD&A 22%, risk factors 19%.

### 2c. 10-K text similarity (`_sim_build.py`, cache `rx_sim`)

- **Our own monthly TNIC-like graph.** At every month end, each company's latest 10-K known by then (at most 15 months old) enters.
  - Words come from Items 1 or 1A, or the R&D and technology paragraphs of Item 1.
  - Document frequencies come from that month's cross-section only (words in at least 3 and at most 25% of documents).
  - Weights are tf-idf.
  - Each company keeps its 60 most cosine-similar companies.
  - Edges are `known` at the month end.
- **Kinds:**
  - `bus`: business description;
  - `busbin`: word presence only, Hoberg-Phillips style;
  - `risk`: risk factors;
  - `rd`: technology paragraphs, a cheap proxy for technology links.
- **Out-of-industry option.** A graph can keep only peers outside the source's 2- or 3-digit SIC.
- **First graph: month end 2009-12** (`_sim_build.FIRST_MONTH`). There are no `rx_sim` edges before December 2009, although the filing text starts in 2004. Lookbacks over graph history lose 2009-2011.
- **Which document is in force:** `rx_sim/docs.parquet` (`cik`, `accn`, `known`, `doc`) lists every 10-K that entered, so the month a firm's document changed can be read from it.
- **Coverage:** about 897 names a day (top 1,000).
- **Compared with TNIC-3:** no July lag, monthly updates, and it reaches past 2023.
- **Pseudo-conglomerates** (Cohen-Lou without segment data):
  - every 21 sessions, each member's trailing 252-session market-residual returns are regressed, with non-negative weights, on leave-one-out SIC2 industry portfolios;
  - the weights describe which industries the firm behaves like.

### 2d. Common ownership and shared blockholders (`_own_build.py`, cache `rx_own`)

- **Positions:** 13F positions of both eras (text filings to 2013-Q1, XML after). Each quarter is public on its snapshot date, the 2nd session after the 45-day deadline.
- **Only ever-member securities are kept.** `rx_own/positions.parquet` stores a filer's positions only in securities that were ever universe members. `rx_own/filers.parquet` keeps, per filer and quarter, `npos` (positions over all securities), `aum` (the reported total), `hhi` (Herfindahl of weights) and `turnover`. So a holder's AUM is complete, but its book's return or implied flow from the cached positions covers only part of the portfolio. There is no "share of AUM covered" column; it can be computed as the sum of cached `value` over `aum`.
- **Filer classes:**
  - `active`: at most 500 positions;
  - `passive`: over 1,000 positions;
  - `all`;
  - active filers split at the median turnover (`hiturn` / `loturn`) and at the median concentration (`conc` / `diffuse`).
- **Stock × stock matrices per class:**
  - `fcap`: Antón-Polk connectedness;
  - `cos`: cosine of ownership vectors;
  - `ncom`: number of common holders;
  - `press`: holder-portfolio exposure, A_ij = Σ_f (V_fi / MC_i)(V_fj / AUM_f). A stock's peers are its holders' other positions, weighted by how much of the stock each holder owns and how big the peer is in that holder's portfolio.
- **Timing:** a quarter's matrix applies from its snapshot until the next quarter's, for at most 130 sessions.
- **Density:** about 99% of top-1,000 pairs share an active holder, so the co-holding graphs are nearly complete. Use top-*k* cuts or weights.
- **Shared 5% blockholders** (13D/13G):
  - built at each month end and `known` the next session;
  - a block is live if its holder's latest filing known by then reports at least 5% and is at most 400 days old;
  - holders with more than 100 live blocks are left out;
  - weight = Σ √(pct_i · pct_j) / (the holder's number of blocks);
  - about 570 names per session have a peer, with mean degree 32 (top 1,000).
- **Overlap:** the institutional-holdings cluster covers ownership signals themselves. Here the interest is in what travels along the ownership links.

### 2e. News co-mentions, research version (`_news_build.py`, in memory)

- **Source:** Benzinga only; Massive is too thin before 2021.
- **Edges:** built at month ends from 2010-01 and used from the next session. Parameters:
  - trailing window: 12 or 24 months, optionally with a half-life;
  - maximum tickers per article: 3 or 5;
  - minimum article count;
  - weight by article weight or by PMI;
  - peers kept per name: 10-25;
  - optionally without same-SIC2 pairs.
- **Also:** a per-session count of articles naming each firm (`_news_build.news_counts`), from `clean/benzinga/news_tickers.parquet` (`id`, `security_id`, `known`, `n_tickers`).
- **What is in scope here.** Article counts are attention measures and the raw material of the co-mention graph, so this cluster may use them: to build and weight graphs, to measure a firm's or a pair's attention, and as conditioners. An idea whose signal is a peer's article *as an event* (news about *j* on day *t* moves *i*) overlaps with the news cluster: mark it so it isn't tested twice. Anything about what an article says (channels, text, tone) is cross-source (section 4).

### 2f. Price-learned graphs (`_stat_build.py`, computed from the panel)

Rebuilt every 21 sessions from the trailing 252 sessions, and applied unchanged until the next rebuild:
- **correlation peers:** each member's 10 most correlated members (`relations.corr_graph`);
- **lead-lag:** follower → leader with the largest corr(r_i,t, r_j,t−1), or the largest asymmetry between the two directions, optionally within the same SIC;
- **cointegrated pairs:** within-SIC2 Engle-Granger pairs (ADF t ≤ −2.86, half-life 1-40 days), up to 5 per stock;
- **lag betas** (Dimson): a stock's sensitivity to yesterday's market, industry or peer return;
- **PCA residuals:** 15 statistical factors.

Pure price graphs are also the price agent PX-A's territory. Here they matter as a benchmark for, or a filter on, the economic graphs.

### 2g. Fundamental, macro and style similarity (`_fund_build.py`)

- **Rebuilt** every 21 sessions from data known at the rebuild.
- **Peers:** each name's *k* nearest members in a ranked feature space:
  - point-in-time fundamentals: debt structure, liquidity, tangibility, margins, profitability, growth, capex, R&D, size, book-to-market;
  - optionally, betas of residual returns over the previous 252 sessions on the 10-year yield, the 10y-2y slope, the Baa credit spread, oil and the dollar;
  - optionally, Barra-style exposures.
- **Scope:** all members, same SIC2 only, or other SIC2 only. Weight = exp(−distance / median distance).
- **Not industry in disguise:** about 73% of fundamental neighbours sit in a different 2-digit SIC.

## 3. Tools for using a graph

`src/veyra/research/relations.py` lays any of these graphs on the research panel, point in time:
- **builders:**
  - `from_links`: stored kinds;
  - `from_edges`: any edge table, with `per_source=True` for per-filing graphs;
  - `from_rows`: graphs rebuilt from the panel.
- **combinators:** `union`, `intersect`, `filter_graph` (e.g. keep or drop same-industry edges) and `topk_graph`.
- **peer aggregates:** `peer_mean` (weighted mean over peers with data), `peer_count`, `peer_spread` (own minus peer return), `hedged_residual` (own return less a rolling-beta-hedged peer return), `ts_zscore`, `ou_sscore`, `event_window`.

Any per-stock panel (returns, volume, a price-derived event) can be averaged over a graph's peers.

## 4. Also available to this cluster

From the price card:
- daily returns (market-residual returns are the usual input), volume, dollar volume and the overnight/intraday split;
- day *t*'s 15:30 snapshot for every stock (price, return from the close of *t*−1, partial-session volume; [intraday card](intraday.md)), so a one-day link idea can use the peers' move up to 15:30 on *t*;
- 2-digit SIC industry;
- point-in-time market cap, for weighting peers by size.

Events derivable from prices (return shocks, volume shocks, gaps, 52-week highs) may travel along links within this cluster. Events from other sources need a cross-source idea:
- earnings announcements and surprises;
- news events defined by what an article says (channels, text); plain article counts are in scope (section 2e);
- analyst actions;
- insider trades;
- short interest;
- 8-K items.

## 5. Open questions

- **Coverage of the research graphs on the top 2,000** is unknown until they are rebuilt (decision 6). Small stocks have fewer articles and fewer 13F holders with at most 500 positions, so `press`, shared-blockholder and research-news coverage in ranks 1,001-2,000 may be well below the top-1,000 figures above.
- **`mcap_proxy` in the research builder.** The stored `own13f` edges carry the flag (18-26% of 2012-2023 edges); whether `_own_build` should carry it too is not settled.
- **Ticker order in Benzinga articles** does not mark the main subject (see the news card), so subject and bystander can't be told apart from the ticker list.
