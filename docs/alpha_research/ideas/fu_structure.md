# Alpha ideas: fundamentals, structure and actions (FU-S)

*Ideation agent FU-S, cluster "fundamentals (XBRL statements), structure and actions". Written 2026-12-16 as if at the end of 2023, before any data was seen. No returns, prices or results were analysed; only the data card, the cluster brief, the source code that defines the fields, and papers.*

**First pass:** 145 alpha theses, plus 16 conditioners. **Second pass:** 93 alpha theses survive (below); the 16 conditioners are listed after them. Of the other 52: 21 near-duplicates were merged into a surviving thesis as variants, 19 were dropped (exact repeats of old ideas, no data, or no story with a sign), 12 were moved to "Cross-source ideas" or "For another fundamentals agent". The lists are at the end.

## Surviving theses by type and horizon

| Type | Days | Weeks | 1-3 months | 3-12 months | Total |
|---|---|---|---|---|---|
| Momentum and drift | 0 | 0 | 4 | 17 | 21 |
| Reversal and overreaction | 2 | 0 | 1 | 2 | 5 |
| Event-driven | 0 | 9 | 12 | 19 | 40 |
| Relative value and pairs | 1 | 0 | 1 | 3 | 5 |
| Risk premia and quality | 0 | 0 | 0 | 22 | 22 |
| **Total** | **3** | **9** | **18** | **63** | **93** |

By priority: A 8, B 51, C 34. By area: business segments FS1-16, geography FS17-22, products FS23-26, customers FS27-28, share counts and issuance FS29-41, buybacks FS42-49, payout FS50-53, debt FS54-64, M&A and write-downs FS65-76, reporting behaviour FS77-93.

**Highest conviction (A):** FS18 `geo_region_nowcast`, FS20 `geo_peer_return`, FS29 `cover_vs_bs_gap`, FS42 `bb_price_anchor`, FS77 `cfo_reclass_up`, FS78 `opinc_reclass_shift`, FS88 `line_item_withdrawal`, FS90 `fourteen_week_quarter`.

## Shared building blocks

Every construction below uses these, so they are defined once.

- **Timing.** Core and extended items: `avail` (day after the 10-Q/10-K; release-dated only for `eps_q`, `revenue_q`, `net_income_q`, `eps_sue`, `revenue_sue`). A quantity built from several items or lags is dated by the latest `avail` of all of them (`max_avail`). Vintages (`facts.parquet`, `facts_ext.parquet`): `filed` + 1 calendar day, or the acceptance rule from `filings.parquet` (accepted before 15:30 New York = same session, else next). Segments and class shares: `known`.
- **Q-frame.** One row per (cik, period end) built with `wide`, lags with `lag_join(k quarters)`, laid on the panel with `lay` (panel rule: latest period available, missing after 500 days).
- **F0 (flows that are missing).** An event or payment flow (`buyback`, `equity_issued`, `debt_issued`, `debt_repaid`, `acquisitions`, `dividends_paid`, `option_proceeds`, impairments, `restructuring`) missing in a quarter is set to 0 only when `cfo_q` exists for that quarter (the firm filed a cash-flow statement). **F0-strict** also requires that the firm tagged the item at least once in an earlier filing; a firm that never tagged it is NaN, so "never tags" cannot become a signal.
- **adj(shares).** A share count restated to the share basis of session t with the price data's cumulative split factor between the count's date and t. All share-count comparisons use adj().
- **mcap.** The panel's point-in-time `mcap` at t−1 unless stated. **EV** = mcap + `lt_debt` + `debt_current` (0 if missing and `lt_debt` present) − `cash`.
- **nonfin.** SIC2 60-67 excluded (NaN). Used wherever debt, cash flow or margins are involved; stated per thesis.
- **z_own(x, k).** (x − mean of the firm's previous k quarterly values) / their standard deviation; at least k/2 values; std floored at the cross-sectional 10th percentile; clipped to ±5.
- **Event hold(h).** The event value is shown for h sessions from the session it is known, then expires. Sparse events use `masked_center`: the rank among active names, 0 for universe names that have the required data but no event, NaN for names without the data.
- **Slow levels** are ranked cross-sectionally each session after winsorising at 1%/99%.
- **SEG(axis): the cleaned segment table.**
  1. `segments.parquet`, `form` in {10-K, 10-Q, 10-KT, 10-QT}, the stated `axis`, `axis2` null, `consolidation` null or containing `OperatingSegments`, `value` not null.
  2. Drop aggregate members: `member` matching (case-insensitive) `total|consolidat|eliminat|intersegment|reconcil|corporate|unallocated`. Members matching `^(all)?other` are kept and flagged `is_other`.
  3. Annual values: `qtrs` = 4 from 10-K. Quarterly values: `qtrs` = 1 from 10-Q; fiscal Q4 = annual − the three first-reported quarters with the same member name (NaN if any is missing).
  4. **Base filing** of a fiscal period: the first filing reporting it (minimum `known`, originals before amendments).
  5. **Same-filing comparative (SFC).** Year-on-year changes read the current period and the period 350-380 days earlier from the same base filing, so a resegmentation restated in that filing does not break the series.
  6. Coverage check: the kept members' revenue must sum to 0.90-1.10 of consolidated `revenue` for the period, else the company-period is NaN.
  7. Dated by the base filing's `known`; laid on the panel like fundamentals (stale after 500 days).
  8. Segment tables cover only top-1,000 companies for now; all segment theses are NaN elsewhere until the tables are extended.
- **Region buckets** (axis `Geographical`): `US` (US, UnitedStates, Domestic), `Canada`, `LatAm` (LatinAmerica, SouthAmerica, MX, BR, …), `Europe` (Europe, EMEA, GB, DE, FR, other European ISO codes), `China` (CN, HK, GreaterChina), `Japan` (JP), `AsiaOther` (AsiaPacific, APAC, Asia, KR, TW, IN, SG, AU, …), `Foreign-unspecified` (NonUs, OtherCountries, International, Foreign, RestOfWorld, MiddleEast, Africa). `NorthAmerica` and `Americas` count as `US` if no separate US member exists. A fixed dictionary, built once from member names seen in filings up to 2011 plus ISO codes.

---

## A. Business segments

#### FS1 · `seg_mix_implied_accel` — growth the consolidated number hides
- **Thesis:** When segments grow at different rates, the fast one gains weight, so consolidated growth rises next year even if no segment changes pace. Investors who extrapolate consolidated growth miss this. The effect equals the share-weighted variance of segment growth.
- **Origin:** new.
- **Type · horizon:** drift · 3-12 months.
- **Inputs:** SEG(`BusinessSegments`) revenue, annual and quarterly, at `known`; `acquisitions_ttm`, `assets` at `avail`.
- **Construction:** From the base filing with SFC: g_i = rev_i(t)/rev_i(t−1) − 1 clipped to [−0.5, 1.0]; s_i = rev_i(t)/Σrev(t); G = Σrev(t)/Σrev(t−1) − 1. A = Σ s_i·g_i − G. At least 2 segments with revenue > 0 in both years; single-segment companies in the table get A = 0. Score = cross-sectional rank of A.
- **Variants:** (a) annual from the 10-K; (b) trailing four quarters from 10-Qs, updated quarterly; (c) only segments whose growth was on the same side of G in the previous year (persistence filter); (d) axis `ProductOrService`, 2019 on; (e) exclude firms with `acquisitions_ttm`/`assets` > 5%. Strongest expected: (b) with (c).
- **Predictions:** positive; stronger with 3+ segments and where the fast segment is under 30% of revenue; doubt it if it disappears after controlling for plain revenue acceleration or flips sign between (a) and (b).
- **Closest known factor / old idea:** `dx_segment_mix_shift` (0.10) used the share change of the highest-margin segment. This uses growth, all segments, and a forward-looking quantity. Also near FU-C revenue acceleration.
- **Priority:** B. Clean mechanism, but only a subset of firms has real dispersion.

#### FS2 · `seg_growth_breadth_10q` — how many segments grew, read on the 10-Q date
- **Thesis:** Growth spread across all segments is more persistent than growth carried by one. The segment note is tagged only in the 10-Q, so breadth is fully visible days after the headline numbers.
- **Origin:** new; breadth logic adapted from fundamental-momentum breadth.
- **Type · horizon:** event · weeks.
- **Inputs:** SEG(`BusinessSegments`) quarterly revenue and `op_income` at `known`; `revenue_sue` at release.
- **Construction:** For the latest quarter and its SFC comparative: B_rev = Σ s0_i·1[rev_i > rev_i,−4], s0_i the year-ago share. Where segment `op_income` is tagged for 2+ segments: B_mar = Σ s0_i·1[margin_i > margin_i,−4]; B = mean of the available ones. Residualise B on `revenue_sue` and consolidated year-on-year growth with `cs_resid_multi`. Hold 21 sessions from `known`.
- **Variants:** hold 10 / 21 / 42; revenue only; "all segments up" and "all down" dummies; axis `ProductOrService` from 2019. Strongest expected: residualised B, hold 21.
- **Predictions:** positive; stronger when the 10-Q arrives 2+ sessions after the release and in firms with 3+ segments; doubt it if all of it is earned on the release day (the release already carried the table).
- **Closest known factor / old idea:** post-earnings drift; `dx_cfo_surprise_10q` (the 10-Q carries news). New: composition, not level.
- **Priority:** B.

#### FS3 · `seg_small_segment_growth` — news in the non-core segments
- **Thesis:** Analysts and investors follow a firm through its main segment. Growth contributed by the other segments is noticed late.
- **Origin:** adapted from Cohen and Lou (2012), "Complicated firms" (from memory).
- **Type · horizon:** drift · 1-3 months.
- **Inputs:** SEG(`BusinessSegments`) revenue (and `op_income`) at `known`.
- **Construction:** top = largest segment by year-ago revenue. C_small = Σ_{i≠top} s0_i·g_i (SFC, g clipped as in FS1). Score = residual of C_small on consolidated growth G across firms with 2+ segments (`cs_resid`). Hold 63.
- **Variants:** quarterly (10-Q) or annual (10-K); operating-income contribution scaled by total segment profit; weight by 1 − s0_top; hold 63 / 126.
- **Predictions:** positive; stronger when s0_top > 60% and in firms with more segments; doubt it if C_top carries the same or a larger coefficient.
- **Closest known factor / old idea:** revenue growth and post-earnings drift. New: where inside the firm the growth sits.
- **Priority:** B.

#### FS4 · `seg_refocus` — firms that become more focused
- **Thesis:** Firms that shed or shrink side businesses improve capital allocation and become easier to value; the gain arrives over a year or more.
- **Origin:** Comment and Jarrell (1995), "Corporate focus and stock returns" (from memory).
- **Type · horizon:** drift · 3-12 months.
- **Inputs:** SEG(`BusinessSegments`) annual revenue at `known`; `acquisitions_ttm`.
- **Construction:** HHI_t = Σ s_i² from each year's base 10-K (first reported, not SFC, since the structure change is the signal); single-segment = 1. ΔHHI = HHI_t − HHI_{t−k}. Score = ΔHHI, shown for 252 sessions after the 10-K.
- **Variants:** k = 1 / 2 / 3 years; only when the number of segments fell; only when `acquisitions_ttm` = 0 (F0); entropy instead of HHI. Strongest expected: k = 2 with a falling count.
- **Predictions:** positive; stronger when the dropped segment had a below-average margin; doubt it if the result comes only from firms whose count rose (i.e. it is a diversification penalty driven by acquirers, already in FS66).
- **Closest known factor / old idea:** asset growth (refocusing firms shrink). New: direction of structure, not size.
- **Priority:** B.

#### FS5 · `seg_reseg_direction` — aggregating or splitting the reported segments
- **Thesis:** With the business unchanged, a firm that merges reported segments hides a weak unit; one that splits them volunteers detail. The first is bad news withheld, the second a sign of confidence.
- **Origin:** adapted from Berger and Hann (2007) and Bens, Berger and Monahan (2011) on discretionary segment aggregation (from memory).
- **Type · horizon:** event · 3-12 months.
- **Inputs:** SEG member names per base 10-K at `known`; `revenue_ttm`, `acquisitions_ttm`, `goodwill`, `assets` at `avail`.
- **Construction:** M_t = set of member names in the base 10-K. Event if M_t ≠ M_{t−1} and n_t ≠ n_{t−1}. Drop events explained by deals: |revenue growth| > 25%, `acquisitions_ttm`/`assets` > 5%, or |Δ`goodwill`|/`assets` > 10%. Score = −1 if n fell, +1 if n rose; −1.5 if n fell and last year's lowest-margin segment is among the names that vanished. Hold 126.
- **Variants:** hold 126 / 252; axis `ProductOrService` (2019 on) and `Geographical`; pure renaming (same n, under half the names kept) as −0.5; without the deal filter.
- **Predictions:** −1 leg negative, +1 leg positive, the negative leg stronger; stronger in concentrated industries (few peers, more to hide); doubt it if the +1 leg is negative too (then any change is just complexity).
- **Closest known factor / old idea:** `dx_reporting_opacity` (level of tag counts, 0.28). New: a dated change in disclosure structure.
- **Priority:** B.

#### FS6 · `seg_new_material_line` — a new business reaches the reporting threshold
- **Thesis:** A segment that appears without an acquisition is an internal business that has grown past the 10% disclosure threshold; the market gets its first hard numbers. An acquired new segment is diversification, which tends to disappoint.
- **Origin:** new.
- **Type · horizon:** event · 3-12 months.
- **Inputs:** SEG member names and revenue at `known`; `acquisitions_ttm`, `goodwill`, `assets` at `avail`.
- **Construction:** Event: a member with revenue share ≥ 5% in the base 10-K whose name is absent from the two previous years' base 10-Ks, with n_t > n_{t−1}. Acquired if (`acquisitions_ttm` + Δ`goodwill` over the year)/`assets`_{t−1} > 5%: score −1. Otherwise organic: score +1. Hold 252.
- **Variants:** share threshold 5% / 10%; axis `ProductOrService` (2019 on); hold 126 / 252; organic leg only.
- **Predictions:** organic positive, acquired negative; stronger where the new line grows faster than the firm; doubt it if organic and acquired legs have the same sign.
- **Closest known factor / old idea:** `dx_acq_vs_organic_growth` (0.72) on assets. New: the split is seen at segment level and dated by first disclosure.
- **Priority:** B.

#### FS7 · `seg_loss_drag` — profitable core, loss-making side business
- **Thesis:** Consolidated earnings understate the core's earning power when one segment loses money. The firm holds an option to fix, sell or close it, which the consolidated multiple ignores.
- **Origin:** new; abandonment-option logic from Berger, Ofek and Swary (1996) (from memory).
- **Type · horizon:** relative value · 3-12 months.
- **Inputs:** SEG(`BusinessSegments`) `op_income` (else `pretax_income`), revenue, trailing four quarters or annual, at `known`; mcap.
- **Construction:** L = Σ_i max(−OI_i, 0), P = Σ_i max(OI_i, 0). Require P > 0, 2+ segments with a profit measure, and the loss segments' revenue share < 30%. Score = L/mcap; 0 for multi-segment firms with no loss segment; NaN without segment profit.
- **Variants:** L/P; only when L shrank year on year (SFC); profit concentration minus revenue concentration (HHI of positive OI − HHI of revenue); revenue-share cap 30% / 50%.
- **Predictions:** positive; stronger when the loss is narrowing and when activists are plausible (mid caps); doubt it if negative (then cross-subsidy waste dominates and the sign should flip as a quality signal).
- **Closest known factor / old idea:** value. New: a within-firm sum-of-the-parts gap that needs no peer multiples.
- **Priority:** B. Sign is the open question; both stories are defensible.

#### FS8 · `seg_capital_allocation` — does capital go to the segments that earn it?
- **Thesis:** Firms that invest more in their high-return segments create value; firms that feed weak segments ("corporate socialism") destroy it. The pattern persists and is priced slowly.
- **Origin:** adapted from Rajan, Servaes and Zingales (2000), "The cost of diversity" (from memory).
- **Type · horizon:** quality · 3-12 months.
- **Inputs:** SEG `capex`, `assets`, `op_income` by segment, annual, at `known`.
- **Construction:** q_i = OI_i/assets_i in year t−1; k_i = capex_i/assets_i in year t; w_i = asset share. E = Σ w_i(k_i − k̄)(q_i − q̄)/(σ_k·σ_q) (weighted correlation), 3+ segments with all three items; with 2 segments, E = sign((k_1 − k_2)(q_1 − q_2)). Average the last two years. Score = E.
- **Variants:** asset growth by segment instead of capex (wider coverage); 1-year or 2-year average; depreciation-relative capex (capex_i/dna_i).
- **Predictions:** positive; stronger with high dispersion of segment returns; doubt it if coverage (about 470 companies tag segment capex) leaves under 150 names a day.
- **Closest known factor / old idea:** investment and `dx_roic_reinvestment` (0.19). New: allocation inside the firm.
- **Priority:** C. Thin coverage.

#### FS9 · `seg_sotp_char_discount` — sum of the parts without industry codes
- **Thesis:** Multi-segment firms that trade below the value implied by their segments' own margins and growth are mispriced because they are hard to value; the discount narrows.
- **Origin:** adapted from Berger and Ofek (1995) and Lamont and Polk (2001), "The diversification discount: cash flows versus returns" (from memory). New construction: segments are valued from their characteristics because we have no segment industry codes.
- **Type · horizon:** relative value · 3-12 months.
- **Inputs:** SEG revenue, `op_income`, `assets` by segment at `known`; firm `revenue_ttm`, `op_income_ttm`, `assets`, EV at `avail`.
- **Construction:** (1) Each month end, across nonfin single-segment firms: regress ln(EV/revenue_ttm) on operating margin, year-on-year revenue growth and revenue/assets (all winsorised 2%/98%). (2) For each multi-segment firm, imputed EV = Σ_i rev_i·exp(fit(margin_i, growth_i, turnover_i)); a segment without OI or assets uses the firm-level value. (3) X = ln(actual EV/imputed EV), EV > 0 required. Score = −X.
- **Variants:** median EV/sales of single-segment firms by margin tercile instead of the regression; only firms with OI for every segment; residualise X on firm-level book-to-price; refit monthly or quarterly.
- **Predictions:** positive for discounted firms; stronger when segments differ a lot in margin; doubt it if X is just firm-level value (correlation with EV/sales above 0.8).
- **Closest known factor / old idea:** value (old composites −0.10). New: value measured against the firm's own parts.
- **Priority:** B. Noisy, but it is the sum-of-the-parts idea the brief asks for.

#### FS10 · `seg_corporate_cost_creep` — costs parked outside the segments
- **Thesis:** Managers and analysts talk about "segment profit". Costs moved to corporate, unallocated or reconciling lines flatter it. A growing gap between segment profit and consolidated operating income is a hidden margin problem.
- **Origin:** new.
- **Type · horizon:** quality · 3-12 months.
- **Inputs:** SEG(`BusinessSegments`) `op_income` at `known`; consolidated `op_income`, `revenue` (annual or `_ttm`) at `avail`.
- **Construction:** U_t = (Σ_i OI_i over operating segments − consolidated op_income)/consolidated revenue, same fiscal year. U_{t−1} from the same filing's comparatives (SFC for the segment sum; the comparative consolidated value from `facts.parquet`, same `accn`). Score = −(U_t − U_{t−1}), dated by the later of `known` and `avail`. Require Σ OI_i > 0.
- **Variants:** two-year change; level −U; dummy "segment profit up, consolidated operating income down"; quarterly.
- **Predictions:** creep is negative; stronger after resegmentations and in firms with large restructuring charges; doubt it if U mostly reflects stock compensation left unallocated (then it duplicates SBC signals: check correlation with `sbc_ttm`/revenue changes).
- **Closest known factor / old idea:** `dx_nongaap_gap` (recurring exclusions, 0.40). New: the same behaviour measured inside GAAP segment reporting.
- **Priority:** B.

#### FS11 · `seg_disclosure_withdrawal` — a firm stops reporting segment profit
- **Thesis:** A firm that used to tag segment operating income (or assets) and stops, while still reporting segments, is withholding a number that has turned unflattering.
- **Origin:** new; disclosure-withholding logic from Verrecchia (1983) (from memory).
- **Type · horizon:** event · 3-12 months.
- **Inputs:** SEG items by base 10-K at `known`.
- **Construction:** Profit measure present = any of `op_income`, `pretax_income`, `gross_profit` tagged for 2+ segments. Event −1: present in each of the two previous base 10-Ks, absent now, 2+ segments still reporting revenue. Event +1: absent two years, present now (2014 on only, because XBRL detail tagging was still phasing in before). Hold 252.
- **Variants:** hold 126 / 252; segment `assets` instead of profit; quarterly version on 10-Qs; negative leg only.
- **Predictions:** negative for withdrawal; stronger when firm-level operating margin fell in the same year; doubt it if withdrawals cluster in a few filing years (a taxonomy artefact).
- **Closest known factor / old idea:** none close. Related to FS88 at statement level.
- **Priority:** B.

#### FS12 · `seg_margin_mix_forward` — mix-implied margin change
- **Thesis:** If high-margin segments are growing faster, the consolidated margin will rise from mix alone, before any segment improves.
- **Origin:** new; forward-looking version of the old mix idea.
- **Type · horizon:** drift · 3-12 months.
- **Inputs:** SEG revenue and `op_income` at `known`.
- **Construction:** s_i, g_i as in FS1; m_i = OI_i/rev_i (clipped ±1). Projected shares s'_i ∝ s_i(1 + g_i). Score = Σ (s'_i − s_i)·m_i. Segments need revenue in both years and OI now; 2+ segments.
- **Variants:** annual or trailing four quarters; gross-profit margin where tagged; persistence filter as FS1(c).
- **Predictions:** positive; stronger with wide margin differences; doubt it if as weak as `dx_segment_mix_shift`.
- **Closest known factor / old idea:** `dx_segment_mix_shift` (best 0.10, median −0.18): realised share change of one segment. This projects forward over all segments.
- **Priority:** C. The old relative was weak.

