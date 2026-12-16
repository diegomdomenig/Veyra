# Cluster brief: fundamentals (XBRL statements)

*Fundamentals cover about 70 line items, every filed vintage, segments and share counts. One agent would drift toward the familiar quality and value factors, which did poorly in the old library, and leave the rest unexplored. So this cluster is split across **three ideation agents**. They share the data card and this brief; each takes one focus below and writes its own file. Read the shared instructions and the data card first.*

| Agent | Focus | Output file | ID prefix |
|---|---|---|---|
| FU-Q | Levels: profitability, quality, value, balance-sheet strength | `docs/alpha_research/ideas/fu_levels.md` | `FQ` |
| FU-C | Changes: growth, surprises, accruals, investment, items that arrive with the 10-Q | `docs/alpha_research/ideas/fu_changes.md` | `FC` |
| FU-S | Structure and actions: segments, share counts, payout and financing, M&A, how firms report | `docs/alpha_research/ideas/fu_structure.md` | `FS` |

*If the cluster is run as one agent instead, it covers all three foci and writes `docs/alpha_research/ideas/fundamentals.md` with prefix `FU`.*

Stay in your focus. If an idea clearly belongs to another focus, list it briefly at the end under **"For another fundamentals agent"** instead of developing it. Earnings-release ideas built on Benzinga consensus belong to the earnings agent; ideas built on the XBRL quarters (including `eps_sue` and `revenue_sue`) are yours.

## What this data is good for

Statements describe what a business is: how profitable, how fast it grows, how it funds itself, what it owns and owes. They change once a quarter and arrive 1-3 months after the period ends. So most ideas here are slow, over 3-12 months. Two features of our data make faster and less common ideas possible:

- **Exact dates.** We know the day each number became public: the release for headline earnings, the 10-Q or 10-K for everything else. The cash-flow statement, balance sheet and notes reach the market days to weeks after the headline numbers. That gap is a short event window.
- **Every vintage.** We keep each filing's version of each number, so restatements, revisions of comparatives and changes in how a firm tags its numbers are visible and dated.

The top 2,000 adds 1,000 smaller firms. They are less followed, which is where accounting anomalies have usually been stronger.

## Questions to start from, per focus

These are starting points, not a checklist.

**FU-Q: levels (mostly 3-12 months)**
- **Which profitability?** Gross profit, operating profit, cash-based operating profit, all scaled by assets, equity or sales. Which still work after charging stock compensation, capitalising R&D, or adding back lease costs (ASC 842 from 2019)?
- **Quality beyond profitability:**
  - stability of margins and returns over 8-12 quarters;
  - earnings that are backed by cash;
  - safety: leverage, interest coverage, distress scores;
  - payout;
  - composites such as Piotroski's F-score, Mohanram's G-score for growth firms, quality-minus-junk.

  Which parts add to plain profitability?
- **Is value dead or mismeasured?** Book-to-price adjusted for intangibles (capitalised R&D and part of SG&A, goodwill removed), earnings and cash-flow yields, enterprise-value multiples. Value within industries versus across them. Value conditioned on quality, to avoid value traps.
- **Tax as a lens on earnings quality:** cash tax rate, book-tax gaps, valuation allowances, uncertain tax positions.
- **Balance-sheet structure:** net operating assets, cash holdings, intangibles and goodwill as a share of assets, lease and pension obligations, debt due soon against cash.
- **Peer-relative levels:** distance from the industry's best margin or return, rank within a peer group built from fundamentals rather than SIC codes. Say how the peer group is built point in time.
- **Conditioners:** do quality or balance-sheet strength change how strongly short-horizon reversal, momentum or event signals work?

**FU-C: changes (days to 6 months)**
- **Fundamental momentum.** Which changes carry drift?
  - margin changes;
  - acceleration (the change in growth);
  - year-on-year against sequential changes;
  - how many line items improve together (breadth);
  - whether revenue and margins agree.

  How should a change be scaled: by its own history, by assets, by peers?