#### FS13 · `seg_focus_level` — focused against diversified firms
- **Thesis:** Diversified firms have smoother cash flows and a lower cost of capital, so focused firms should earn more. The opposite reading (discounted conglomerates earn more) is also in the literature, so the sign is to be learned.
- **Origin:** Hann, Ogneva and Ozbas (2013), "Corporate diversification and the cost of capital"; Lamont and Polk (2001) (both from memory).
- **Type · horizon:** risk premium · 3-12 months.
- **Inputs:** SEG(`BusinessSegments`) annual revenue at `known`.
- **Construction:** Score = HHI = Σ s_i² (1 for single-segment companies present in the table).
- **Variants:** number of segments (negative); entropy; HHI of segment assets.
- **Predictions:** weakly positive; stronger in downturn years (2015-16, 2020, 2022) if it is a risk premium; doubt it if flat in both sub-periods. Mainly useful as a conditioner (see end).
- **Closest known factor / old idea:** size (diversified firms are larger).
- **Priority:** C.

#### FS14 · `seg_other_bucket_growth` — revenue moving into "other"
- **Thesis:** Revenue that grows inside unnamed "other" buckets is less scrutinised and often lower quality: one-offs, pass-through sales, businesses the firm does not want to describe.
- **Origin:** new.
- **Type · horizon:** quality · 3-12 months.
- **Inputs:** SEG on `BusinessSegments` and `ProductOrService`, members flagged `is_other`, at `known`.
- **Construction:** O_t = revenue of `is_other` members / total segment revenue, current and SFC comparative. Score = −(O_t − O_{t−1}). Firms with no `is_other` member in both years: 0.
- **Variants:** level −O; `Geographical` axis using `Foreign-unspecified`; only when O rises more than 3 points.
- **Predictions:** negative for a rising share; doubt it if positive (then "other" holds emerging businesses and the sign of FS6 applies).
- **Closest known factor / old idea:** `dx_reporting_opacity`.
- **Priority:** C.

#### FS15 · `seg_recast_magnitude` — how much of last year's segment history was rewritten
- **Thesis:** A large recast of prior-year segment figures breaks the history that analysts model from. Information is processed more slowly afterwards, and recasts are chosen by management.
- **Origin:** new.
- **Type · horizon:** event · 3-12 months.
- **Inputs:** SEG as first reported against the comparative column of the next year's base 10-K, at the later filing's `known`.
- **Construction:** For fiscal year t−1: first-reported revenue by member (base 10-K of t−1) against the comparative in the base 10-K of t. R = share of year t−1 revenue in members that are new, gone, or changed by more than 5%. Score = −R, hold 252. Also R_flatter = +1 if the recast raised the prior-year margin of the segment that is now the largest, −1 if it lowered it (variant).
- **Variants:** revenue or operating income; threshold 5% / 10%; R_flatter alone (negative when the recast lowers the base, making this year's growth look better).
- **Predictions:** negative; captures value transfers between segments with unchanged names, which FS5 misses; doubt it if R is explained by acquisitions.
- **Closest known factor / old idea:** `dx_stealth_restatement` (firm-level revisions, 0.83). New: segment-level recasts.
- **Priority:** C.

#### FS16 · `seg_margin_mean_reversion` — a segment far below its own normal margin
- **Thesis:** A temporarily depressed segment recovers, and consolidated earnings with it; the market extrapolates the trough when the weak segment is not the core.
- **Origin:** new.
- **Type · horizon:** reversal · 3-12 months.
- **Inputs:** SEG revenue and `op_income` by member, first reported, at `known`.
- **Construction:** For members with the same name in the current and three previous fiscal years: gap_i = mean margin over the three previous years − current margin. Score = Σ s_i·gap_i, then residualised on the change in the consolidated operating margin (so it is not just minus fundamental momentum). Names must be stable in all four years, else NaN.
- **Variants:** two- or three-year norm; non-core segments only; cap gap_i at ±20 points.
- **Predictions:** positive; stronger for cyclical industries; doubt it if negative (deterioration persists: then it confirms momentum at segment level and should be flipped).
- **Closest known factor / old idea:** `droa` (−0.11) with the opposite sign.
- **Priority:** C.

## B. Geography

#### FS17 · `geo_foreign_growth` — growth earned abroad is under-weighted
- **Thesis:** Investors process foreign operations less well than domestic ones, so the foreign part of growth is under-reacted to.
- **Origin:** Thomas (1999), "A test of the market's mispricing of domestic and foreign earnings"; Huang (2015), "Thinking outside the borders" (both from memory).
- **Type · horizon:** drift · 1-3 months.
- **Inputs:** SEG(`Geographical`) revenue by region bucket at `known`.
- **Construction:** F = revenue of all non-`US` buckets, D = `US`. With SFC: C_F = s0_F·g_F (foreign contribution to growth). Score = residual of C_F on total growth G (`cs_resid`), firms with a `US` member and at least one other. Hold 63.
- **Variants:** quarterly (10-Q) or annual; change in foreign share; g_F − g_D; emerging buckets only (`China`, `LatAm`, `AsiaOther`); hold 63 / 126.
- **Predictions:** positive; stronger for foreign shares of 10-40% and smaller firms; doubt it if the sign tracks the dollar by year (then it is a currency exposure, not under-reaction).
- **Closest known factor / old idea:** `dx_geo_segment_mom` (2.01, uses foreign market returns). New: the firm's own reported foreign growth.
- **Priority:** B.

#### FS18 · `geo_region_nowcast` — early reporters' regional sales predict late reporters
- **Thesis:** Firms that report early reveal how each region did this quarter. A firm that sells in the same regions and has not yet reported will show the same regional surprise; the market links firms by industry, not by where they sell.
- **Origin:** new; information-diffusion logic from Cohen and Frazzini (2008) (from memory).
- **Type · horizon:** event · weeks.
- **Inputs:** SEG(`Geographical`) quarterly revenue by bucket at `known`; `earnings_ann` dates; fiscal period ends.
- **Construction:** (1) For each bucket R and session t, take firms j whose latest quarter (ending in the most recent calendar quarter) became `known` in the last 30 calendar days. For each, a_{j,R} = g_{j,R}(q) − g_{j,R}(q−1), with g the SFC year-on-year growth of its revenue in R (clipped ±0.5). N_R(t) = median of a_{j,R}, at least 15 firms, else 0. (2) For firm i that has not yet released that quarter (sessions from its fiscal quarter end to its release), e_{i,R} = its revenue share in R from its last base filing. Score = Σ_R e_{i,R}·N_R(t), leaving out firm i's own SIC2 from the median. After its release the score decays linearly to 0 over 10 sessions.
- **Variants:** level g instead of acceleration a; same-SIC2 firms included; reporters window 30 / 45 days; no decay (off at the release); foreign buckets only.
- **Predictions:** positive; stronger for late reporters, off-cycle fiscal years and foreign shares above 30%; doubt it if nothing remains once same-industry reporters are excluded.
- **Closest known factor / old idea:** industry earnings nowcasts (FU-C) and `dx_geo_segment_mom`. New: the link is the region, the input is reported sales, and the window is before the firm's own release.
- **Priority:** A. A dated, testable diffusion channel that uses a field few datasets have point in time.

#### FS19 · `geo_region_growth_exposure` — exposure to regions whose reported demand is improving
- **Thesis:** Regional demand trends persist for several quarters. Firms weighted toward regions where corporate sales are accelerating keep beating; the market prices this slowly because it is not an industry story.
- **Origin:** adapted from Li, Richardson and Tuna (2014), "Macro to micro: country exposures, firm fundamentals and stock returns" (from memory); here the regional signal comes from firms' own reported sales, not GDP forecasts.
- **Type · horizon:** drift · 1-3 months.
- **Inputs:** SEG(`Geographical`) trailing-four-quarter revenue by bucket at `known`.
- **Construction:** T_R(t) = median over all firms of [TTM growth of revenue in R, latest known − the same four quarters earlier]. Firm score = Σ_R e_{i,R}·(T_R − T̄), T̄ the universe-average-exposure-weighted mean of T_R. Always on.
- **Variants:** growth level instead of acceleration; revenue-weighted mean instead of median; own-SIC2 firms excluded from T_R; quarterly growth instead of TTM.
- **Predictions:** positive; stronger for high foreign share; doubt it if uncorrelated with `dx_geo_segment_mom` and flat (regional sales trends would then carry no price information).
- **Closest known factor / old idea:** `dx_geo_segment_mom`. New: fundamentals in place of ETF returns, usable inside this cluster.
- **Priority:** B.

#### FS20 · `geo_peer_return` — returns of firms that sell in the same places
- **Thesis:** Stocks with the same geographic sales mix share shocks. When a stock diverges from its geographic peers over a few days it converges back; over weeks, peer returns lead.
- **Origin:** adapted from Nguyen (2012), "Geographic momentum" (from memory), and from the old `rx_fund_*` peer-graph ideas.
- **Type · horizon:** reversal · days (momentum variant: weeks).
- **Inputs:** SEG(`Geographical`) revenue shares by bucket at `known`; daily returns and SIC2 from the price card.
- **Construction:** e_i = vector of revenue shares over the 8 buckets; ẽ_i = e_i minus the universe mean vector that session. w_ij = cosine(ẽ_i, ẽ_j); keep the 25 highest positive w_ij, excluding other share classes of the same company. r̃ = return minus SIC2 mean. P_i(w) = Σ_j w_ij·r̃_j summed over the last w sessions / Σ_j w_ij. Score (a) = P_i(5) − r̃_i(5).
- **Variants:** (a) reversal, w = 1 / 5; (b) peer momentum P_i(21); (c) P_i over months 12-1; K = 25 / 50; same-SIC2 peers excluded. Strongest expected: (a), as with `rx_fund_rev*`.
- **Predictions:** positive; stronger for foreign share above 30% and on days when regional markets move; doubt it if it adds nothing over reversal against SIC peers (correlation above 0.8 with `rx_fund_rev1_*`).
- **Closest known factor / old idea:** `rx_fund_rev1_style` and relatives (1.2-1.7), short-term reversal. New: the peer graph is built from where firms sell. The signal is a price signal on a segment-built graph, so it could equally sit with the peer-graph cluster.
- **Priority:** A. The old peer-graph reversals were the strongest group; this is a new graph.

#### FS21 · `geo_new_region` — a new region becomes material
- **Thesis:** A region appearing in the note for the first time, without an acquisition, marks international expansion that has started to matter.
- **Origin:** new.
- **Type · horizon:** event · 3-12 months.
- **Inputs:** SEG(`Geographical`) by bucket at `known`; `acquisitions_ttm`, `assets`.
- **Construction:** Event +1: a bucket (not `Foreign-unspecified`) with share ≥ 5% in the base 10-K, absent as a bucket in the two previous years, and `acquisitions_ttm`/`assets` < 5%. Hold 252.
- **Variants:** share 5% / 10%; count of ISO-country members rising by 2+ (more detail given); with acquisitions included as −1.
- **Predictions:** positive; doubt it if events are mostly relabelling of `Foreign-unspecified` (check that the unspecified share fell by the same amount: if so, score 0).
- **Closest known factor / old idea:** FS6 on another axis.
- **Priority:** C.

#### FS22 · `geo_offshoring_shift` — assets moving abroad faster than sales
- **Thesis:** When the foreign share of long-lived assets rises relative to the foreign share of sales, the firm is moving production offshore; costs fall later.
- **Origin:** adapted from Hoberg and Moon (2019), "The offshoring return premium" (from memory).
- **Type · horizon:** drift · 3-12 months.
- **Inputs:** SEG(`Geographical`) `long_lived_assets` and revenue at `known`.
- **Construction:** A_F = foreign share of long-lived assets, S_F = foreign share of revenue, from each year's base 10-K. Score = (A_F − S_F)_t − (A_F − S_F)_{t−2}.
- **Variants:** one-year change; level A_F − S_F; `China` + `AsiaOther` + `LatAm` only.
- **Predictions:** positive; stronger in manufacturing (SIC2 20-39); doubt it if negative in 2018-2019 (tariffs) and zero elsewhere.
- **Closest known factor / old idea:** none close.
- **Priority:** C.

## C. Products and services (2019 on)

#### FS23 · `prod_recurring_mix_shift` — revenue shifting toward services and subscriptions
- **Thesis:** A rising share of recurring revenue makes earnings more durable and deserves a higher multiple. The shift is gradual and is re-rated slowly.
- **Origin:** new.
- **Type · horizon:** drift · 3-12 months.
- **Inputs:** SEG(`ProductOrService`) revenue at `known`, filings from 2019 (comparatives under ASC 606).
- **Construction:** Classify members by regex: recurring = `subscription|service|maintenance|support|recurring|licen[sc]e|royalt|saas|cloud|aftermarket|rental|franchise`; product = `product|hardware|equipment|goods|merchandise|system|device`. Require classified revenue ≥ 60% of total. R = recurring/(recurring + product). Score = R_t − R_{t−1} (SFC).
- **Variants:** two-year change; level R; recurring growth minus product growth; SIC2 35, 36, 38, 73 only.
- **Predictions:** positive; stronger in hardware and industrial firms than in pure software; doubt it if driven only by falling product sales (control for total growth).
- **Closest known factor / old idea:** `dx_def_rev_growth` (0.44). New: mix measured from disaggregated revenue.
- **Priority:** B.

#### FS24 · `prod_hero_fade` — a dominant product that is slowing
- **Thesis:** When one product line is most of the business, its deceleration decides the firm's future, yet consolidated growth can be held up for a while by smaller lines.
- **Origin:** new.
- **Type · horizon:** quality · 3-12 months.
- **Inputs:** SEG(`ProductOrService`) revenue at `known`.
- **Construction:** top = member with the largest share; require share ≥ 40% and the same name in three consecutive years. Score = s_top·(g_top,t − g_top,t−1), g clipped ±1.
- **Variants:** share threshold 40% / 60%; g_top − G (top growing slower than the firm); quarterly.
- **Predictions:** positive for acceleration, negative for fade; doubt it if identical to consolidated revenue acceleration.
- **Closest known factor / old idea:** `dx_fund_accel` (0.74).
- **Priority:** C.

#### FS25 · `prod_member_nowcast` — early reporters of the same product category
- **Thesis:** As FS18, but the link is a standard product category used by many filers (for example advertising, subscription, service, oil and gas).
- **Origin:** new.
- **Type · horizon:** event · weeks.
- **Inputs:** SEG(`ProductOrService`) quarterly revenue at `known`; `earnings_ann`.
- **Construction:** Normalise member names (lower case, drop "Member"). Keep names used by ≥ 15 companies in the previous year. Then exactly as FS18 with the name in place of the region bucket.
- **Variants:** as FS18; threshold 15 / 30 companies.
- **Predictions:** positive; doubt it if the usable names are only generic ones (`product`, `service`) that carry no common shock.
- **Closest known factor / old idea:** industry nowcasts.
- **Priority:** C.

#### FS26 · `prod_member_peer_return` — peers that sell the same things
- **Thesis:** Firms sharing product categories across SIC boundaries are economic peers that industry codes miss.
- **Origin:** adapted from the `rx_fund_*` peer-graph ideas.
- **Type · horizon:** reversal · days.
- **Inputs:** SEG(`ProductOrService`) revenue shares at `known`; daily returns.
- **Construction:** Vector of revenue shares over normalised member names used by ≥ 5 companies; cosine similarity; then as FS20.
- **Variants:** as FS20.
- **Predictions:** positive; doubt it if peers are mostly same-SIC2 names (no new information).
- **Closest known factor / old idea:** `rx_fund_rev*`.
- **Priority:** C.

## D. Major customers

#### FS27 · `cust_concentration_level` — dependence on a few customers
- **Thesis:** Concentrated suppliers carry a risk investors demand a premium for; they also run leaner. Both point to higher returns.
- **Origin:** Dhaliwal, Judd, Serfling and Shaikh (2016), "Customer concentration risk and the cost of equity capital"; Patatoukas (2012) (both from memory).
- **Type · horizon:** risk premium · 3-12 months.
- **Inputs:** SEG(`MajorCustomers`) revenue by member, annual, at `known`; consolidated revenue.
- **Construction:** share_k = customer revenue/consolidated revenue. Score = Σ share_k² over customer members (types such as `USGovernment` included). Companies without the axis: NaN.
- **Variants:** top-customer share; companies without the axis = 0; excluding government customers.
- **Predictions:** positive; doubt it if the 20-120 companies are too few to say anything.
- **Closest known factor / old idea:** `dx_gov_dependency` (0.46).
- **Priority:** C. Coverage.

#### FS28 · `cust_loss_event` — a major customer shrinks or disappears
- **Thesis:** Losing a major customer is first seen as a falling share in the note; the revenue hole takes quarters to show fully.
- **Origin:** new.
- **Type · horizon:** event · 3-12 months.
- **Inputs:** SEG(`MajorCustomers`) at `known`.
- **Construction:** Event −1: the top customer's share fell ≥ 5 points (SFC), or a customer with ≥ 10% last year is absent now while firm revenue growth is below the universe median. Hold 126.
- **Variants:** threshold 5 / 10 points; quarterly; add +1 when the top customer's revenue grows faster than the firm's.
- **Predictions:** negative; doubt it if anonymous labels (`CustomerA`) are reshuffled between years (then compare sorted shares, not names).
- **Closest known factor / old idea:** customer-supplier links (peer cluster).
- **Priority:** C.

## E. Share counts, issuance and dilution

#### FS29 · `cover_vs_bs_gap` — share-count change in the weeks after the quarter end
- **Thesis:** The cover page gives the share count a few weeks after the quarter end; the balance sheet gives it at the quarter end. Their difference shows buybacks and issuance that the cash-flow statement will not report for another three months. Small steady sales and post-blackout buybacks are not announced one by one.
- **Origin:** new (the brief's observation, made into a signal).
- **Type · horizon:** event · 1-3 months.
- **Inputs:** `shares_out` (cover count, dated at the cover date) and `shares_bs` (period end) from the same filing, paired by `accn` in `facts.parquet`; split factors from the price card. Known at the filing's `avail`.
- **Construction:** X = ln(adj(`shares_out`)/adj(`shares_bs`)), both adjusted to the same basis (a split between the two dates otherwise shows as a jump). NaN if |X| > 0.25, or if the firm's median |X| over its previous 8 filings exceeds 5% (the two tags count different classes or units). Score = −X, hold 42 sessions from `avail`.
- **Variants:** hold 21 / 42 / 63; X divided by the days between the two dates (a rate); decrease leg only (X < −0.3%); increase leg only with X < 5% (larger jumps are announced offerings or deals); −X/std of the firm's previous 8 X (surprise). Strongest expected: surprise version, hold 42.
- **Predictions:** positive for falling counts, negative for rising; stronger in the smaller half and for firms with no dated offering in the quarter; doubt it if the whole effect sits in jumps above 5% or disappears with one more day of lag.
- **Closest known factor / old idea:** net issuance (old 0.22), `dx_buyback_intensity_infreq` (0.71), `dx_index_share_rebal` (0.46, index flows from count changes). New: it uses a date gap inside one filing to see activity the flow statements have not reported yet.
- **Priority:** A. New information with exact timing, on all 2,000 names.

#### FS30 · `atm_stealth_dilution` — small share sales, quarter after quarter
- **Thesis:** At-the-market programmes sell stock in small amounts with no announcement per sale. A firm that drips shares every quarter keeps doing it, and management sells into strength; the supply is steady and under-noticed.
- **Origin:** new.
- **Type · horizon:** drift · 3-12 months.
- **Inputs:** `shares_bs` (else `shares_out`), `equity_issued_q`, `cfo_q` at `avail`; mcap; dollar volume.
- **Construction:** n_q = ln(adj shares_q/adj shares_{q−1}). Drip quarter: 0.3% < n_q < 4% and `equity_issued_q`/mcap > 0.2% (F0). D = number of drip quarters in the last 6; size = mean n_q over drip quarters. Score = −D·size. Firms with no drip quarter: 0.
- **Variants:** window 4 / 6 / 8 quarters; count only (no cash confirmation; coverage of `equity_issued` is about 25%); only firms with `cfo_ttm` − `capex_ttm` < 0; size scaled by 63-day dollar volume (issuance as a share of trading).
- **Predictions:** negative; stronger in the smaller, less liquid half and after price run-ups; doubt it if nothing is left after controlling for 12-month net issuance.
- **Closest known factor / old idea:** `net_issuance` (0.22). New: persistence and smallness, which separate unannounced programmes from one-off offerings.
- **Priority:** B.

#### FS31 · `unexplained_dilution` — new shares that no cash explains
- **Thesis:** When the value of new shares exceeds cash raised plus reported stock compensation, shares went out for conversions, warrants, acquisitions or under-expensed pay. These are less visible than offerings and signal value leaving existing holders.
- **Origin:** new.
- **Type · horizon:** drift · 3-12 months.
- **Inputs:** `shares_bs` (else `shares_out`), `buyback_shares_ttm` (else `buyback_ttm`/P̄), `equity_issued_ttm`, `option_proceeds_ttm`, `sbc_ttm` at `avail`; daily closes.
- **Construction:** Over four quarters: gross new shares = adj shares_t − adj shares_{t−4} + shares bought back. P̄ = mean split-adjusted close over the four quarters. U = (gross new shares·P̄ − `equity_issued_ttm` − `option_proceeds_ttm` − `sbc_ttm`)/mcap, flows F0, clipped to [−0.1, 0.3]. Score = −U.
- **Variants:** drop quarters with `acquisitions_q`/`assets` > 2% or a goodwill jump (isolates conversions and warrants); keep only those quarters (stock paid in deals, see FS65); 8-quarter window; without subtracting `sbc_ttm`.
- **Predictions:** negative for high U; stronger in small caps and SIC2 28, 36, 73; doubt it if U is just price momentum (option exercises rise after run-ups: control for 12-month return).
- **Closest known factor / old idea:** net issuance; `dx_employee_exercise` (−0.11). New: the unexplained residual, not total issuance.
- **Priority:** B.

#### FS32 · `buyback_sterilised` — buybacks that only offset employee issuance
- **Thesis:** The market reads buyback dollars as cash returned. When the share count does not fall, the buyback is paying for stock compensation, and shareholders received nothing.
- **Origin:** adapted from Kahle (2002), "When a buyback isn't a buyback", and Bens, Nagar, Skinner and Wong (2003) (both from memory).
- **Type · horizon:** quality · 3-12 months.
- **Inputs:** `buyback_ttm`, `shares_bs` (else `shares_out`, `shares_wavg`), `cfo_q` at `avail`; mcap.
- **Construction:** BY = `buyback_ttm`/mean mcap over the four quarters. NS = −ln(adj shares_t/adj shares_{t−4}). Among repurchasers (BY > 0.5%): score = NS − BY (negative when dollars exceed the count reduction). Others with data: 0.
- **Variants:** ratio (BY − NS)/BY; gross employee issuance rate (adj Δshares + `buyback_shares_ttm`)/shares, negative; 8-quarter window; residualised on `sbc_ttm`/mcap.
- **Predictions:** sterilised buybacks negative; stronger in SIC2 73, 36, 28; doubt it if it carries nothing beyond SBC yield (FS37).
- **Closest known factor / old idea:** net issuance, `dx_buyback_intensity_infreq`, `dx_sbc_adjusted_quality` (1.10). New: the gap between headline and effective buyback.
- **Priority:** B.

#### FS33 · `diluted_basic_wedge` — the overhang of in-the-money claims
- **Thesis:** The gap between diluted and basic weighted shares measures options, units and convertibles waiting to become stock. A rising gap is future supply.
- **Origin:** new.
- **Type · horizon:** quality · 3-12 months.
- **Inputs:** `class_shares.parquet`, `member` null, weighted-average basic and diluted tags, at `known`; `net_income_q`; daily returns.
- **Construction:** W = diluted/basic − 1 per quarter (`qtrs` = 1; fiscal Q4 uses the annual pair). Loss quarters (anti-dilution makes W = 0) are NaN; carry the last profitable quarter up to four quarters. Score = −(W_t − W_{t−4}), residualised on the 12-month return (the treasury-stock method raises W when the price rises).
- **Variants:** level −W; two-year change; unresidualised.
- **Predictions:** negative for a rising wedge; doubt it if only the unresidualised version works (momentum in disguise).
- **Closest known factor / old idea:** net issuance.
- **Priority:** C. Needs the class table extended to the top 2,000.

#### FS34 · `late_quarter_share_drift` — a share-count tailwind already locked in
- **Thesis:** If the period-end count is below the quarter's weighted average, next quarter's EPS denominator starts lower. The EPS lift is mechanical and known today, but naive year-on-year comparisons do not use it.
- **Origin:** new.
- **Type · horizon:** event · 1-3 months.
- **Inputs:** `shares_wavg` (quarter; basic tag only, checked in `facts.parquet`), `shares_bs` at period end, `shares_out` (cover) at `avail`.
- **Construction:** T = ln(adj `shares_wavg`_q/adj `shares_bs`_q). Total tailwind = T − X, with X from FS29 (0 if missing). NaN if the weighted count's tag is diluted or |T| > 0.2. Score = T − X, held from `avail` until the next earnings release.
- **Variants:** T alone; with −X; only |value| > 0.5%; scaled by z_own over 8 quarters.
- **Predictions:** positive; stronger for firms with flat net income (the lift decides the sign of EPS growth); doubt it if it adds nothing to FS29.
- **Closest known factor / old idea:** post-earnings drift; FS29.
- **Priority:** B.

#### FS35 · `class_conversion_supply` — super-voting shares converted to listed stock
- **Thesis:** Holders convert unlisted high-vote shares only to sell or distribute them. A drop in the unlisted class with a matching rise in the listed class is supply arriving, including from holders who file no insider reports (funds after a distribution, former insiders).
- **Origin:** new.
- **Type · horizon:** event · 1-3 months.
- **Inputs:** `class_shares.parquet` cover counts by class at `known`; `class_map.parquet` (which class is listed, `valid`); closes and dollar volume.
- **Construction:** For companies with one listed class and at least one unlisted class: between consecutive filings, ΔB = fall in the unlisted class's count, ΔA = rise in the listed class's count (both adj). Conversion C = min(ΔB, ΔA) if ΔB > 0 and ΔA ≥ 0.5·ΔB, else 0. Score = −C·close/(63 × the listed line's 63-day mean daily dollar volume), hold 63 from `known`.
- **Variants:** hold 21 / 63 / 126; scaled by the listed class's share count; sum over four quarters; first conversion after four quiet quarters only.
- **Predictions:** negative; stronger within three years of the firm's first 10-K; doubt it if fully explained by reported insider sales (cross-source check).
- **Closest known factor / old idea:** lock-up expiry and insider selling (other clusters). New: seen from share counts by class.
- **Priority:** B. Few companies, but a clean supply event.

#### FS36 · `dual_class_spread` — two listed classes of one company
- **Thesis:** Two classes with the same cash-flow rights should move together; when their price ratio strays from its recent mean, liquidity pressure in one line is the usual cause and it reverts.
- **Origin:** adapted from the dual-class and "Siamese twin" literature (from memory).
- **Type · horizon:** pairs · days.
- **Inputs:** `class_map.parquet` (companies with two listed lines, `valid`); total-return prices.
- **Construction:** s = ln(P_A/P_B) on total-return prices. z = (s − mean of the last 60 sessions)/std of the last 60. Score: −z for line A, +z for line B, 0 for all other names (`masked_center`). The table gives which pairs exist point in time.
- **Variants:** lookback 20 / 60 / 120; only |z| > 1; drop sessions within 10 days of an ex-dividend date that differs between classes.
- **Predictions:** reversion (positive); stronger when the two lines differ most in liquidity; doubt it if the spread trends (index reclassification, differing buyback targets).
- **Closest known factor / old idea:** short-term reversal, pairs. A price signal on the class map; the pairs strategy may already hold it.
- **Priority:** B.

#### FS37 · `sbc_dilution_yield` — stock pay as a share of market value
- **Thesis:** Stock compensation is a claim transferred from shareholders each year. Relative to price it is a negative carry that investors who exclude it from earnings ignore.
- **Origin:** new as a yield; related literature on SBC exclusion in non-GAAP earnings (from memory).
- **Type · horizon:** quality · 3-12 months.
- **Inputs:** `sbc_ttm`, `sbc_expense_ttm`, `buyback_ttm` at `avail`; mcap.
- **Construction:** Y = `sbc_ttm`/mcap. Score = −Y; firms with a cash-flow statement and no `sbc` tag: NaN.
- **Variants:** the note-versus-add-back gap (`sbc_expense_ttm` − `sbc_ttm`)/mcap, negative when positive (part of the cost capitalised or elsewhere); Y residualised on revenue growth; Y minus the buyback yield.
- **Predictions:** negative; stronger in 2021-2023 than 2012-2019; doubt it if it is only an anti-growth tilt (check the growth-residualised variant).
- **Closest known factor / old idea:** `dx_sbc_adjusted_quality` (1.10) charges SBC against profitability. This prices it against market value.
- **Priority:** C. Close to the old idea; FU-Q owns the profitability form.

#### FS38 · `issue_price_discount` — stock sold well below the market
- **Thesis:** A firm that had to sell stock at a deep discount (private placements, registered directs with warrants) had weak bargaining power; such issuers keep underperforming.
- **Origin:** adapted from Hertzel, Lemmon, Linck and Rees (2002) on private placements (from memory).
- **Type · horizon:** event · 1-3 months.
- **Inputs:** `equity_issued_q`, `shares_bs`, `buyback_shares_q`, `acquisitions_q` at `avail`; daily closes.
- **Construction:** Quarters with `equity_issued_q`/mcap_{q−1} > 2%, adj Δshares > 1% and `acquisitions_q`/`assets` < 1%. P_iss = `equity_issued_q`/(adj Δshares + shares bought back). P̄ = mean close in the quarter. d = ln(P_iss/P̄), NaN outside [ln 0.3, ln 1.5]. Score = d (deep discount negative), hold 63.
- **Variants:** dummy d < −15%; hold 63 / 126; require negative free cash flow.
- **Predictions:** negative for deep discounts; doubt it if d is dominated by option-exercise shares (then P_iss is biased down for everyone; check the distribution's centre).
- **Closest known factor / old idea:** net issuance; `dx_runway_offering_risk`.
- **Priority:** C. Noisy price estimate.

#### FS39 · `post_raise_relief` — a raise that removes the financing overhang
- **Thesis:** Before a cash-burning firm raises money, the coming offering weighs on the price. A raise large enough to fund several years removes the overhang; one that buys two quarters does not.
- **Origin:** new; the "after" side of the old runway idea.
- **Type · horizon:** event · 1-3 months.
- **Inputs:** `cash`, `st_investments`, `cfo_ttm`, `capex_ttm`, `equity_issued_q`, `debt_issued_q` at `avail`.
- **Construction:** Burners: `cfo_ttm` − `capex_ttm` < 0. Runway (quarters) = (`cash` + `st_investments` or 0)/(burn/4). Event +1: runway was < 6 at q−1 and is > 10 at q, with `equity_issued_q` + `debt_issued_q` (F0) > 50% of the cash increase. Event −1: a raise > 2% of mcap that leaves runway < 6. Hold 63.
- **Variants:** thresholds 4→8, 6→10, 8→12; equity only; hold 63 / 126.
- **Predictions:** +1 leg positive, −1 leg negative; stronger in SIC2 28; doubt it if the +1 leg is negative (issuance effect dominates relief).
- **Closest known factor / old idea:** `dx_runway_offering_risk` (0.45) predicted who must raise. This conditions on the raise having happened.
- **Priority:** C.

#### FS40 · `opportunistic_equity_issue` — issuing stock without needing the money
- **Thesis:** A firm that sells stock while generating cash and holding spare debt capacity is choosing the moment: management thinks the price is high.
- **Origin:** adapted from Baker and Wurgler (2002) and Dong, Hirshleifer and Teoh (2012) on market timing (from memory).
- **Type · horizon:** reversal and overreaction · 3-12 months.
- **Inputs:** `equity_issued_ttm`, `cfo_ttm`, `capex_ttm`, `cash`, `st_investments`, `lt_debt`, `debt_issued_ttm`, `debt_repaid_ttm` at `avail`; mcap. Nonfin.
- **Construction:** Issuers: `equity_issued_ttm`/mcap > 1% (F0). Need = 1 if `cfo_ttm` − `capex_ttm` < 0 or runway < 8 quarters, else 0. Score = −(`equity_issued_ttm`/mcap)·(1 − Need); needy issuers and non-issuers 0.
- **Variants:** needy leg alone (sign open); equity share of external finance E/(E + max(0, net debt issued)) among raisers; issuance after a 12-month return in the top quintile.
- **Predictions:** opportunistic issuers negative, more than needy ones; doubt it if the needy leg is the more negative (then issuance is about distress, not timing).
- **Closest known factor / old idea:** `net_issuance` (0.22), `dx_nef_xbrl` (0.32). New: split by whether the firm needed the cash.
- **Priority:** B.

#### FS41 · `burn_deceleration` — cash burners approaching self-funding
- **Thesis:** For a firm that burns cash, the path to break-even decides how much dilution is left. A shrinking burn cuts expected dilution; prices that extrapolate past dilution adjust late.
- **Origin:** new.
- **Type · horizon:** drift · 3-12 months.
- **Inputs:** `cfo_ttm`, `capex_ttm`, `cash`, `st_investments` at `avail`; mcap.
- **Construction:** FCF = `cfo_ttm` − `capex_ttm`. Only firms with FCF_{t−4} < 0. Score = (FCF_t − FCF_{t−4})/mcap, clipped ±0.3. Others NaN.
- **Variants:** scaled by cash + short-term investments; quarters to break-even = −FCF_t/(4 × mean quarterly improvement over 8 quarters), negative; only when no equity was issued in the year (improvement not bought with new money).
- **Predictions:** positive; stronger for runway under 8 quarters; doubt it if identical to the change in CFO for all firms (FU-C).
- **Closest known factor / old idea:** `dx_runway_offering_risk`; FU-C cash-flow changes. New: restricted to burners, read as financing need.
- **Priority:** B.

## F. Buybacks

#### FS42 · `bb_price_anchor` — price below what the firm itself just paid
- **Thesis:** Dollars spent divided by shares bought gives the firm's average repurchase price. When the stock trades below it, management has shown it was willing to buy higher, programmes tend to step up, and the level acts as an anchor.
- **Origin:** new; rests on Ben-Rephael, Oded and Wohl (2014), "Do firms buy their stock at bargain prices?" (checked: firms buy below average prices, and the market reacts when actual repurchases are disclosed, with a one-month drift).
- **Type · horizon:** relative value · 1-3 months.
- **Inputs:** `buyback_q`, `buyback_shares_q`, `buyback_ttm`, `buyback_auth_left` at `avail`; daily closes, split factors.
- **Construction:** P_bb,q = `buyback_q`/`buyback_shares_q`, adjusted to today's share basis. Valid only if within [0.8 × lowest close, 1.2 × highest close] of the quarter (catches unit errors, tag switches and accelerated-repurchase timing). Anchor A = dollar-weighted mean of valid P_bb over the last 2 quarters; the newest must have ended within 130 days. Score = ln(A/close_{t−1}) × min(1, (`buyback_ttm`/mcap)/2%). Names without a valid anchor: 0 (`masked_center`).
- **Variants:** anchor over 1 / 2 / 4 quarters; without the intensity weight; positive gap only; residualised on the 63-day return; only with `buyback_auth_left` > two quarters of pace.
- **Predictions:** positive when price is below the anchor; stronger for firms with a skill record (FS43) and low leverage; doubt it if the residualised variant is flat (then it is short-term reversal).
- **Closest known factor / old idea:** reversal; `dx_buyback_intensity_infreq` (0.71). New: the price the firm paid, which needs both dollar and share tags.
- **Priority:** A. Uses a rarely combined pair of fields; coverage (about 30% of names) is the limit.

#### FS43 · `bb_timing_skill` — firms that have bought well before
- **Thesis:** Some managements repeatedly buy below the quarter's average price. Their buybacks carry information; follow them when they buy.
- **Origin:** Ben-Rephael, Oded and Wohl (2014) (checked); Dittmar and Field (2015), "Can managers time the market? Evidence using repurchase price data" (from memory).
- **Type · horizon:** quality · 3-12 months.
- **Inputs:** as FS42, plus daily dollar volume.
- **Construction:** skill_q = ln(P̄_q/P_bb,q), P̄_q the dollar-volume-weighted mean close of the quarter. S = mean skill over the previous 8-12 valid quarters (at least 4) × n/(n + 4), excluding the current quarter. Score = S when `buyback_q`/mcap in the latest quarter is above the firm's own 8-quarter median, else 0.
- **Variants:** 8 / 12 quarters; S always on; S × z_own(`buyback_q`/mcap, 8); negative leg when a skilled buyer stops.
- **Predictions:** positive; stronger in smaller firms (the checked paper finds larger discounts there); doubt it if S does not persist between halves of the sample.
- **Closest known factor / old idea:** `dx_buyback_intensity_infreq`.
- **Priority:** B.

#### FS44 · `bb_dip_accel` — buying more than usual after the price fell
- **Thesis:** A buyback well above the firm's own norm, made while the stock was falling, is a deliberate contrarian purchase. One made after a run-up is routine or EPS-driven.
- **Origin:** new; disclosure drift from Ben-Rephael, Oded and Wohl (2014) (checked).
- **Type · horizon:** event · 1-3 months.
- **Inputs:** `buyback_q`, `cfo_q` at `avail`; mcap at the quarter end; daily returns, SIC2.
- **Construction:** z = z_own(`buyback_q`/mcap, 8) with F0. r_q = stock return minus SIC2 mean over the fiscal quarter; dip = 1 if r_q is in the bottom third of the cross-section that quarter. Score = z if dip, 0.25·z otherwise. Hold 63 from `avail`.
- **Variants:** hold 10 / 21 / 63 / 126; z alone; dummy for one-quarter buybacks above 3% of mcap (tender or accelerated repurchase); dip defined on the 126-day return.
- **Predictions:** positive; stronger for infrequent repurchasers; doubt it if the dip and non-dip legs are equal (then it is the old intensity idea).
- **Closest known factor / old idea:** `dx_buyback_intensity_infreq` (intensity × infrequency). New: surprise against own history, conditioned on the price path.
- **Priority:** B.

#### FS45 · `bb_auth_refill_credible` — new authorisations from firms that finish them
- **Thesis:** A new buyback authorisation is cheap talk unless the firm has a record of completing programmes. Long-run returns after announcements concentrate in credible firms.
- **Origin:** adapted from Bonaimé (2012), "Repurchases, reputation, and returns" (from memory).
- **Type · horizon:** event · 3-12 months.
- **Inputs:** `buyback_auth_left`, `buyback_q` at `avail`; mcap.
- **Construction:** Refill N = `buyback_auth_left`_q − `buyback_auth_left`_{q−1} + `buyback_q`; event if N > 1% of mcap. Completion CR = Σ `buyback` over the 8 quarters before / (that sum + `buyback_auth_left`_{q−1}); firms tagging the authorisation for the first time get the cross-sectional median. Score = (N/mcap)·CR, hold 252.
- **Variants:** hold 126 / 252; CR alone as a level for all taggers; N/mcap alone; CR over 12 quarters.
- **Predictions:** positive; stronger with high CR; doubt it if N/mcap alone does as well (credibility adds nothing). The authorisation is announced before the 10-Q, so only the long drift is tested.
- **Closest known factor / old idea:** buyback announcement drift (Ikenberry, Lakonishok and Vermaelen 1995, from memory).
- **Priority:** B. Coverage 12-23%.

#### FS46 · `bb_capacity_flow` — expected buyback as a share of trading volume
- **Thesis:** An active programme with authorisation left is a steady buyer. Where it absorbs a meaningful share of daily volume it supports the price; where authorisation is nearly spent the support is about to end.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months.
- **Inputs:** `buyback_ttm`, `buyback_auth_left` at `avail`; 63-day mean daily dollar volume.
- **Construction:** pace = `buyback_ttm`/4. Expected next-quarter buy = min(pace, `buyback_auth_left`) where the authorisation is tagged, else pace. Score = expected buy/(63 × mean daily dollar volume), capped at 0.10. Non-repurchasers 0.
- **Variants:** authorisation-aware names only; pace from the last 2 quarters; dummy "authorisation below one quarter of pace" (negative).
- **Predictions:** positive; stronger in the less liquid half; doubt it if scaling by volume does no better than scaling by mcap (then it is buyback yield).
- **Closest known factor / old idea:** buyback yield.
- **Priority:** B.

#### FS47 · `bb_eps_engineered` — EPS growth that exists only because the share count fell
- **Thesis:** When EPS rises while net income does not, the growth was bought. Firms that do this cut investment to fund it, and the growth does not last.
- **Origin:** Hribar, Jenkins and Johnson (2006), "Stock repurchases as an earnings management device"; Almeida, Fos and Kronlund (2016), "The real effects of share repurchases" (both from memory).
- **Type · horizon:** quality · 3-12 months.
- **Inputs:** `eps_q`, `net_income_q` (release-dated), split factors.
- **Construction:** E_q = 1 if adj `eps_q` > adj `eps_q`,−4 and `net_income_q` ≤ `net_income_q`,−4, both positive. Score = −(number of E quarters in the last 4)/4. Usable from the release.
- **Variants:** latest quarter only; continuous: −(EPS growth − net income growth) when net income growth < 2%; require `buyback_ttm` > 0.
- **Predictions:** negative; stronger when the engineered quarter just beat last year's EPS (by 1-3%); doubt it if positive (the market rewards shrinking counts regardless).
- **Closest known factor / old idea:** net issuance (opposite sign), post-earnings drift.
- **Priority:** B.

#### FS48 · `bb_stop_event` — a regular repurchaser stops
- **Thesis:** A firm that bought every quarter and stops is short of cash, expects to need it, or is about to spend it on a deal. The stop is seen only in the cash-flow statement.
- **Origin:** new; mirror of the old infrequent-repurchaser idea.
- **Type · horizon:** event · 1-3 months.
- **Inputs:** `buyback_q`, `cfo_q` at `avail`; mcap.
- **Construction:** Regular = `buyback_q`/mcap > 0.25% in at least 7 of the previous 8 quarters. Stop: `buyback_q`/mcap ≤ 0.02% now (F0). Score −1, hold 63. Restart (first quarter above 0.25% after a stop): +1, hold 63.
- **Variants:** hold 63 / 126; pace cut by more than 75% instead of a full stop; split by net debt/mcap above or below the median.
- **Predictions:** negative for stops; stronger for levered firms; doubt it if all of it is 2020 (suspensions then were public and universal; read by year).
- **Closest known factor / old idea:** `dx_buyback_intensity_infreq` rewards rare buyers; this penalises habitual buyers who stop.
- **Priority:** B.

#### FS49 · `bb_post_earnings_window` — buybacks resume when the blackout ends
- **Thesis:** Most firms do not repurchase from late in the quarter until after the earnings release. For heavy repurchasers the buying returns in the weeks after the release and is absent before it.
- **Origin:** new (a practitioner observation; no paper checked).
- **Type · horizon:** event · weeks.
- **Inputs:** `buyback_ttm` at `avail`; `earnings_ann` sessions; fiscal quarter ends; 63-day dollar volume; `eps_sue`.
- **Construction:** I = `buyback_ttm`/(252 × mean daily dollar volume), capped at 0.10, F0. Phase(t) = +1 on sessions 2-25 after the latest release; −1 from 10 sessions before the fiscal quarter end until the release; 0 otherwise. Score = I × Phase, residualised on `eps_sue` in the open window.
- **Variants:** window 2-15 / 2-25 / 2-40; open-window leg only; only when price is below the FS42 anchor; only firms with `buyback_q` > 0 in each of the last 4 quarters.
- **Predictions:** positive; stronger in the less liquid half; doubt it if pre-arranged trading plans make buying even through the quarter (no phase effect) or the result is post-earnings drift.
- **Closest known factor / old idea:** post-earnings drift; earnings-calendar seasonality.
- **Priority:** B.

## G. Payout

#### FS50 · `div_cash_growth` — dividend cuts and raises seen in cash paid
- **Thesis:** Dividend changes mark management's view of permanent earnings; the drift after cuts and omissions lasts a year or more.
- **Origin:** Michaely, Thaler and Womack (1995), "Price reactions to dividend initiations and omissions" (from memory).
- **Type · horizon:** drift · 3-12 months.
- **Inputs:** `dividends_paid_q`, `shares_wavg`, `cfo_q` at `avail`; split factors.
- **Construction:** DPS_q = `dividends_paid_q`/adj `shares_wavg`_q (F0-strict). g = DPS_q/DPS_{q−4} − 1. Cut or omission (g < −10%, or zero after paying in 7 of the last 8 quarters): −1. Raise: +min(g, 0.5). A spike above 3× the trailing mean that reverses next quarter (special dividend) is ignored. Hold 252.
- **Variants:** hold 126 / 252; cuts only; initiation (first payment after 8 quarters of none) +1; g over two years.
- **Predictions:** cuts negative, raises mildly positive; stronger for cuts by firms with rising debt; doubt it if nothing is left given the announcement came one or two quarters before the cash was paid.
- **Closest known factor / old idea:** `dx_payout_funding_gap` (0.03) predicted cuts. This follows them.
- **Priority:** B. Dated late; the dividends cluster can date the same events by ex-date.

#### FS51 · `payout_mix_shift` — from buybacks toward dividends
- **Thesis:** Firms pay dividends out of cash flows they consider permanent and buy back out of temporary ones. Moving the mix toward dividends, with total payout maintained, signals confidence.
- **Origin:** adapted from Jagannathan, Stephens and Weisbach (2000) (from memory).
- **Type · horizon:** drift · 3-12 months.
- **Inputs:** `dividends_paid_ttm`, `buyback_ttm` at `avail`; mcap.
- **Construction:** Payers: (dividends + buybacks)/mcap > 0.5% now and 8 quarters ago (F0). M = dividends/(dividends + buybacks). Score = M_t − M_{t−8} if total payout now ≥ 80% of total payout then, else 0.
- **Variants:** 4 / 8 / 12 quarters; without the payout floor; dividend-per-share growth minus buyback growth.
- **Predictions:** positive; doubt it if it reflects firms that stopped buybacks under stress (overlap with FS48: check the floor).
- **Closest known factor / old idea:** dividend growth.
- **Priority:** C.

#### FS52 · `net_payout_yield_stable` — steady net payers
- **Thesis:** Cash actually returned, net of cash raised, predicts returns better than dividends alone; steadiness shows it comes from the business, not from a one-off.
- **Origin:** Boudoukh, Michaely, Richardson and Roberts (2007), "On the importance of measuring payout yield" (from memory), with a stability weight added.
- **Type · horizon:** risk premium · 3-12 months.
- **Inputs:** `dividends_paid_ttm`, `buyback_ttm`, `equity_issued_ttm`, quarterly values of the same, `cfo_ttm`, `capex_ttm` at `avail`; mcap.
- **Construction:** NPY = (dividends + buybacks − equity issued)/mcap (F0). Stability = 1/(1 + coefficient of variation of quarterly net payout over 12 quarters). Score = rank(NPY) × stability.
- **Variants:** NPY alone; min(NPY, free-cash-flow yield) (payout the business funds); 8 / 12 quarters of stability.
- **Predictions:** positive; stronger in the larger half; doubt it if it is value plus low volatility (portfolio is already neutralised to volatility and size; check value exposure).
- **Closest known factor / old idea:** `net_issuance` (0.22), `dx_nef_xbrl` (0.32). The yield form with stability was not tested.
- **Priority:** B.

#### FS53 · `cash_hoarder` — profitable firms that return nothing
- **Thesis:** A firm with net cash and steady free cash flow that neither pays out nor invests is building a pile. Either it starts paying (or is pushed to), which is good for holders, or it wastes the cash on a deal.
- **Origin:** new; Harford (1999), "Corporate cash reserves and acquisitions" for the negative reading (from memory).
- **Type · horizon:** relative value · 3-12 months.
- **Inputs:** `cfo_ttm`, `capex_ttm`, `dividends_paid_ttm`, `buyback_ttm`, `acquisitions_ttm`, `cash`, `st_investments`, `lt_debt`, `debt_current` at `avail`; mcap. Nonfin.
- **Construction:** Hoarder: net cash/mcap > 10% in each of the last 8 quarters and `cfo_ttm` − `capex_ttm` > 0. Retained = (`cfo_ttm` − `capex_ttm` − dividends − buybacks − acquisitions)/mcap (F0). Score = retained for hoarders, 0 otherwise.
- **Variants:** net cash/mcap level among hoarders; 4 / 8 quarters; exclude SIC2 28 and 73.
- **Predictions:** weakly positive; doubt it if negative (agency costs win), in which case flip and read it with FS65.
- **Closest known factor / old idea:** value (cash-adjusted), `dx_activism_threat` (0.28).
- **Priority:** C. Two-sided story.

## H. Debt and financing

All theses in this section are nonfin. D = `lt_debt` + `debt_current` (`debt_current` = 0 if missing and `lt_debt` present). Firms with D below 5% of `assets` are "unlevered": score 0 unless stated.

#### FS54 · `implied_rate_level` — what lenders charge the firm
- **Thesis:** Interest expense over debt is the rate lenders set with full access to the firm. A high rate marks credit risk, and distressed stocks have earned low returns.
- **Origin:** adapted from Campbell, Hilscher and Szilagyi (2008), "In search of distress risk" (from memory); the input is new.
- **Type · horizon:** risk premium · 3-12 months.
- **Inputs:** `interest_expense_ttm`, `lt_debt`, `debt_current` at `avail`.
- **Construction:** D̄ = mean D over the last 5 quarter ends (at least 3). r = `interest_expense_ttm`/D̄, clipped to [0, 0.25]; NaN if D̄ < 5% of `assets`. Score = −(r − cross-sectional median r that session).
- **Variants:** cash interest (`interest_paid_ttm`); quarterly annualised (`interest_expense_q` × 4/mean D of the quarter); unlevered firms scored 0 or NaN; rank within SIC2.
- **Predictions:** high rate negative; stronger in 2015-16, 2020 and 2022-23; doubt it if positive throughout (then equity earns the credit premium and the sign should flip).
- **Closest known factor / old idea:** distress, leverage; `dx_credit_to_equity` (0.65, uses credit market moves). New: a firm-specific rate from the statements.
- **Priority:** B.

#### FS55 · `implied_rate_change` — the firm's borrowing cost is rising
- **Thesis:** A rise in a firm's own implied rate beyond the market's means it refinanced on worse terms or carries floating debt. Both keep hurting earnings for several quarters.
- **Origin:** new.
- **Type · horizon:** drift · 3-12 months.
- **Inputs:** as FS54; mcap.
- **Construction:** Δr = r_t − r_{t−4} (r from FS54, quarterly annualised version). Score = −(Δr − cross-sectional median Δr) × D/mcap (the earnings effect per dollar of equity), clipped ±0.05.
- **Variants:** without the leverage weight; TTM instead of quarterly; two-year change; only sessions when the median Δr > 0.
- **Predictions:** negative for rising rates; stronger in 2022-2023 and for high leverage; doubt it if no relation in 2022-2023, the one period with a large rate cycle.
- **Closest known factor / old idea:** `dx_fomc_constrained_lag` (0.01). New: realised cost, not a policy shock.
- **Priority:** B.

#### FS56 · `refi_stepup` — cheap old debt that falls due soon
- **Thesis:** When market rates have risen and a firm's own rate has not yet, the gap will arrive as its debt matures. Firms with much debt due in two years face a known step-up in interest that seasonal earnings comparisons ignore. When rates fall the same gap is a tailwind.
- **Origin:** new.
- **Type · horizon:** drift · 3-12 months.
- **Inputs:** `debt_due_1y`, `debt_due_2y` (annual table), `debt_current`, `interest_expense_q`, `lt_debt` at `avail`; mcap.
- **Construction:** m_t = cross-sectional median of r (FS54, quarterly annualised). S_i = (m_t − m_{t−8 quarters}) − (r_i,t − r_i,t−8 quarters): the market move not yet passed through to the firm (signed). Exposure = (`debt_due_1y` + `debt_due_2y`)/mcap; where the table is missing, `debt_current`/mcap. Score = −S_i × Exposure, clipped.
- **Variants:** maturities within 1 / 2 / 3 years; S floored at 0 (headwind only); scaled by `op_income_ttm` instead of mcap (hit to operating profit); Exposure alone on sessions when m_t − m_{t−4} > 0.
- **Predictions:** negative when rates rose (2018, 2022-2023), positive when they fell (2019-2021); doubt it if 2022-2023 shows nothing.
- **Closest known factor / old idea:** `dx_debt_maturity_wall` (−0.02) measured debt due against cash for weak firms. This measures the repricing of interest cost and has a sign that depends on the rate cycle.
- **Priority:** B.

#### FS57 · `current_debt_spike` — a maturity enters the next twelve months
- **Thesis:** When long-term debt is reclassified as current and cash does not cover it, the firm has a visible refinancing to do. The uncertainty weighs until it is done.
- **Origin:** new.
- **Type · horizon:** event · 1-3 months.
- **Inputs:** `debt_current`, `lt_debt`, `cash`, `st_investments`, `assets` at `avail` (quarterly, faster than the annual maturity table).
- **Construction:** Event: `debt_current`_q − `debt_current`_{q−1} > 3% of `assets` and more than +50%, while `lt_debt` fell by at least half that increase. C = `debt_current`/(`cash` + `st_investments` or 0), capped at 5. Score = −C if C > 1, else 0. Hold 63, or until FS58 fires.
- **Variants:** hold 63 / 126; only firms in the top third of implied rate (FS54); without the C > 1 condition.
- **Predictions:** negative; stronger for high implied rates and in tight credit years; doubt it if positive (the market already priced it and relief dominates).
- **Closest known factor / old idea:** `dx_debt_maturity_wall` (annual table, level). New: a dated quarterly event.
- **Priority:** B.

#### FS58 · `refi_done_relief` — the refinancing is behind the firm
- **Thesis:** Once a pressing maturity has been refinanced, the risk is gone, and holders who avoided the stock return.
- **Origin:** new; rollover-risk logic from Harford, Klasa and Maxwell (2014) (from memory).
- **Type · horizon:** event · 1-3 months.
- **Inputs:** `debt_current`, `lt_debt`, `cash`, `debt_issued_q`, `equity_issued_q` at `avail`; mcap.
- **Construction:** Pressure at q−1: `debt_current`/D ≥ 25% and `debt_current` > `cash`. Event at q: `debt_current` fell ≥ 50% and (`debt_issued_q` + `equity_issued_q`, F0) ≥ 50% of the fall, and cash did not fall by more than half the decline. Score = +(decline in `debt_current`)/mcap, capped at 0.5. Hold 63.
- **Variants:** hold 63 / 126; debt-funded only; pressure defined by the FS57 event in the last 4 quarters.
- **Predictions:** positive; stronger for small, high-rate firms; doubt it if zero (refinancings are announced before the 10-Q, so the news may be spent).
- **Closest known factor / old idea:** none close.
- **Priority:** B.

#### FS59 · `debt_funded_burn` — borrowing to cover an operating shortfall
- **Thesis:** Debt raised to fund acquisitions or buybacks is a choice; debt raised because operations do not cover themselves is a need, and it compounds.
- **Origin:** adapted from Bradshaw, Richardson and Sloan (2006), "The relation between corporate financing activities, analysts' forecasts and stock returns" (from memory), split by use of proceeds.
- **Type · horizon:** drift · 3-12 months.
- **Inputs:** `debt_issued_ttm`, `debt_repaid_ttm`, `cfo_ttm`, `capex_ttm`, `acquisitions_ttm`, `buyback_ttm`, `dividends_paid_ttm`, `assets` at `avail`.
- **Construction:** ND = `debt_issued_ttm` − `debt_repaid_ttm` (F0). Shortfall = max(0, −(`cfo_ttm` − `capex_ttm`)). B = min(max(ND, 0), Shortfall)/`assets`. Score = −B; firms with ND ≤ 0 or no shortfall: 0.
- **Variants:** scaled by mcap; two-year sums; the payout-funding part instead (ND used for buybacks and dividends) as a separate leg; require `op_income_ttm`/`interest_expense_ttm` < 3.
- **Predictions:** negative; stronger for high implied rates; doubt it if the acquisition- and payout-funded legs are equally negative (then use of proceeds does not matter).
- **Closest known factor / old idea:** `dx_nef_xbrl` (0.32), `dx_payout_funding_gap` (0.03). New: the burn-funded leg alone.
- **Priority:** B.

#### FS60 · `deleveraging_fcf` — paying debt down out of cash flow
- **Thesis:** A levered firm that repays debt from free cash flow moves value to equity and lowers its risk each quarter. Earnings-focused investors notice late because the income statement barely changes.
- **Origin:** adapted from Cai and Zhang (2011), "Leverage change, debt overhang, and stock prices" (from memory).
- **Type · horizon:** drift · 3-12 months.
- **Inputs:** `lt_debt`, `debt_current`, `cash`, `st_investments`, `cfo_ttm`, `capex_ttm`, `equity_issued_ttm`, `assets` at `avail`; mcap.
- **Construction:** Net debt N = D − `cash` − `st_investments`. Eligible: N_{t−4}/mcap_{t−4} > 20%, `cfo_ttm` − `capex_ttm` > 0, `equity_issued_ttm`/mcap < 1% (F0), `assets` not down more than 10%. Score = (N_{t−4} − N_t)/mcap_{t−4} for eligible firms; others 0.
- **Variants:** change in D/`assets` for all firms (negative for increases: the paper's variable); two-year window; gross (`debt_repaid_ttm` − `debt_issued_ttm`)/mcap; dummy for D reaching zero.
- **Predictions:** positive; stronger for high starting leverage and high implied rates; doubt it if driven by firms shrinking (asset sales) and not by cash flow.
- **Closest known factor / old idea:** `dx_nef_xbrl` (debt part), leverage. New: funded-from-cash-flow deleveraging of levered firms.
- **Priority:** B.

#### FS61 · `debt_churn` — heavy rolling of short-term borrowings
- **Thesis:** Gross borrowing and repayment several times the debt stock means the firm lives on a revolver or commercial paper. It is exposed to a lender pulling back.
- **Origin:** new.
- **Type · horizon:** quality · 3-12 months.
- **Inputs:** `debt_issued_ttm`, `debt_repaid_ttm`, `lt_debt`, `debt_current`, `cash`, `assets` at `avail`.
- **Construction:** churn = (`debt_issued_ttm` + `debt_repaid_ttm`)/(2 × D̄), F0-strict, capped at 10. Score = −churn where `cash`/`assets` is below the cross-sectional median; 0 otherwise.
- **Variants:** unconditional; change in churn over a year; only churn > 1.
- **Predictions:** negative; stronger in stress years; doubt it if positive (active revolver use marks bank-monitored, healthy firms).
- **Closest known factor / old idea:** none close.
- **Priority:** C. Sign uncertain.

#### FS62 · `noncash_interest_gap` — interest expensed but not paid
- **Thesis:** Interest expense persistently above cash interest means debt that accretes: discount notes, pay-in-kind interest, convertibles. It marks either stress or a capital structure with equity-linked claims.
- **Origin:** new.
- **Type · horizon:** quality · 3-12 months.
- **Inputs:** `interest_expense_ttm`, `interest_paid_ttm`, `lt_debt`, `debt_current` at `avail`.
- **Construction:** G = (`interest_expense_ttm` − `interest_paid_ttm`)/D̄ for firms tagging both; average of the last two annual observations. Score = −G, clipped to [−0.05, 0.10]. Periods ending in 2021-2022 are NaN (the convertible accounting change removed most accretion).
- **Variants:** dummy G > 1.5%; one observation; including 2021-2022.
- **Predictions:** negative; doubt it if it only picks convertible issuers (then it duplicates issuance).
- **Closest known factor / old idea:** accruals (a non-cash expense).
- **Priority:** C.

#### FS63 · `debt_initiation` — an unlevered firm takes on debt
- **Thesis:** A first move into debt changes the firm's risk and usually funds a buyback or a deal. Leverage increases have been followed by lower returns.
- **Origin:** Cai and Zhang (2011) (from memory).
- **Type · horizon:** event · 3-12 months.
- **Inputs:** `lt_debt`, `debt_current`, `assets`, `buyback_ttm`, `acquisitions_ttm`, `cfo_ttm`, `capex_ttm` at `avail`.
- **Construction:** Event: D/`assets` < 1% in each of the previous 8 quarters and > 5% now. Use: recap if `buyback_ttm` > half the new debt; deal if `acquisitions_ttm` > half; burn if free cash flow < 0; else other. Score: −1 for deal and burn, 0 for other, +0.5 for recap. Hold 252.
- **Variants:** all uses −1; hold 126 / 252; threshold 5% / 10%.
- **Predictions:** deal and burn negative; doubt it if recap is the most negative.
- **Closest known factor / old idea:** leverage change.
- **Priority:** C. Few events.

#### FS64 · `refi_intensity_premium` — short-maturity leverage as priced risk
- **Thesis:** Equity of firms whose debt matures soon is more exposed to systematic risk and should earn a premium.
- **Origin:** Friewald, Nagler and Wagner (2022), "Debt refinancing and equity returns" (checked: short-term leverage, maturity under three years, carries a positive premium; long-term leverage does not).
- **Type · horizon:** risk premium · 3-12 months.
- **Inputs:** `debt_due_1y` … `debt_due_5y`, `debt_due_after5y` at `avail`; mcap.
- **Construction:** RI = (`debt_due_1y` + `debt_due_2y` + `debt_due_3y`)/sum of all six buckets. Score = RI × D/(D + mcap). Unlevered: 0. No maturity table: NaN.
- **Variants:** RI alone; one-year bucket only; excluding firms with `op_income_ttm`/`interest_expense_ttm` < 1.5.
- **Predictions:** positive; stronger outside distress; doubt it if negative as the old maturity-wall result hinted (then the distress reading wins in our sample).
- **Closest known factor / old idea:** `dx_debt_maturity_wall` (−0.02), which took the distress view with the opposite sign and a coverage filter.
- **Priority:** C. Opposite-signed relative of a failed old idea.

## I. M&A, goodwill and write-downs

Deal quarter, used below: `acquisitions_q`/`assets`_{q−1} > 2% (F0), or a stock deal: Δ(`goodwill` + `intangibles`)/`assets`_{q−1} > 5% with adj Δshares > 3% and `acquisitions_q`/`assets`_{q−1} < 2%. Nonfin.

#### FS65 · `acq_financing_mix` — how a deal was paid for
- **Thesis:** Acquirers pay with stock when it is expensive and with borrowed money when lenders agree the deal is sound. Stock-financed acquirers underperform; debt-financed ones do not.
- **Origin:** Loughran and Vijh (1997), "Do long-term shareholders benefit from corporate acquisitions?"; Harford (1999) for cash-rich acquirers (both from memory).
- **Type · horizon:** event · 3-12 months.
- **Inputs:** `acquisitions_q`, `goodwill`, `intangibles`, `shares_bs`, `equity_issued_q`, `debt_issued_q`, `debt_repaid_q`, `cash`, `assets` at `avail`; closes.
- **Construction:** For a deal quarter and the quarter before: stock = max(0, adj Δshares × mean close − `equity_issued`); debt = max(0, `debt_issued` − `debt_repaid`); price = `acquisitions` + stock; internal = max(0, price − stock − debt). Shares w_s, w_d, w_c of price. Score = −w_s + 0.5·w_d − 0.5·w_c·1[`cash`/`assets` two quarters earlier was above the SIC2 median by 10 points]. Hold 252; non-acquirers 0.
- **Variants:** stock leg only; hold 126 / 252; deals above 5% / 10% of assets; without the excess-cash term.
- **Predictions:** stock negative, debt neutral to positive, hoarded-cash negative; stronger for large deals; doubt it if all three legs are equally negative (then it is acquisitiveness: FS66).
- **Closest known factor / old idea:** `dx_acq_vs_organic_growth` (0.72), net issuance. New: the financing split.
- **Priority:** B.

#### FS66 · `acq_programmatic_vs_bigbang` — many small deals against one large one
- **Thesis:** Firms that buy small businesses regularly have a process and integrate well. A single transforming deal, above all a first one, tends to destroy value.
- **Origin:** adapted from Fuller, Netter and Stegemoller (2002) on frequent acquirers (from memory); the programmatic/big-bang contrast is a practitioner finding.
- **Type · horizon:** event · 3-12 months.
- **Inputs:** `acquisitions_q`, `goodwill`, `intangibles`, `assets` at `avail`.
- **Construction:** Over 12 quarters: n = quarters with `acquisitions_q`/`assets` > 0.25% (F0); big = largest quarterly (`acquisitions_q` or stock-deal Δ(goodwill + intangibles))/`assets`. Programmatic (n ≥ 6 and big < 10%): +1. Big bang (big ≥ 20% within the last 4 quarters): −1, and −1.5 if n ≤ 1 in the 12 quarters before it. Others 0.
- **Variants:** thresholds 15% / 20% / 30%; window 8 / 12 quarters; big-bang leg only.
- **Predictions:** programmatic positive, big bang negative; doubt it if programmatic is negative (roll-ups hiding weak organic growth: see FS67).
- **Closest known factor / old idea:** `dx_acq_vs_organic_growth`, asset growth (−0.14).
- **Priority:** B.

#### FS67 · `organic_growth_implied` — headline growth minus what was bought
- **Thesis:** Acquirers report total growth. Taking out an estimate of bought revenue shows firms whose own business is flat or shrinking behind a growing top line.
- **Origin:** new.
- **Type · horizon:** drift · 3-12 months.
- **Inputs:** `revenue_ttm`, `acquisitions_ttm` at `avail`; EV; stock-deal value from FS65.
- **Construction:** Multiple k = the firm's EV/`revenue_ttm` four quarters ago, floored at 0.5 and capped at 10. Bought revenue = (`acquisitions_ttm` + stock-deal value)/k. OG = (`revenue_ttm` − `revenue_ttm`,−4 − bought revenue)/`revenue_ttm`,−4. Score = OG − reported growth = −bought revenue/`revenue_ttm`,−4, plus an extra −0.05 when reported growth > 0 and OG < 0. Non-acquirers 0.
- **Variants:** k = SIC2 median EV/sales; OG itself; the dummy alone; half-year convention (bought revenue × 0.5 for deals in the last two quarters).
- **Predictions:** negative for bought growth; stronger for serial acquirers; doubt it if it equals the old asset-based split (correlation above 0.8).
- **Closest known factor / old idea:** `dx_acq_vs_organic_growth` (0.72) on assets. This is on revenue and flags negative organic growth.
- **Priority:** B.

#### FS68 · `ppa_goodwill_share` — how much of the price went to goodwill
- **Thesis:** Goodwill is not amortised, so allocating more of a purchase price to it flatters later earnings; it is also the part of the price nobody can verify. A high goodwill share signals overpayment and later impairment.
- **Origin:** Shalev, Zhang and Zhang (2013) on purchase price allocation; Gu and Lev (2011), "Overpriced shares, ill-advised acquisitions, and goodwill impairment" (both from memory).
- **Type · horizon:** quality · 3-12 months.
- **Inputs:** `goodwill`, `intangibles`, `acquisitions_q`, stock-deal value at `avail`.
- **Construction:** For each deal quarter: GS = Δ`goodwill`/price (price as in FS65), clipped to [0, 1.2]. Firm GS = price-weighted mean over deal quarters in the last 12 quarters. Score = −GS for firms with deals summing to more than 5% of assets; others 0.
- **Variants:** Δgoodwill/(Δgoodwill + max(Δintangibles, 0)); 8 / 12 quarters; stock deals only.
- **Predictions:** negative; stronger for stock-paid deals; doubt it if GS just separates industries (service firms have few identifiable intangibles; industry neutralisation should handle it).
- **Closest known factor / old idea:** `dx_goodwill_impairment_risk` (0.56).
- **Priority:** B.

#### FS69 · `impairment_aftermath` — after a goodwill write-down
- **Thesis:** Impairments come in series, and the first admits less than the full problem. A firm with much goodwill left keeps disappointing; one that wrote nearly all of it off has cleared the decks.
- **Origin:** adapted from Li, Shroff, Venkataraman and Zhang (2011), "Causes and consequences of goodwill impairment losses" (from memory).
- **Type · horizon:** event · 3-12 months.
- **Inputs:** `goodwill_impairment_q`, `goodwill`, `assets` at `avail`; mcap.
- **Construction:** Event: `goodwill_impairment_q` > 0.5% of `assets`. Left = `goodwill` after/(`goodwill` after + impairment). Score = −(`goodwill` after/mcap, capped at 1) if Left > 25%; +0.5 if Left ≤ 25%. Hold 126.
- **Variants:** hold 63 / 126 / 252; interim impairments (fiscal Q1-Q3: a triggering event) weighted 1.5×; `asset_impairment_q` events as a separate leg; negative leg only.
- **Predictions:** much goodwill left negative, clean slate positive; doubt it if both legs are positive (pure big-bath recovery; then merge with FS74).
- **Closest known factor / old idea:** `dx_goodwill_impairment_risk` predicts impairments; this trades after them.
- **Priority:** B.

#### FS70 · `impairment_test_window` — market value below book ahead of the annual test
- **Thesis:** When market cap has been below book equity for months and goodwill is large, auditors force a write-down at the annual test. The date is roughly known. The question is whether the headline loss still moves the price.
- **Origin:** new; trigger logic from Ramanna and Watts (2012) (from memory).
- **Type · horizon:** event · 1-3 months.
- **Inputs:** `goodwill`, `equity` at `avail`; daily mcap; the date of the last 10-K.
- **Construction:** gap(t) = min(`goodwill`, max(0, `equity` − mcap))/mcap. Eligible if gap > 0 on at least 50 of the last 63 sessions. Window: from 110 days before to the expected 10-K date (last 10-K `avail` + 365 days), ending when the 10-K arrives. Score = −gap in the window, 0 outside. Second leg: +gap for 21 sessions after a 10-K that reported `goodwill_impairment` > 0.
- **Variants:** always on (no window); window leg only; relief leg only; gap persistence 6 / 12 months.
- **Predictions:** negative in the window, positive after; doubt it if the window leg is positive (fully priced; then keep only the relief leg).
- **Closest known factor / old idea:** `dx_goodwill_impairment_risk` (0.56): goodwill × low return among cheap stocks, always on. New: the direct accounting trigger and the test calendar.
- **Priority:** B.

#### FS71 · `impairment_contagion` — a peer writes down, who is next
- **Thesis:** An impairment reveals that an industry's acquired assets are worth less. Peers carrying the same kind of goodwill with weak returns are next, and their prices adjust over weeks.
- **Origin:** new.
- **Type · horizon:** event · weeks.
- **Inputs:** `goodwill_impairment_q`, `restructuring_q`, `goodwill`, `assets`, `op_income_ttm`, `equity` at `avail`; SIC2; mcap.
- **Construction:** Trigger: firm j reports `goodwill_impairment_q` > 2% of `assets` (session = its `avail`). For each session, T_ind = number of triggers in the SIC2 in the last 21 sessions. Vulnerability V_i = pct(`goodwill`/`assets`) × pct(−`op_income_ttm`/`assets`) × 1[mcap/`equity` < 1.5], percentiles within SIC2; firms that triggered themselves excluded. Score = −V_i × min(T_ind, 3).
- **Variants:** window 10 / 21 / 42; trigger size 1% / 2% / 5%; `restructuring_q` > 1% of revenue as the trigger; peers from the geographic graph of FS20.
- **Predictions:** negative; stronger in industries with few triggers before (a first write-down is news); doubt it if it is the old impairment-risk score with a switch (compare the always-on V).
- **Closest known factor / old idea:** `dx_goodwill_impairment_risk`; industry lead-lag.
- **Priority:** B. Only 2-digit SIC is available; finer peers would help.

#### FS72 · `restructuring_first_vs_serial` — a first restructuring against a habit of them
- **Thesis:** A first restructuring charge starts cost cuts that lift margins later. A firm that books one every quarter is using "one-time" charges to hold ordinary costs out of the numbers people look at.
- **Origin:** adapted from Atiase, Platt and Tse (2004) on restructuring and later performance, and Cready, Lopez and Sisneros (2010) on recurring non-recurring items (both from memory).
- **Type · horizon:** event · 3-12 months.
- **Inputs:** `restructuring_q`, `revenue_ttm` at `avail`.
- **Construction:** Charge quarter: `restructuring_q` > 0.4% of `revenue_ttm`/4 (F0-strict). n = charge quarters in the previous 12. First (n = 0 and a charge now): +1, hold 252. Serial (n ≥ 8): −1 while it holds. Others 0.
- **Variants:** hold 126 / 252; first charge scaled by size; serial threshold 6 / 8 / 10; first-charge leg only when the operating margin is below its 3-year mean.
- **Predictions:** first positive, serial negative; doubt it if the first-charge leg is negative for 6 months and positive later (then lag the entry by 126 sessions).
- **Closest known factor / old idea:** `dx_nongaap_gap` (0.40).
- **Priority:** B.

#### FS73 · `special_items_anniversary` — an easy comparison one year after a write-off
- **Thesis:** A large charge depresses a quarter's earnings. Four quarters later the comparison is easy, and the market does not fully expect the jump.
- **Origin:** Burgstahler, Jiambalvo and Shevlin (2002), "Do stock prices fully reflect the implications of special items for future earnings?" (checked: small significant abnormal returns in the 3-day window four quarters after the special item).
- **Type · horizon:** event · weeks.
- **Inputs:** `goodwill_impairment_q`, `asset_impairment_q`, `restructuring_q`, `assets` at `avail`; `earnings_ann` sessions.
- **Construction:** SI_q = (sum of the three charges, F0)/`assets`; event quarter if SI_q > 0.5%. Expected release of q+4: E = session of the q+3 release + the firm's median gap between consecutive releases over the previous 3 years. Score = +min(SI_q, 0.10) from 10 sessions before E through the actual q+4 release session; 0 otherwise. If the same charge recurs in q+3 the event is cancelled.
- **Variants:** entry 5 / 10 / 20 sessions before E; holding 5 more sessions after the release; restructuring only; firms without a charge in q+1 to q+3 only.
- **Predictions:** positive; stronger in the smaller half; doubt it if the return is all on the release day and reverses.
- **Closest known factor / old idea:** `dx_ea_seasonality` (0.17). New: a known base effect from one-off charges.
- **Priority:** B.

#### FS74 · `bath_dna_relief` — write-downs lower future depreciation
- **Thesis:** Writing assets down removes their future depreciation and amortisation. Reported margins rise for years with no change in the business, and investors anchored on earnings respond.
- **Origin:** adapted from Elliott and Shaw (1988) on write-offs as big baths (from memory).
- **Type · horizon:** drift · 3-12 months.
- **Inputs:** `asset_impairment_ttm`, `dna_ttm`, `ppe`, `intangibles` at `avail`; mcap.
- **Construction:** Base = (`ppe` + `intangibles`) four quarters ago. Relief = `asset_impairment_ttm` × (`dna_ttm`,−4/Base), the annual charge removed. Score = relief/mcap, F0, shown for 252 sessions after the impairment year.
- **Variants:** relief/`op_income_ttm`; two-year sum; excluding firms with a second impairment within the hold.
- **Predictions:** positive; doubt it if negative for the whole year (impairment as bad news dominates).
- **Closest known factor / old idea:** accruals (a large negative accrual).
- **Priority:** C.

#### FS75 · `stealth_divestiture` — goodwill leaves without a write-down
- **Thesis:** Goodwill and intangibles that fall with no impairment mean a business was sold. Sellers refocus and outperform.
- **Origin:** adapted from John and Ofek (1995), "Asset sales and increase in focus" (from memory).
- **Type · horizon:** event · 3-12 months.
- **Inputs:** `goodwill`, `intangibles`, `goodwill_impairment_ttm`, `asset_impairment_ttm`, `dna_ttm`, `revenue_ttm`, `assets` at `avail`.
- **Construction:** Over four quarters: drop = −Δ(`goodwill` + `intangibles`)/`assets`,−4. Event: Δ`goodwill` < −2% of `assets`, impairments (F0) explain less than half of the goodwill fall, and `revenue_ttm` fell or grew less than 2%. Score = +drop, hold 252.
- **Variants:** hold 126 / 252; require net debt to fall (proceeds used to repay); confirm with a vanished segment where the segment table covers the firm.
- **Predictions:** positive; doubt it if currency translation explains the falls (firms with high foreign share: exclude when the fall is under 5%).
- **Closest known factor / old idea:** asset growth (negative growth), FS4.
- **Priority:** C.

#### FS76 · `intangible_runoff` — amortisation about to end
- **Thesis:** When acquired intangibles are nearly amortised, the charge stops and reported earnings step up. The date is predictable from the balance.
- **Origin:** new.
- **Type · horizon:** drift · 3-12 months.
- **Inputs:** `intangibles`, `acquisitions_q`, `asset_impairment_q` at `avail`; mcap.
- **Construction:** Quarterly amortisation a_q = −Δ`intangibles` in quarters with no deal and no impairment (F0); A = 4 × median a_q over the last 8 such quarters, A > 0. Life L = `intangibles`/A. Score = A/mcap if L < 2 years, else 0.
- **Variants:** L < 1 / 2 / 3 years; A/|`net_income_ttm`|; continuous A/mcap × max(0, 1 − L/3).
- **Predictions:** positive; doubt it if firms near run-off simply acquire again (check deals during the hold).
- **Closest known factor / old idea:** none close.
- **Priority:** C.

## J. Reporting behaviour

Vintage machinery used by FS77-83. From `facts.parquet`, original 10-K and 10-Q filings only unless stated. For a filing A and an earlier period p (same `start` and `end`) of item x: first(x, p) = the value in the earliest filing of that period; comp(x, p, A) = the value filing A gives for p. Revision rev(x, p, A) = comp − first, counted once per (x, p), at the first filing that shows it. Split-affected items (`eps`, share counts) are left out. Known at A's `filed` + 1 day (or the acceptance rule). **Adoption mask:** comparatives recast because every firm adopted a new standard are not signals. Mask revisions first shown in filings for fiscal years beginning in the adoption year of: the 2017 change that moved excess tax benefits on stock pay into operating cash flow (`cfo`); the 2018 cash-flow classification and restricted-cash changes (`cfo`, `cash`); the 2018 pension-cost presentation change (`op_income`); ASC 606 full-retrospective adoption in 2018 (`revenue`, `cogs`, `sga`, `op_income`); ASC 842 in 2019 (`assets`). The mask is by fiscal year and item; a variant keeps the masked revisions to show their size.

#### FS77 · `cfo_reclass_up` — last year's operating cash flow quietly raised
- **Thesis:** Firms that want a better operating cash flow move items between the sections of the cash-flow statement. The change shows as a prior-period CFO that is higher in the comparative column than when first reported, with net income unchanged. It marks a firm managing the number investors treat as hard to manage.
- **Origin:** adapted from Lee (2012), "Incentives to inflate reported cash from operations using classification and timing" (checked: firms shift items between cash-flow categories; incentives are distress, rating cut-offs, cash-flow forecasts). The use of comparative columns to see it is new.
- **Type · horizon:** event · 3-12 months.
- **Inputs:** `facts.parquet` vintages of `cfo`, `net_income`, `assets`; known at `filed` + 1.
- **Construction:** For each filing A and comparative period p (annual or year-to-date): rc = rev(`cfo`, p, A)/first(`assets`, p); rn = rev(`net_income`, p, A)/first(`assets`, p). Event if rc > 0.25% and rc > 2% of |first(`cfo`, p)| and |rn| < 0.05%, after the adoption mask. Value = −rc for upward events, +0.25·|rc| for the mirror-image downward ones. Score = sum of values over events known in the last 252 sessions, clipped ±0.05.
- **Variants:** window 126 / 252 / 504; thresholds 0.1% / 0.25% / 0.5% of assets; upward leg only; count of events instead of size; unmasked.
- **Predictions:** upward recasts negative; stronger for levered firms and firms with low CFO relative to net income; doubt it if events cluster in 2017-2018 despite the mask (then the mask is incomplete, not the idea wrong: check by year first).
- **Closest known factor / old idea:** `dx_stealth_restatement` (0.83) revised net income and equity only. Cash-flow reclassification with unchanged income is a different behaviour. Also accruals (0.92), which this may improve by flagging inflated CFO.
- **Priority:** A. A published mechanism, visible only with every vintage and exact dates.

#### FS78 · `opinc_reclass_shift` — costs moved below the operating line
- **Thesis:** A prior-period operating income that is higher in the comparative than when first reported, with revenue and net income unchanged, means costs were reclassified out of operating expenses. The firm is polishing the "core" number, and the current period gets the same treatment.
- **Origin:** adapted from McVay (2006), "Earnings management using classification shifting" (from memory). The vintage-based detection is new.
- **Type · horizon:** event · 3-12 months.
- **Inputs:** `facts.parquet` vintages of `op_income`, `revenue`, `net_income`; `filed` + 1.
- **Construction:** For filing A and period p (quarter, year to date or annual): ro = rev(`op_income`, p, A)/|first(`revenue`, p)|; rr = rev(`revenue`, p, A)/|first(`revenue`, p)|; rn = rev(`net_income`, p, A)/|first(`revenue`, p)|. Event if ro > 0.2%, |rr| < 0.5% (not a discontinued-operations recast) and |rn| < 0.1%, after the adoption mask. Value = −ro; mirror-image downward events +0.25·|ro|. Score = sum over events known in the last 252 sessions, clipped ±0.05.
- **Variants:** window 126 / 252 / 504; threshold 0.1% / 0.2% / 0.5% of revenue; upward only; `gross_profit` in place of `op_income`; count of events.
- **Predictions:** upward recasts negative; stronger for firms whose operating margin fell on the first-reported basis; doubt it if the downward leg is equally negative (then any recast is bad and FS81 covers it).
- **Closest known factor / old idea:** `dx_stealth_restatement`; `dx_nongaap_gap` (0.40). The data card shows operating income differs from its first report in 12% of periods, so events are frequent.
- **Priority:** A.

#### FS79 · `lowered_base_growth` — growth measured against a base that was cut
- **Thesis:** Headline year-on-year growth uses the comparative printed in today's filing. If last year's quarter was revised down since it was first reported, headline growth is inflated against what investors originally saw. The market reacts to the headline and gives part of it back.
- **Origin:** new.
- **Type · horizon:** reversal and overreaction · 1-3 months.
- **Inputs:** `facts.parquet` vintages of `revenue` and `net_income` (quarters); the 10-Q or 10-K's `filed` + 1.
- **Construction:** At the filing for quarter q: B_x = (comp(x, q−4, A) − first(x, q−4))/|first(x, q−4)| for x = revenue and net income. Skip if |B_rev| > 5% (discontinued operations: growth on a continuing basis is a fair presentation), and apply the adoption mask. B = B_rev if |B_rev| > 0.5%, else 0.25·B_ni if |B_ni| > 2% (capped ±0.5), else 0. Score = B (a lowered base is negative), hold 63.
- **Variants:** revenue only; net income only; hold 21 / 63 / 126; including the discontinued-operations cases; year-to-date comparatives.
- **Predictions:** lowered base negative, raised base positive; stronger when the inflated headline growth crossed zero or the prior year's growth; doubt it if lowered bases are followed by positive returns (the recast then reflects a cleaner continuing business).
- **Closest known factor / old idea:** `dx_stealth_restatement` scores the revision itself over 6 months; this scores its effect on the growth the market sees at one earnings date. Our `eps_sue` and `revenue_sue` use first-reported bases, so the two measures of growth differ exactly here.
- **Priority:** B.

#### FS80 · `disc_ops_recast` — prior revenue cut because a business is leaving
- **Thesis:** A large downward recast of prior revenue with net income unchanged is the presentation of discontinued operations: a business is being sold or spun. Refocusing firms have done well, and the remaining company's numbers look cleaner.
- **Origin:** adapted from the corporate-focus literature (Comment and Jarrell 1995; John and Ofek 1995, from memory).
- **Type · horizon:** event · 3-12 months.
- **Inputs:** `facts.parquet` vintages of `revenue`, `net_income`; `filed` + 1.
- **Construction:** Event: rev(`revenue`, p, A)/first(`revenue`, p) < −5% with |rev(`net_income`, p, A)| < 0.5% of first revenue, first occurrence in 8 quarters. Score = +min(|revenue cut|, 0.5), hold 252.
- **Variants:** hold 126 / 252; threshold 5% / 10%; split by whether the remaining business's operating margin (comparative) is above the first-reported one (a low-margin business left).
- **Predictions:** positive; stronger when a low-margin business left; doubt it if negative (firms sell under duress).
- **Closest known factor / old idea:** FS4, FS75 (the same event seen through segments and through goodwill).
- **Priority:** C.

#### FS81 · `chronic_reviser` — firms whose numbers keep changing
- **Thesis:** A firm that often revises what it reported has weak controls or flexible accounting. Its numbers deserve less trust, and such firms carry more bad surprises.
- **Origin:** new; related to work on small "revision" restatements (Tan and Young 2015, from memory).
- **Type · horizon:** quality · 3-12 months.
- **Inputs:** `facts.parquet` vintages of `revenue`, `op_income`, `net_income`, `cfo`, `equity`; `filed` + 1.
- **Construction:** Over filings known in the last 12 quarters: share of (item, period) comparatives with |rev|/|first| > 1%, after the adoption mask and excluding discontinued-operations recasts (FS80). At least 20 comparatives. Score = −share.
- **Variants:** 8 / 12 / 20 quarters; threshold 1% / 5%; income-statement items only; including numeric amendments (FS83) with weight 3.
- **Predictions:** negative; stronger in the smaller half; doubt it if acquirers explain it (acquisition accounting revises comparatives: control for FS66).
- **Closest known factor / old idea:** `dx_stealth_restatement` (event), `dx_reporting_opacity` (0.28). New: a slow frequency measure; also a conditioner.
- **Priority:** B.

#### FS82 · `gross_margin_recast` — costs moved from cost of sales to overheads
- **Thesis:** Reclassifying costs from cost of revenue to SG&A raises gross margin with operating income unchanged. Gross margin is watched closely in many industries, so the recast is a way to flatter it.
- **Origin:** new; classification-shifting logic from McVay (2006) (from memory).
- **Type · horizon:** event · 3-12 months.
- **Inputs:** `facts.parquet` vintages of `cogs`, `sga`, `op_income`, `revenue`; `filed` + 1.
- **Construction:** Event: rev(`cogs`, p, A)/first(`revenue`, p) < −0.3%, rev(`sga`, p, A) of opposite sign and at least half the size, |rev(`op_income`)| < 0.1% of revenue, adoption mask applied. Score = rev(`cogs`)/revenue (negative for a flattering recast), summed over 252 sessions.
- **Variants:** window 126 / 252; without the SG&A condition; mirror-image events as positive.
- **Predictions:** negative; doubt it if too few events (cost of revenue is tagged by 55% of names).
- **Closest known factor / old idea:** `dx_gm_surprise` (0.25).
- **Priority:** C.

#### FS83 · `amendment_number_change` — amended filings that change the numbers
- **Thesis:** Most amendments add exhibits or proxy information. The ones that change reported figures correct errors, and error corrections are followed by more bad news. Many small corrections come with no separate announcement.
- **Origin:** adapted from the restatement literature (Palmrose, Richardson and Scholz 2004; Hennes, Leone and Miller 2008, from memory).
- **Type · horizon:** event · 1-3 months.
- **Inputs:** `facts.parquet` rows with `form` 10-K/A or 10-Q/A against the original filing of the same period; `filings.parquet` acceptance time.
- **Construction:** For each amendment with financial facts: d_x = (amended − original)/first(`assets`) for x in `revenue`, `net_income`, `op_income`, `cfo`, `assets`, `equity` of the amended period. Numeric if any |d_x| > 0.05%. Score = −(1 + 20·|d_net_income|, capped at 3) for numeric amendments; 0 for others. Hold 126 from acceptance.
- **Variants:** hold 63 / 126 / 252; 10-Q/A only; downward income changes only; amendments filed more than 30 days after the original only.
- **Predictions:** negative; stronger for income-reducing changes and small firms; doubt it if the whole move precedes the amendment (a non-reliance notice came first; the filings cluster holds those).
- **Closest known factor / old idea:** `dx_stealth_restatement`. New: amendments as the vehicle, separated by whether numbers changed.
- **Priority:** B.

#### FS84 · `release_10q_gap_change` — the 10-Q is slower than usual after the release
- **Thesis:** The time a firm needs between its earnings release and its 10-Q is a routine. When the 10-Q is late against that routine, something is still being settled with the auditors, and what arrives tends to be worse.
- **Origin:** new; related to the late-filing literature (Bartov, DeFond and Konchitchki on untimely filings, from memory).
- **Type · horizon:** event · 1-3 months.
- **Inputs:** `filings.parquet`: 8-K item 2.02 acceptance, 10-Q and 10-K acceptance; period ends.
- **Construction:** g_q = sessions from the release to the 10-Q/10-K for the same period. Norm = median of the previous 8 gaps of the same form; spread = max(1.48 × their median absolute deviation, 1). (1) Overdue leg, in real time: from the session when the elapsed gap exceeds norm + 3 × spread until the filing arrives, score −1. (2) After arrival: score = −clip((g_q − norm)/spread, −3, 3)/3, hold 42.
- **Variants:** overdue leg only; hold 21 / 42 / 63; switch from same-day filing (gap 0 in 6 of the last 8) to a gap of 3+ sessions as a dummy; 10-Q only.
- **Predictions:** late negative, early mildly positive; stronger for the overdue leg and for small firms; doubt it if the result equals the old lag-from-period-end idea (correlation above 0.8).
- **Closest known factor / old idea:** the old `filing_lag_chg` (lag from the period end against own history). New: the post-release part alone and a real-time overdue state.
- **Priority:** B.

#### FS85 · `nt_resolution` — how a late-filing notice ends
- **Thesis:** A late-filing notice opens a period of doubt. If the filing then arrives inside the grace period with unchanged comparatives, the doubt was unfounded and the price recovers. If it runs past the grace period or arrives with revisions, worse follows.
- **Origin:** new on the outcome split; the notice effect itself is in the late-filer literature (from memory).
- **Type · horizon:** event · weeks.
- **Inputs:** `filings.parquet`: NT 10-Q and NT 10-K acceptance, the subsequent 10-Q/10-K acceptance; `facts.parquet` for revisions.
- **Construction:** After a notice: grace = 5 calendar days (10-Q) or 15 (10-K) after the original deadline, approximated as the notice date + 5 or + 15. (a) Filing arrives within grace with no FS77/FS78/FS83 event and no revision above 1% in net income comparatives: +1 for 21 sessions. (b) Grace passes with no filing: −1 until it arrives. (c) Filing arrives after grace or with revisions: −1 for 63 sessions.
- **Variants:** NT 10-K only; hold 21 / 42; leg (a) only; first notice in 3 years only.
- **Predictions:** (a) positive, (b) and (c) negative; stronger for first-time late filers; doubt it if (a) is negative (any notice is bad).
- **Closest known factor / old idea:** the filings cluster's notice events. New: conditioned on the outcome, which needs the vintages.
- **Priority:** B.

#### FS86 · `offhours_filing_switch` — a 10-Q filed at an unusual hour
- **Thesis:** Firms file at habitual times. A switch to late evening or Friday after the close is a way to release bad detail when few are watching.
- **Origin:** adapted from deHaan, Shevlin and Thornock (2015), "Market (in)attention and the strategic scheduling and timing of earnings announcements" (from memory).
- **Type · horizon:** event · weeks.
- **Inputs:** `filings.parquet` acceptance time of 10-Q and 10-K.
- **Construction:** Buckets: before 9:30, 9:30-16:00, 16:00-17:30, after 17:30, each also flagged Friday. Event: accepted after 17:30 New York time, or on a Friday after 16:00, when at most 1 of the firm's previous 8 filings of that form was. Score −1, hold 21 from the first session it is usable.
- **Variants:** hold 10 / 21 / 42; Friday only; the reverse switch (usually late, now in trading hours) as +1.
- **Predictions:** negative; doubt it if zero (the paper finds managers try this but the market is mostly not fooled).
- **Closest known factor / old idea:** none in the old library.
- **Priority:** C.

#### FS87 · `fiscal_year_change` — a transition-period report
- **Thesis:** Changing the fiscal year end creates a stub period outside normal comparisons, where weak results can sit unnoticed, and it breaks the seasonal history analysts use.
- **Origin:** Du and Zhang (2013), "Orphans deserve attention: financial reporting in the missing months when corporations change fiscal year" (checked that the paper exists and studies reporting in the stub period; its findings recalled from memory).
- **Type · horizon:** event · 3-12 months.
- **Inputs:** `filings.parquet` forms 10-KT and 10-QT; `acquisitions_ttm`, `assets`.
- **Construction:** Event at acceptance of a 10-KT or 10-QT, first in 3 years. Score −1, hold 252; 0 if `acquisitions_ttm`/`assets` > 10% (a merger aligning year ends).
- **Variants:** hold 126 / 252; all events; only stubs of 4+ months (from `facts.parquet` `start`/`end`).
- **Predictions:** negative; doubt it if there are fewer than about 15 events a year in the universe.
- **Closest known factor / old idea:** none.
- **Priority:** C. Rare.

#### FS88 · `line_item_withdrawal` — a firm stops reporting a line it used to report
- **Thesis:** Firms choose how finely to break out their statements. Dropping a line (cost of revenue, operating income, R&D, an inventory stage, backlog) removes a number that had started to tell a bad story.
- **Origin:** new; disclosure-withholding logic (Verrecchia 1983, from memory).
- **Type · horizon:** event · 3-12 months.
- **Inputs:** `facts.parquet` and `facts_ext.parquet`: which items each original 10-K and 10-Q tags; `filed` + 1.
- **Construction:** Watched items: weight 1 for `cogs`, `gross_profit`, `op_income`; 0.5 for `rnd`, `sga`, `inv_raw`, `inv_wip`, `inv_fg`, `receivables`, `allowance_doubtful`, `warranty`, `rpo`, `buyback_auth_left`. Compare like with like (10-K against 10-Ks, 10-Q against 10-Qs). Withdrawal: an item present in each of the firm's previous 6 filings of that form and absent in the current one, where the item (not a single tag) is absent, so tag switches inside an item do not count. `gross_profit` counts only if `cogs` also vanished. Not counted in fiscal years of ASC 606 or ASC 842 adoption for the affected items. Score = −Σ weights of items withdrawn in filings known in the last 126 sessions.
- **Variants:** hold 126 / 252; confirmed version (absent in two consecutive filings; one quarter slower, fewer false events); income-statement items only; positive leg for lines newly reported after 6 absences (2014 on).
- **Predictions:** negative; stronger when the withdrawn line had been deteriorating (falling gross margin, rising finished goods) in its last reports; doubt it if events bunch in a few months (a taxonomy or vendor artefact).
- **Closest known factor / old idea:** `dx_reporting_opacity` (level of tag counts and digit tests, 0.28). New: a dated withdrawal of a specific line.
- **Priority:** A. Simple, dated, on all 2,000 names, and not in the old library.

#### FS89 · `item_count_change` — reporting more or less detail overall
- **Thesis:** A firm that breaks out more lines than last year is reducing uncertainty about itself; one that reports fewer is raising it.
- **Origin:** adapted from Hoitash and Hoitash (2018) on XBRL-based reporting complexity (from memory); the change, not the level, is used.
- **Type · horizon:** quality · 3-12 months.
- **Inputs:** items present in each fiscal year's first 10-K, from `facts.parquet` and `facts_ext.parquet`.
- **Construction:** N_t = number of items with a value among the roughly 70, leaving out mandated newcomers (`rpo`, `op_lease_liab`, `deferred_rev`, `lease_commitments`) and event items (impairments, `restructuring`, `acquisitions`, `equity_issued`, `debt_issued`, `debt_repaid`, `buyback*`). Score = N_t − N_{t−1}, shown for 252 sessions.
- **Variants:** two-year change; level N residualised on log assets and SIC2 (negative: complexity); balance-sheet and notes items only.
- **Predictions:** more detail positive; doubt it if driven by 2012-2014 (tagging detail was still phasing in; start in 2014).
- **Closest known factor / old idea:** `dx_reporting_opacity`.
- **Priority:** C.

#### FS90 · `fourteen_week_quarter` — the extra week and its anniversary
- **Thesis:** Firms on a 52/53-week calendar have a 14-week quarter every five or six years. Revenue in it is about 7% higher for no business reason, and a year later the comparison is that much harder. Analysts and investors do not fully adjust, and the dates are known in advance.
- **Origin:** Johnston, Leone, Ramnath and Yang (2012), "14-week quarters" (checked: predictable forecast errors and returns in 14-week quarters). The anniversary leg is new.
- **Type · horizon:** event · weeks.
- **Inputs:** `facts.parquet` `start` and `end` of quarterly and annual `revenue` facts; `earnings_ann` sessions.
- **Construction:** Length of a quarter = `end` − `start` in days. Long quarter: 96-100 days for a firm whose other quarters are 89-93. (1) Anniversary leg: for the quarter four quarters after a long one, score −1 from 10 sessions before its expected release (as E in FS73) through the release session. (2) Anticipation leg: from at least 4 past fiscal year-end dates infer the rule ("last given weekday of the month" or "given weekday nearest the month end"); the next year end is the last one + 364 or + 371 days by that rule. If + 371, the coming year has a long quarter, placed in the fiscal quarter that was long last time (fiscal Q4 if never seen). Score +1 from 10 sessions before that quarter's expected release through the release.
- **Variants:** entry 5 / 10 / 20 sessions before; holding 5 or 21 sessions after the release; each leg alone; SIC2 52-59 and 20, 35, 36 only.
- **Predictions:** anticipation leg positive, anniversary leg negative; stronger in the smaller half; doubt it if the legs have the same sign or if nothing is earned before the release day.
- **Closest known factor / old idea:** `dx_ea_seasonality` (0.17). New: a calendar distortion with a known date. Note for FU-C: `eps_sue` and `revenue_sue` are distorted in exactly these quarters.
- **Priority:** A. Published, checked, cheap to build, and the anniversary leg is untested.

#### FS91 · `eps_rounding` — earnings per share that keep rounding up
- **Thesis:** EPS is reported to the cent. A firm whose unrounded EPS lands just above the half-cent far more often than just below is nudging the number. Such firms restate more.
- **Origin:** Malenko and Grundfest, "Quadrophobia: strategic rounding of EPS data" (from memory).
- **Type · horizon:** quality · 3-12 months.
- **Inputs:** `net_income_q`, `eps_q` (release-dated); diluted weighted-average shares from `class_shares.parquet` (`member` null), else `shares_wavg` when its tag is diluted.
- **Construction:** u = 100 × `net_income_q`/diluted shares (cents). f = fractional part of u. Up = f in [0.5, 0.6); miss = f in [0.4, 0.5). Over the last 16 quarters with |`eps_q` − round(u)/100| ≤ 0.005 (the share basis matches): Q = (Σ up − Σ miss)/n, n ≥ 8. Score = −Q.
- **Variants:** 12 / 16 / 24 quarters; bands of 0.05 instead of 0.1; share of quarters with the tenths digit equal to 4 against its 10% expectation.
- **Predictions:** negative; doubt it if the cross-sectional spread of Q is indistinguishable from chance (16 quarters give few hits).
- **Closest known factor / old idea:** `dx_reporting_opacity` (first-digit test), `dx_penny_beat_quality` (−0.02).
- **Priority:** C.

#### FS92 · `threshold_management` — numbers that land just above round marks
- **Thesis:** Managers push earnings over reference points: zero, last year's figure, a round number. A history of landing just above them marks managed earnings that later revert.
- **Origin:** Carslaw (1988) and Thomas (1989) on second digits; Burgstahler and Dichev (1997) on thresholds (all from memory).
- **Type · horizon:** quality · 3-12 months.
- **Inputs:** `net_income_q`, `eps_q`, `revenue_q` (release-dated), `assets`.
- **Construction:** Over the last 20 quarters (at least 12): (1) share of quarters where the second significant digit of |`net_income_q`| is 0 minus the share where it is 9, less the expected 0.035; (2) share with `net_income_q`/`assets` in (0, 0.25%) minus the share in (−0.25%, 0); (3) share with adj `eps_q` − adj `eps_q`,−4 in [0, 0.01] minus the share in [−0.02, −0.01]. Score = −mean of the three, each z-scored cross-sectionally.
- **Variants:** each component alone; 12 / 20 / 28 quarters; revenue second digit.
- **Predictions:** negative; stronger where earnings are small relative to assets; doubt it if component (2) just picks low-profit firms (control for return on assets).
- **Closest known factor / old idea:** `dx_reporting_opacity` (Benford first digits over all values of a filing); `dx_penny_beat_quality`. New: threshold tests over time on headline numbers.
- **Priority:** C.

#### FS93 · `stale_estimates` — reserves that never move
- **Thesis:** Allowances and warranty reserves are estimates that should move with the business. A balance that stays exactly the same while receivables or sales change shows nobody is re-estimating; a catch-up follows.
- **Origin:** new.
- **Type · horizon:** quality · 3-12 months.
- **Inputs:** `allowance_doubtful`, `receivables`, `warranty`, `revenue_q` at `avail`.
- **Construction:** For each of the last 8 pairs of consecutive quarters: stale = 1 if the reserve is identical to the reported unit while its base (`receivables` for the allowance, `revenue_q` for warranty) changed by more than 5%. S = mean of stale over pairs and available reserves (at least 6 pairs). Score = −S.
- **Variants:** allowance only; near-identical (within 0.5%); base growing only (reserve should have risen).
- **Predictions:** negative; stronger when the base is growing; doubt it if S mostly flags firms that update annually by policy (then use annual pairs).
- **Closest known factor / old idea:** `dx_reserve_release` (0.25, median −0.17), which scored reserves falling. This scores reserves not moving.
- **Priority:** C.

---

## Conditioners

Inputs for the later model. No sign is predicted; each line says which signals it should strengthen or weaken. Timing as for the inputs named.

| # | Name | Construction | Should modify |
|---|---|---|---|
| K1 | `seg_complexity` | number of business segments and 1 − revenue HHI (FS13), from the base 10-K | stronger post-earnings and fundamental drift, stronger industry and peer lead-lag (complicated firms are processed slowly); weaker fit of industry-relative reversal |
| K2 | `foreign_share` | non-US share of revenue by bucket (FS17) | macro, currency and region signals; FS18-FS20 |
| K3 | `customer_concentration` | FS27 measure; dummy for having the axis | supplier-customer lead-lag; event signals (one customer's news matters more) |
| K4 | `info_age` | sessions since the latest period end; sessions since its `avail`; sessions until the expected next release | every fundamental level and change decays with age; reversal is cleaner when no news is due |
| K5 | `offcycle_fye` | fiscal year-end month not in {3, 6, 9, 12}; share of SIC2 peers that report within ±10 days | drift after earnings weaker when the firm reports alone (more attention); its numbers are a nowcast for peers |
| K6 | `payer_status` | class: dividend payer, regular repurchaser (FS48 definition), net issuer (FS30), none | short-horizon reversal stronger for regular repurchasers (a buyer on dips); value signals stronger among payers |
| K7 | `buyback_capacity` | `buyback_auth_left`/mcap and quarters of pace left (FS46) | reversal after drops; FS42 |
| K8 | `dilution_regime` | trailing 8-quarter adj share growth; drip count (FS30) | momentum weaker and reversal after spikes weaker (the firm sells into strength); issuance-event signals |
| K9 | `financing_dependence` | runway in quarters (FS39); dummy free cash flow < 0; net external financing/assets | sensitivity of every signal to funding conditions; momentum crashes; small-cap event drift |
| K10 | `maturity_pressure` | `debt_current`/(cash + short-term investments); implied rate rank (FS54); refinancing intensity (FS64) | credit- and rate-driven signals; earnings drift (bad news matters more near a maturity) |
| K11 | `acquisitiveness` | deal quarters in the last 12 (FS66); (goodwill + intangibles)/assets | growth, accrual and margin signals are less reliable for acquirers (comparability breaks); seasonal surprises noisier |
| K12 | `revision_propensity` | FS81 share; numeric amendment in the last 3 years (FS83) | lower weight on accounting-based signals (accruals, surprises, quality) for chronic revisers |
| K13 | `filing_habits` | median release-to-10-Q gap; dummy for same-day filers; share of the last 8 filings within 2 days of the deadline proxy (lag above the firm-size group's 90th percentile) | whether 10-Q-date signals (FS2, FS29, FS44, cash-flow surprises) carry news: none for same-day filers at the release, more for long-gap firms |
| K14 | `reporting_granularity` | item count residualised on size and SIC2 (FS89); segment profit disclosed or not (FS11) | information environment: drift stronger where less is disclosed |
| K15 | `dual_class` | company has 2+ classes in `class_map`; share of votes unlisted | governance-sensitive signals (payout, deals, FS53); index-flow signals |
| K16 | `calendar_type` | 52/53-week filer dummy; long quarter in the comparison window (FS90) | flags quarters where seasonal surprises are distorted |

## Cross-source ideas

1. **Complicated-firm lead-lag** (Cohen and Lou 2012). Needs an industry for each business segment. An LLM pass over segment member names (LLM-scores cluster) would map each to a SIC2 or a peer set; then pseudo-conglomerate return = Σ segment share × industry return, and the firm's lagged gap to it is the signal. Needs: segments + LLM + prices.
2. **Regional sales against regional markets.** FS19's reported regional growth combined with the region ETF returns behind `dx_geo_segment_mom`: where prices and reported sales disagree, which leads? Needs: segments + macro/ETF.
3. **Refinancing step-up with real rates.** FS56 with Treasury yields and credit spreads in place of the cross-sectional median implied rate. Needs: fundamentals + macro.
4. **Buyback price anchor with insider trades.** FS42 when insiders also buy below the anchor; the old `dx_buyback_with_insider_selling` (−0.00) took the opposite pairing. Needs: fundamentals + insider.
5. **Share supply and short interest.** FS30 (drip issuance) and FS35 (class conversions) where short interest or fails to deliver are rising: supply plus a borrow-constrained float. Needs: fundamentals + short data.
6. **Numeric amendments and 8-K items.** FS83 and FS85 conditioned on a prior 8-K item 4.02 (non-reliance) or 4.01 (auditor change): with the 8-K the news is spent, without it the amendment is the news. Needs: vintages + filings cluster.
7. **Resegmentation and filing text.** FS5 and FS11 with year-on-year similarity of the segment note and MD&A: a silent structure change with unchanged text against one that is explained. Needs: segments + text.
8. **Named major customers as links.** `MajorCustomers` members that name a listed company extend the customer-supplier graph point in time. Needs: segments + link graph.

## For another fundamentals agent

- **FU-C: seasonal surprises in 14-week quarters.** `eps_sue` and `revenue_sue` compare quarters of different lengths around a 53-week year (FS90). A per-day or per-week adjustment would clean every surprise signal.
- **FU-C: surprises against the recast base.** FS79 shows two bases for year-on-year growth (first reported and comparative). FU-C's surprise ideas could be run on both.
- **FU-C: fiscal Q4 true-ups** and **industry nowcasts from early reporters** (FS18 is the regional analogue).
- **FU-Q: levels that fell out of this focus:** negative book equity created by buybacks; leverage including leases; goodwill as a share of assets; implied interest rate as an input to distress scores (FS54); payout yields inside quality composites.

## Open questions and data we lack

**Unclear or missing in the data card**
- **Pairing share counts by filing.** FS29 and FS34 need the cover count and the balance-sheet count of the same filing. The built table keys by item and `end` and drops the accession; the card does not say that the pairing must go through `facts.parquet` (`accn`). Worth a helper.
- **Basic or diluted.** `shares_wavg` is "basic, else diluted" and `eps` is "diluted, else basic". The card does not say that the winning tag per row is recoverable (it is, from `facts.parquet` `tag`). FS34 and FS91 depend on it. Both tags as separate items would be better.
- **Accounting changes that recast comparatives.** The card lists ASC 606, ASC 842, restricted cash and the 2017 tax act, but not the 2017 move of excess tax benefits on stock pay into operating cash flow, the 2018 cash-flow classification changes, or the 2018 pension-cost presentation change (which recast operating income for every firm with a pension). These dominate comparative revisions of `cfo` and `op_income` in 2017-2018 and must be masked in FS77-FS82. A per-firm adoption calendar would remove the guesswork.
- **Segments are top-1,000 only.** FS1-FS28, FS33, FS35 and FS36 cannot be tested on the smaller half until the tables are extended; their predictions about the smaller half wait for that.
- **Quarterly segment values for fiscal Q4** are not built; SEG derives them (annual minus three quarters), which fails after a resegmentation.

**Data that would make this focus stronger**
- **A segment-to-industry map** (see cross-source 1), and `ConcentrationRiskPercentage` facts for customers: most firms tag customer concentration as a percentage, not as revenue on the `MajorCustomers` axis, so FS27-FS28 see only 20-120 companies.
- **The monthly repurchase table** in each 10-Q and 10-K (shares bought per month, average price, remaining authorisation). It is not in company facts. It would give monthly prices and timing for FS42-FS46 and FS49.
- **More tags:** proceeds from divestitures and asset sales; shares and value issued for acquisitions; convertible debt issued and outstanding; preferred stock; line-of-credit borrowings and repayments (the card says too sparse); total authorised repurchase amount; treasury shares acquired; purchase consideration of business combinations; income from discontinued operations; amortisation of intangibles (FS76 infers it); dividends declared per share; anti-dilutive securities excluded from EPS.
- **Cover-page facts:** filer category (deadline for FS84-FS85), amendment flag and amendment description (FS83).
- **What the earnings release contained.** Release-dated items take their value from the 10-Q. We cannot tell whether the release already showed segments, buybacks or the balance sheet, which decides whether FS2, FS29 and FS44 are news on the 10-Q date. A parsed exhibit 99.1 would settle it.

## Second-pass record

**Merged into a surviving thesis as a variant (21):** dispersion of segment growth (FS1); a loss segment narrowing, and profit against revenue concentration (FS7); product-line growth breadth (FS2); a new product line (FS6); aggregation of product lines (FS5); change in foreign share against foreign growth (FS17); float growth in the listed class (FS35); gross employee issuance rate (FS32); stock-pay note against cash-flow add-back (FS37); debt-or-equity choice among raisers (FS40); change in leverage, and becoming debt-free (FS60); cash-rich acquirers (FS65); first deal after a quiet spell (FS66); interim against annual-test impairments (FS69); restructuring as a contagion trigger (FS71); buyback surprise on the 10-Q date, and one-quarter buyback spikes (FS44); special dividends (FS50); filing at the deadline (conditioner K13).

**Dropped (19):** intersegment eliminations as vertical integration (no story with a sign); employee option exercises (exact repeat of `dx_employee_exercise`; shares exercised are not tagged, so no new construction); plain net issuance and composite issuance (known factor, old 0.22); payout not funded by free cash flow, and a dividend-cut risk score (repeats of `dx_payout_funding_gap`); cash runway level (repeat of `dx_runway_offering_risk`); debt due within a year against cash (repeat of `dx_debt_maturity_wall`); growth in goodwill and intangibles (repeat of `dx_acq_vs_organic_growth`); goodwill growth with no deal (currency and measurement noise, no mechanism); share-count revisions not caused by splits (0.1% of periods); XBRL scaling errors (too rare; part of FS81); change of reporting unit (no story); differences between the release and the 10-K (release values are not stored); a change of CIK after a reorganisation (rare, no sign); first-digit tests on whole filings (repeat of `dx_reporting_opacity`); filing lag from the period end against own history (repeat of the old `filing_lag_chg`); debt-funded special dividends (too rare); convertible issuance (not tagged); auditor changes (not in the data).

**Moved (12):** the eight cross-source ideas and the four notes for other fundamentals agents above.