- **Numbers that arrive with the 10-Q, after the release:** cash flow, accruals, inventories, receivables, payables, deferred revenue, tax, stock compensation. Which of them surprise the market on the 10-Q date, given what the release already showed? This is a days-to-weeks window.
- **Accruals,** in parts: working-capital accruals, changes in net operating assets, receivables growing faster than sales, inventory build by stage (raw materials, work in progress, finished goods), payables stretched. When does an accrual reverse?
- **Investment:** asset growth, capex against depreciation, R&D growth, acquisitions against organic growth. Does it matter how the investment was funded?
- **Cost behaviour:** costs that don't fall with sales (stickiness), R&D or SG&A cut to make a quarter, tax rate swings.
- **Seasonality and fiscal Q4:** firms that always do well in the same fiscal quarter; Q4 true-ups, since Q4 is derived as the year minus three quarters. Fiscal Q4 `eps_q`, `revenue_q` and `net_income_q` are dated by the release like other quarters (82% of fiscal Q4s), a median 8-9 days before the 10-K.
- **Changes against peers:** the firm's change minus its industry's change in the same quarter. Early reporters' numbers as a nowcast for late reporters in the same industry.

**FU-S: structure, capital actions and reporting behaviour (weeks to 12 months)**
- **Segments:**
  - diversification: number of segments, concentration;
  - spread of growth across segments;
  - sum-of-the-parts against pure-play peers;
  - a segment that grows faster than the whole;
  - resegmentation: a change in the names or number of segments;
  - product and service mix from 2018;
  - major-customer concentration.

  Remember segments cover only the top-1,000 companies for now.
- **Share counts:**
  - net issuance;
  - buybacks actually executed against authorisations left;
  - buybacks in shares against dollars, giving an implied average price;
  - dilution from stock pay and option exercises.

  The cover-page count is dated after the quarter end, so its change from the balance-sheet count shows buybacks or issuance in the weeks after the quarter.
- **Payout and financing:** dividend growth and cuts from cash paid, payout not funded by free cash flow, debt issued and repaid, maturity walls, implied interest rate (interest expense over debt) and refinancing risk when rates rose in 2022-2023, cash runway.
- **M&A and write-downs:** acquisitions paid, goodwill growth, impairments and restructuring as events, and the firms likely to take them.
- **Reporting behaviour:**
  - restatements visible in later vintages;
  - amendments (10-K/A, 10-Q/A);
  - comparatives that change quietly;
  - changes of fiscal year (10-KT);
  - filing later than usual;
  - switching tags;
  - rounding and digit patterns.

  These say something about management and about information risk.

## Pitfalls specific to this data

- **Timing.** Scores are computed at 15:30 and filled at the close ([decision 1](../decisions.md)). Use `avail`. Only `eps_q`, `revenue_q`, `net_income_q`, `eps_sue` and `revenue_sue` are dated by the release; `_ttm` items and everything else wait for the 10-Q or 10-K. Date any combination by its latest input.
- **Missing is not zero.** Event and payment items are often tagged only when non-zero. Say how a thesis treats missing values, and don't let "missing" become a hidden signal by accident.
- **Annual-only items.** Tax notes, debt maturities and some cash items come once a year. Use `_ttm` and expect yearly steps.
- **Different fiscal calendars.** On any date, firms' latest quarters end in different months and have different ages. Consider the age of the information, not just its value.
- **Financial firms.** Banks and insurers lack many items and have balance sheets of a different nature. Say whether a thesis excludes them or treats them separately.
- **Accounting changes:** ASC 606 (2018), ASC 842 (2019), restricted cash in cash (2018), the 2017 tax act, and the 2017-2018 updates that recast `cfo` and `op_income` comparatives (ASU 2016-09, 2016-15, 2016-18, 2017-07). A change measured across one of these can be an artefact. There is no adoption flag; the card says how to infer the date.
- **Mixed concepts in some items.** `lt_debt` includes the current portion for about a fifth of values (the `LongTermDebt` tag); `sga` is one tag and may or may not include R&D; `ppe` loses firms that switched to the finance-lease PP&E tag from 2019. See the card's "Which tag wins".
- **Splits.** First-reported EPS and share counts are in the share basis of their date. Adjust before comparing across a split.
- **Ratios with small or negative denominators** (equity, earnings, pretax income) blow up. Rank, winsorise, or use a safe denominator, and say which.
- **Known factors are everywhere here:** value, profitability, investment, accruals, net issuance, post-earnings drift. Name the closest one and say what is new.

## How the old library did here

Old results were for the top 1,000, in-sample 2012-2019. "Best gross" is the best variant's gross Sharpe; "Median gross" is the median over its variants. Read them as a rough map, not a target.

- **Strongest, but mostly not pure fundamentals.**
  - Peer-return ideas on fundamental-similarity peer graphs (`rx_fund_*`): reversal versions about 1.2-1.7, momentum versions 0.5-0.9. They are price signals on fundamentally built peer groups.
  - The geographic-segment idea (`dx_geo_segment_mom`, 2.01) weighted foreign market returns by where firms sell.
  - `dx_rev_material_mask_fund` (1.77) combined several sources.
- **Best pure statement ideas, about 0.8-1.1:**
  - profitability after stock compensation (1.10);
  - cash-based operating profitability (1.08);
  - the cash-flow surprise when the 10-Q arrives (0.97);
  - accruals (0.92);
  - tax expense as an earnings signal (0.88);
  - quiet restatements (0.83).
- **Middling, about 0.5-0.75:** earnings and revenue acceleration (0.74), acquired against organic growth (0.72), buyback execution (0.71), receivables shocks (0.58), gross profitability (0.55).
- **Weak or negative:**
  - classic value (composite −0.10, EBIT/EV −0.12);
  - asset growth (−0.14);
  - change in ROA (−0.11) and ROE (0.09);
  - XBRL-based SUE alone (0.24);
  - net issuance (0.22).

  Most of the "accounting mechanism" ideas were 0.0-0.45: deferred revenue, cost stickiness, cash conversion cycle, reserve releases, pensions and leases, debt maturities.

The old tests covered only the top 1,000 and 2012-2019. The smaller half of the new universe and the 2020-2023 years may change the picture.

### The 73 old ideas that used financial statements data

| Old idea | What it tested | Other data | Horizon | Best gross | Median gross | Variants |
|---|---|---|---|---|---|---|
| `dx_geo_segment_mom` | foreign markets weighted by where the firm sells | Macro, rates & ETFs | 1-3m | 2.01 | 1.28 | 6 |
| `dx_rev_material_mask_fund` | Reversal x materiality | Peer & link graphs, News, LLM scores, SEC filings & text | 1d | 1.77 | 1.56 | 6 |
| `rx_fund_revmom_k25_xown` | Lead-lag and information propagation | Peer & link graphs | 1-4w | 1.73 | 1.73 | 1 |
| `rx_fund_rev1_style` | Lead-lag and information propagation | Peer & link graphs | 1-5d | 1.66 | 1.66 | 1 |
| `rx_fund_rev1_ops` | Lead-lag and information propagation | Peer & link graphs | 1-5d | 1.60 | 1.60 | 1 |
| `rx_fund_revmom_fm_xown` | Lead-lag and information propagation | Peer & link graphs | 1-4w | 1.60 | 1.60 | 1 |
| `rx_fund_revmom_k25` | Lead-lag and information propagation | Peer & link graphs | 1-4w | 1.59 | 1.59 | 1 |
| `rx_fund_revmom_fm` | Lead-lag and information propagation | Peer & link graphs | 1-4w | 1.58 | 1.58 | 1 |
| `rx_fund_rev2_k50` | Lead-lag and information propagation | Peer & link graphs | 1-5d | 1.28 | 1.28 | 1 |
| `rx_fund_rev2_k25_xown` | Lead-lag and information propagation | Peer & link graphs | 1-5d | 1.23 | 1.23 | 1 |
| `rx_fund_rev1_ops_xown` | Lead-lag and information propagation | Peer & link graphs | 1-5d | 1.21 | 1.21 | 1 |
| `dx_sbc_adjusted_quality` | profitability after stock compensation |  | 6-12m | 1.10 | 1.06 | 6 |
| `cash_prof` | Cash-based operating profitability |  | 6-12m | 1.08 | 1.08 | 1 |
| `dx_cfo_surprise_10q` | the cash-flow statement arrives later |  | 2m | 0.97 | 0.75 | 6 |
| `accruals` | Accruals only: minus (TTM net income − TTM operating cash flow) over average assets. The old label said "+ net operating assets"; the code has no NOA term. |  | 6-12m | 0.92 | 0.92 | 1 |
| `dx_cfo_surprise_late10q` | the cash-flow statement arrives later + Drift x concurrent 10-Q | Earnings calendar & estimates | 2m | 0.92 | 0.45 | 6 |
| `dx_tax_surprise` | tax expense as a second earnings signal |  | 1-3m | 0.88 | 0.41 | 6 |
| `rx_fund_pmom12_1_fm_xown` | Lead-lag and information propagation | Peer & link graphs | 1m | 0.87 | 0.87 | 1 |
| `rx_fund_pmom12_1_fm` | Lead-lag and information propagation | Peer & link graphs | 1m | 0.85 | 0.85 | 1 |
| `dx_stealth_restatement` | prior-period numbers that change quietly | SEC filings & text | 6m | 0.83 | 0.38 | 6 |
| `rx_fund_pmom12_1_fm_bar` | Lead-lag and information propagation | Peer & link graphs | 1m | 0.82 | 0.82 | 1 |
| `dx_recall_cluster` | repeated recalls | Alternative & government | 3-6m | 0.78 | 0.57 | 6 |
| `dx_fund_accel` | earnings and revenue acceleration |  | 2m | 0.74 | 0.49 | 6 |
| `dx_acq_vs_organic_growth` | two kinds of asset growth |  | 6m | 0.72 | 0.42 | 6 |
| `dx_buyback_intensity_infreq` | actual repurchases, and who rarely makes them |  | 1-12m | 0.71 | 0.48 | 6 |
| `rx_fund_pmom126_k25` | Lead-lag and information propagation | Peer & link graphs | 1m | 0.67 | 0.67 | 1 |
| `dx_credit_to_equity` | credit moves and levered firms | Macro, rates & ETFs | 1-5d | 0.65 | 0.37 | 6 |
| `dx_inventory_composition` | raw materials against finished goods |  | 3-6m | 0.63 | 0.18 | 6 |
| `sue_rev` | SUE + revenue surprise + announcement return |  | 1-3m | 0.63 | 0.63 | 1 |
| `dx_ea_surprise_opacity` | consensus surprise from the announcement + Surprise x reporting opacity | Earnings calendar & estimates | 1m | 0.62 | 0.35 | 6 |
| `dx_dso_shock` | receivables growing faster than sales |  | 1-3m | 0.58 | 0.49 | 6 |
| `rx_fund_pmom12_1_k50` | Lead-lag and information propagation | Peer & link graphs | 1m | 0.57 | 0.57 | 1 |
| `dx_goodwill_impairment_risk` | write-downs waiting to happen |  | 6m | 0.56 | 0.47 | 6 |
| `dx_innov_efficiency` | patents per dollar of R&D | Alternative & government | 6-12m | 0.55 | 0.23 | 6 |
| `gross_prof` | Gross profitability |  | 6-12m | 0.55 | 0.55 | 1 |
| `rx_fund_pmom12_1_k50_xown` | Lead-lag and information propagation | Peer & link graphs | 1m | 0.49 | 0.49 | 1 |
| `dx_gov_dependency` | exposure to government demand | Alternative & government | 6-12m | 0.46 | 0.10 | 6 |
| `dx_index_share_rebal` | quarterly share-count rebalances | Dividends & index events, Institutional ownership | 1-3w | 0.46 | 0.32 | 6 |
| `dx_runway_offering_risk` | who has to raise equity next | SEC filings & text | 1-3m | 0.45 | 0.30 | 6 |
| `dx_def_rev_growth` | growth in deferred revenue |  | 3-6m | 0.44 | −0.02 | 6 |
| `dx_nongaap_gap` | recurring exclusions | Earnings calendar & estimates | 3m | 0.40 | 0.18 | 6 |
| `dx_hidden_liabilities` | pension deficits and leases |  | 12m | 0.36 | 0.14 | 6 |
| `dx_moat_persistence` | profitability that competitors cannot reach | Peer & link graphs | 12m | 0.36 | 0.28 | 6 |
| `dx_btd_quality` | book income far above taxable income |  | 12m | 0.34 | 0.18 | 6 |
| `dx_nef_xbrl` | net external financing |  | 6-12m | 0.32 | 0.29 | 6 |
| `dx_opex_stickiness` | costs that do not fall with sales |  | 3-6m | 0.32 | 0.02 | 6 |
| `dx_activism_threat` | peers of targets and vulnerable firms | Institutional ownership, Peer & link graphs | 3-12m | 0.28 | 0.04 | 6 |
| `dx_reporting_opacity` | XBRL complexity, custom tags and digit patterns |  | 6m | 0.28 | 0.18 | 6 |
| `dx_org_capital` | organisation capital and research ability |  | 12m | 0.27 | 0.06 | 6 |
| `dx_ccc_spread` | cash conversion cycle |  | 6-12m | 0.25 | 0.01 | 6 |
| `dx_gm_surprise` | gross-margin and cost surprise |  | 2m | 0.25 | 0.01 | 6 |
| `dx_reserve_release` | earnings from shrinking reserves |  | 3-6m | 0.25 | −0.17 | 6 |
| `sue` | SUE + revenue surprise + announcement return |  | 1-3m | 0.24 | 0.24 | 1 |
| `net_issuance` | Net share issuance / composite issuance |  | 6-12m | 0.22 | 0.22 | 1 |
| `dx_roic_reinvestment` | returns on the capital just added |  | 12m | 0.19 | −0.26 | 6 |
| `dx_ea_seasonality` | surprised by the unsurprising | Earnings calendar & estimates | 2w | 0.17 | 0.03 | 6 |
| `dx_fx_sales_shock` | currency moves weighted by foreign sales | Macro, rates & ETFs | 1-6m | 0.14 | −0.04 | 6 |
| `dx_segment_mix_shift` | the growing segment that the multiple ignores |  | 3-6m | 0.10 | −0.18 | 6 |
| `roe` | ROE level and expected growth (q5) |  | 3-12m | 0.09 | 0.09 | 1 |
| `dx_payout_funding_gap` | payouts the business does not fund |  | 6-12m | 0.03 | −0.08 | 6 |
| `dx_fomc_constrained_lag` | constrained firms after a policy surprise (crossover) | Macro, rates & ETFs | 1w | 0.01 | −0.19 | 6 |
| `dx_buyback_with_insider_selling` | the firm buys while insiders sell | Insider trades | 3m | −0.00 | −0.05 | 6 |
| `dx_debt_maturity_wall` | debt due within a year |  | 3-12m | −0.02 | −0.13 | 6 |
| `dx_penny_beat_quality` | small beats made with low-quality earnings | Earnings calendar & estimates | 6m | −0.02 | −0.09 | 6 |
| `dx_val_allowance_release` | the allowance against deferred tax assets |  | 6-12m | −0.06 | −0.10 | 6 |
| `value_composite` | Composite value, industry-neutral | Daily prices & volume | 6-12m | −0.10 | −0.10 | 1 |
| `droa` | Fundamental momentum |  | 3-6m | −0.11 | −0.11 | 1 |
| `dx_employee_exercise` | rank-and-file option exercises |  | 1-3m | −0.11 | −0.16 | 6 |
| `dx_gov_obligation_growth` | federal obligations as a revenue nowcast | Alternative & government | 1-6m | −0.11 | −0.21 | 6 |
| `ebit_ev` | Composite value, industry-neutral | Daily prices & volume | 6-12m | −0.12 | −0.12 | 1 |
| `asset_growth` | Asset growth / investment |  | 12m | −0.14 | −0.14 | 1 |
| `dx_sp500_queue` | the eligibility queue for S&P 500 addition | Dividends & index events | 1-3m | −0.22 | −0.25 | 6 |
| `dx_comp_window_selling` | employee selling when the window reopens (crossover) | Earnings calendar & estimates | 1w | −0.53 | −0.82 | 6 |
