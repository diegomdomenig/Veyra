# Alpha ideas: fundamentals, levels (FU-Q)

*Ideation agent FU-Q, cluster "fundamentals (XBRL statements), levels": profitability, quality, value, balance-sheet strength. Written before any data was seen, using only pre-2024 knowledge. Prefix `FQ`. First pass: 131 theses and 18 conditioners. Second pass: 94 theses kept in full below, 15 merged into a kept thesis as a variant, 22 removed (both listed at the end with the reason); all 18 conditioners kept.*

## Counts of surviving theses

| Type | Count |
|---|---|
| Risk premia and quality | 64 |
| Relative value | 23 |
| Event-driven | 4 |
| Reversal (fundamental mean reversion) | 2 |
| Momentum and drift | 1 |
| **Total** | **94** |
| Conditioners (listed separately) | 18 |

| Horizon | Count |
|---|---|
| Days to 4 weeks | 1 |
| 1-3 months | 4 |
| 3-12 months | 89 |

Levels of statement items change once a quarter, so nearly everything here is slow. Faster tests are included as "fresh" variants (the signal only in the first 20-60 sessions after the filing that revealed it) and as the event theses FQ90-FQ94.

| Priority | Count |
|---|---|
| A | 13 |
| B | 48 |
| C | 33 |

## Shared definitions

Every thesis below uses these. Item names are the data card's.

- **Timing marks.** `F+1`: usable the calendar day after the 10-Q or 10-K that first reported it (the item's `avail`). `REL`: dated by the earnings release where there is one (`eps_q`, `revenue_q`, `net_income_q`, `eps_sue`, `revenue_sue` only). Every `_ttm` item and every extended item is `F+1`.
- **Frames.** Quantities are built per company × period end with `wide` and `lag_join`, dated by `max_avail` over every input including lagged periods, and laid on the panel with `lay` (latest period available; missing once the period end is more than 500 days old). `X[-k]` is the same company's value k quarters earlier (`lag_join(k)`, period end within 20 days of the target).
- **Price inputs.** `mcap` is the panel's point-in-time market cap. Under the 15:30 rule use the value as of the previous close (see the open question on this).
- **`nz(x)`**: x with missing replaced by 0. Used only where the card says the item is tagged only when non-zero, or where stated.
- **FIN**: 2-digit SIC 60-67. Unless a thesis says "incl. FIN" or "FIN only", financials get a missing score.
- **`A`** = `assets`. **`A_lag`** = `A[-4]`. **`A_avg`** = (A + A[-4]) / 2, or A if the lag is missing.
- **`DEBT`** = nz(`lt_debt`) + nz(`debt_current`), defined where `assets` is present. **`CASHX`** = `cash` + nz(`st_investments`). **`NETDEBT`** = DEBT − CASHX.
- **`TL`** (total liabilities) = `liabilities` if tagged, else A − `equity`.
- **`EV`** = mcap + DEBT − CASHX, floored at 0.1 × mcap.
- **`LEASE`** = `op_lease_liab` if tagged, else 0.8 × `lease_commitments` (undiscounted commitments, haircut for discounting), else 0. **`EV_all`** = EV + LEASE + nz(`pension_liab`).
- **`NOA`** (net operating assets) = `equity` + DEBT − CASHX. `NOA_avg` as for assets.
- **`TAU`** (statutory rate) = 0.35 for period ends before 2018-01-01, else 0.21. **TCJA window**: period ends from 2017-12-01 to 2018-12-31; tax-based quantities are missing there unless a thesis says otherwise.
- **`RDC`** (R&D capital): perpetual inventory per company on quarterly R&D, RDC_t = 0.95 × RDC_{t−1} + `rnd_q`_t (20% a year), started at the first quarter with data as `rnd_ttm` / 0.30 (growth 10% + depreciation 20%). A missing quarter repeats the previous quarter's flow. Zero for a company that never tags R&D.
- **`OGC`** (organisation capital): the same recursion on 0.3 × `sga_q`, started at 0.3 × `sga_ttm` / 0.30. Zero if SG&A is never tagged.
- **`TBE`** (tangible book) = `equity` − nz(`goodwill`) − nz(`intangibles`). **`IBE`** (intangible-adjusted book) = `equity` − nz(`goodwill`) + RDC + OGC.
- **`GP`** = `gross_profit_ttm`. **`OI`** = `op_income_ttm`. **`EBITDA`** = OI + `dna_ttm` (missing if `dna` is not tagged). **`FCF`** = `cfo_ttm` − nz(`capex_ttm`). **`SBC`** = `sbc_ttm`, else `sbc_expense_ttm`, else 0 where `cfo_ttm` is present.
- **`OP`** (operating profit before R&D) = GP − `sga_ttm`; if `sga` is not tagged, OI + nz(`rnd_ttm`).
- **`TAXP`** (cash taxes) = `taxes_paid_ttm`, else `tax_current_ttm`, else `tax_expense_ttm` − nz(`tax_deferred_ttm`). **`INTP`** = `interest_paid_ttm`, else `interest_expense_ttm`, else 0 if DEBT = 0.
- **`DRT`** (deferred revenue) = `deferred_rev` if tagged, else `deferred_rev_cur` + nz(`deferred_rev_noncur`). A change in DRT is set to 0 when the two period ends straddle 2018-01-01 (ASC 606 adoption).
- **`hist(x, n)`**: x over the company's n most recent consecutive quarters, at least max(6, n/2) present. Dated by the latest quarter used.
- **`ind(x)`**: x minus the median of x over universe members in the same 2-digit SIC that session (at least 8 names, else the 1-digit SIC group, else missing). **`irank(x)`**: rank within that group, scaled to (−0.5, 0.5). **`xrank(x)`**: the same rank across the whole universe.
- **Ratios.** A denominator must be positive or the ratio is missing, unless stated. Raw ratios are winsorised at the 1st and 99th cross-sectional percentiles before they are combined. A composite is the mean of its available ranked components and needs at least half of them.
- **Monthly fits.** Cross-sectional regressions are fitted on the last session of each month on that day's point-in-time values, and the coefficients are applied daily until the next fit. No returns enter any fit.
- **Decay for events.** An event score at age a sessions is sign × exp(−a / h), set to 0 after 3h.
- **Sign.** High score = expected to outperform, always.

---

## A. Which profitability? (FQ1-FQ22)

#### FQ1 · `op_prof_xbrl` — operating profitability before R&D
- **Thesis:** Profit after selling and administrative costs but before R&D measures the economic return of the business better than gross profit (which ignores overhead) or net income (which mixes in financing, tax and one-offs). Investors anchor on bottom-line earnings and under-price it.
- **Origin:** Ball, Gerakos, Linnainmaa, Nikolaev (2015), "Deflating profitability" (from memory).
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `gross_profit_ttm`, `sga_ttm`, `op_income_ttm`, `rnd_ttm`, `assets` (all F+1).
- **Construction:** score = OP / A_lag. Ex-FIN. If `gross_profit` and `sga` are both missing, use OI + nz(`rnd_ttm`).
- **Variants:** (a) / A_lag (expected strongest: matches the paper and the old gross-profitability build); (b) / A_avg; (c) / (A − CASHX); (d) after R&D: OP − nz(`rnd_ttm`); (e) `ind()` of (a).
- **Predictions:** positive. Stronger in ranks 1,001-2,000 and where R&D is large (variant d should be weaker than a there). Doubt it if (d) beats (a) everywhere, which would say R&D is priced as a cost.
- **Closest known factor / old idea:** profitability; old `gross_prof` (0.55). Adds the SG&A line and the R&D treatment.
- **Priority:** B. Well documented, modest step from the old gross profitability.

#### FQ2 · `cbop_true` — cash-based operating profitability, built from working capital
- **Thesis:** Operating profit with the working-capital accruals taken out is the part of profit that arrived in cash. It predicts returns better than accrual-based profit and absorbs the accrual anomaly.
- **Origin:** Ball, Gerakos, Linnainmaa, Nikolaev (2016, JFE) (checked).
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `gross_profit_ttm`, `sga_ttm`, `receivables`, `inventory`, `payables`, `deferred_rev*`, `assets` (all F+1).
- **Construction:** d(x) = x − x[-4], set to 0 if the item is not tagged at both dates. CBOP = OP − d(`receivables`) − d(`inventory`) + d(`payables`) + d(DRT). Require at least one of receivables, inventory, payables tagged. score = CBOP / A_lag. Ex-FIN.
- **Variants:** (a) as above (expected strongest); (b) without the deferred-revenue term; (c) minus SBC (stock pay is not cash but is a cost); (d) / A_avg; (e) `ind()`.
- **Predictions:** positive, stronger than FQ1 and than old `cash_prof`. Stronger among small and high-accrual firms. Doubt it if it adds nothing to FQ1 in both sub-periods.
- **Closest known factor / old idea:** old `cash_prof` (1.08) used CFO + R&D, which also contains interest, tax and non-working-capital items. This is the paper's construction from the balance sheet, so the two can be compared directly.
- **Priority:** A. Old proxy was among the best pure statement ideas; this is the cleaner build.

#### FQ3 · `cash_return_pre_tax_interest` — cash return on assets before tax and interest
- **Thesis:** Operating cash flow is after interest and tax paid, so it penalises levered and fully taxed firms. Adding both back gives the cash the assets produce regardless of how they are financed or taxed, a cleaner measure of business quality.
- **Origin:** new.
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `cfo_ttm`, `taxes_paid_ttm`, `tax_current_ttm`, `interest_paid_ttm`, `interest_expense_ttm`, `assets` (F+1; cash taxes and interest often step once a year).
- **Construction:** score = (`cfo_ttm` + TAXP + INTP) / A_avg. Missing TAXP after all fallbacks: 0. Ex-FIN.
- **Variants:** (a) as above; (b) plus nz(`rnd_ttm`) (comparable to old `cash_prof`); (c) minus SBC (expected strongest); (d) / (A − CASHX).
- **Predictions:** positive. Compared with `cash_prof`, the gain should be largest among levered firms. Doubt it if correlation with `cash_prof` exceeds 0.95 and the Sharpe is no higher.
- **Closest known factor / old idea:** `cash_prof`, `dx_sbc_adjusted_quality`. Removes capital-structure and tax effects.
- **Priority:** B.

#### FQ4 · `sbc_burden` — stock pay as a share of gross profit
- **Thesis:** Stock compensation is a real cost paid in dilution. Investors who follow non-GAAP earnings and operating cash flow (both exclude it) over-price firms that hand a large share of their gross profit to employees in stock.
- **Origin:** new (motivated by the old `dx_sbc_adjusted_quality` result).
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `sbc_ttm`, `sbc_expense_ttm`, `gross_profit_ttm`, `revenue_ttm`, `cfo_ttm`, `mcap` (F+1).
- **Construction:** B = SBC / GP for GP > 0; where GP is missing, SBC / (0.4 × `revenue_ttm`). score = −B, clipped at −2. Missing if neither SBC item is tagged and `cfo_ttm` is missing.
- **Variants:** (a) / GP (expected strongest: comparable across margins); (b) / `revenue_ttm`; (c) / mcap ("dilution yield"); (d) SBC / `cfo_ttm` for CFO > 0 (share of cash flow that is the add-back); (e) `ind()` of (a).
- **Predictions:** negative for high burden. Stronger in technology and health care and in 2020-2023 when stock pay grew. Doubt it if the effect vanishes within industries.
- **Closest known factor / old idea:** `dx_sbc_adjusted_quality` (1.10) subtracted SBC from cash profit; this isolates the burden itself, so it tests whether the SBC term or the profitability term carried the old result.
- **Priority:** A.

#### FQ5 · `rnoa` — return on net operating assets
- **Thesis:** Return on the capital actually used in operations (cash and financing removed) is more persistent than ROE or ROA, which are distorted by idle cash and leverage. The market prices ROE.
- **Origin:** adapted from Nissim and Penman (2001) (from memory).
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `op_income_ttm`, `equity`, `lt_debt`, `debt_current`, `cash`, `st_investments`, `assets` (F+1).
- **Construction:** RNOA = OI × (1 − TAU) / NOA_avg, defined where NOA_avg > 0.05 × A; winsorise to [−1, 1.5]. score = RNOA. Ex-FIN.
- **Variants:** (a) as above; (b) pre-tax; (c) `ind()` (expected strongest: capital intensity differs by industry); (d) firms with NOA_avg ≤ 0.05 × A set to the top value (they need no capital) instead of missing.
- **Predictions:** positive. Stronger than old `roe`. Doubt it if it is no better than OI / A.
- **Closest known factor / old idea:** profitability; old `roe` (0.09).
- **Priority:** B.

#### FQ6 · `roc_tangible` — return on tangible capital
- **Thesis:** Operating income over working capital plus fixed assets ignores goodwill, so it measures the return a firm earns on new capital it puts to work, not what it once paid for acquisitions.
- **Origin:** Greenblatt (2006), *The Little Book That Beats the Market* (from memory).
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `op_income_ttm`, `receivables`, `inventory`, `payables`, `ppe` (F+1).
- **Construction:** CAP = nz(`receivables`) + nz(`inventory`) − nz(`payables`) + `ppe`, floored at 0.1 × A; `ppe` must be tagged. score = OI / CAP, winsorised to [−2, 3]. Ex-FIN.
- **Variants:** (a) as above; (b) plus LEASE in CAP (expected strongest for retailers, since leased stores are capital); (c) `ind()`; (d) average of the last four quarter-end CAP values (removes seasonal working capital).
- **Predictions:** positive. Stronger than RNOA among acquisitive firms. Doubt it if it is dominated by asset-light industries after industry neutralisation fails to remove them.
- **Closest known factor / old idea:** profitability; FQ5. Differs by excluding goodwill and intangibles.
- **Priority:** B.

#### FQ7 · `rd_cap_roic` — return on capital with R&D capitalised
- **Thesis:** Expensing R&D understates both profit and capital of research-heavy firms. Capitalising it puts them on the same footing as capex-heavy firms; the adjusted return ranks firms by true economics and the unadjusted ranking misleads investors.
- **Origin:** adapted from Lev and Sougiannis (1996); Chan, Lakonishok, Sougiannis (2001) (from memory).
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `op_income_ttm`, `rnd_q`, `rnd_ttm`, NOA inputs (F+1).
- **Construction:** amortisation RDA = 0.2 × RDC[-4]. Adjusted profit = (OI + nz(`rnd_ttm`) − RDA) × (1 − TAU). Adjusted capital = NOA_avg + (RDC + RDC[-4]) / 2, must exceed 0.05 × A. score = profit / capital. Firms with no R&D get plain RNOA. Ex-FIN.
- **Variants:** depreciation 20% (base), 33% (software-like) or 12% (pharma-like) in the RDC recursion; also capitalising 30% of SG&A (add OGC, amortise at 20%). Expect 20% R&D-only strongest.
- **Predictions:** positive; should beat FQ5 within SIC 28, 35, 36, 38, 73. Doubt it if it under-performs FQ5 inside those industries.
- **Closest known factor / old idea:** profitability; old `dx_org_capital` (0.27) was a stock-of-intangibles idea, not a return on it.
- **Priority:** B.

#### FQ8 · `gp_op_assets` — gross profit on operating assets
- **Thesis:** Gross profit over total assets is diluted by cash piles, which have grown and are concentrated in technology and health care. Removing cash from the denominator ranks the operating business alone.
- **Origin:** adapted from Novy-Marx (2013) (from memory).
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `gross_profit_ttm`, `assets`, `cash`, `st_investments` (F+1).
- **Construction:** score = GP / (A − CASHX)[-4], denominator floored at 0.2 × A[-4]. Ex-FIN.
- **Variants:** (a) as above; (b) also removing goodwill from the denominator; (c) `ind()`; (d) GP minus SBC in the numerator (expected strongest).
- **Predictions:** positive, stronger than old `gross_prof` where cash/assets is high. Doubt it if the two are indistinguishable.
- **Closest known factor / old idea:** `gross_prof` (0.55).
- **Priority:** B.

#### FQ9 · `ato_industry` — asset turnover against industry peers
- **Thesis:** Within an industry, a firm that produces more sales per dollar of operating assets uses capital better; turnover advantages are harder to compete away than margin advantages and are less watched than margins.
- **Origin:** adapted from Soliman (2008) and Fairfield and Yohn (2001), who study changes (from memory); the level against peers is my variant.
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `revenue_ttm`, NOA inputs, `gross_profit_ttm` (F+1).
- **Construction:** ATO = `revenue_ttm` / NOA_avg (NOA_avg > 0.05 × A), winsorised. score = irank(ATO). Ex-FIN.
- **Variants:** (a) irank(ATO); (b) revenue / A_avg; (c) "double advantage": irank(ATO) + irank(OI / `revenue_ttm`) only where both are positive, else the minimum of the two (expected strongest); (d) mean of irank over the last 8 quarterly snapshots.
- **Predictions:** positive. Stronger in retail, distribution, industrials. Doubt it if turnover only proxies for low margins (correlation with margin rank below −0.6 and no return).
- **Closest known factor / old idea:** profitability (DuPont split). Adds the peer-relative turnover level.
- **Priority:** C. Level of turnover is weaker in the literature than its change.

#### FQ10 · `gross_margin_vs_industry` — pricing power
- **Thesis:** A gross margin persistently above the industry's shows pricing power or a cost advantage. Because the portfolio is industry-neutral, the peer-relative level is the right unit.
- **Origin:** new construction of a practitioner idea.
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `gross_profit_ttm`, `revenue_ttm` (F+1).
- **Construction:** GM = GP / `revenue_ttm`. score = ind(GM). Ex-FIN; firms that tag no cost of revenue are missing.
- **Variants:** (a) ind(GM); (b) mean of ind(GM) over the last 8 quarterly snapshots (expected strongest: persistence is the story); (c) irank; (d) GM after SBC: (GP − SBC) / revenue.
- **Predictions:** positive but small. Stronger in consumer and technology. Doubt it if the long side is dominated by high-multiple names with negative returns in 2022.
- **Closest known factor / old idea:** gross profitability. Novy-Marx reports margin alone is weak; the peer-relative, multi-year form is the new part.
- **Priority:** C.

#### FQ11 · `fcf_to_assets` — free cash flow return, with maintenance capex
- **Thesis:** Cash left after the investment needed to keep the business running is what owners can take out. Charging only maintenance capex (capped at depreciation) avoids punishing firms that invest to grow.
- **Origin:** new construction ("owner earnings", Buffett's 1986 letter).
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `cfo_ttm`, `capex_ttm`, `dna_ttm`, `sbc_ttm`, `assets` (F+1).
- **Construction:** MCAP = min(nz(`capex_ttm`), `dna_ttm`) if `dna` is tagged, else nz(`capex_ttm`). score = (`cfo_ttm` − MCAP − SBC) / A_avg. Ex-FIN.
- **Variants:** (a) as above (expected strongest); (b) full capex; (c) no SBC charge; (d) EBITDA − capex over A_avg (no working-capital noise); (e) average of the last 3 fiscal-year values (lags 0, 4, 8).
- **Predictions:** positive. Stronger in capital-intensive industries. Doubt it if full-capex version (b) is clearly better, which would make this an investment-factor proxy.
- **Closest known factor / old idea:** `cash_prof`; investment factor (through capex).
- **Priority:** B.

#### FQ12 · `gp_intangible_capital` — gross profit on all capital, intangible included
- **Thesis:** If the gross-profitability premium only reflects assets missing from the balance sheet (research, brands, organisation), then scaling by assets plus capitalised intangibles should remove it. If it survives, profitability is priced on its own.
- **Origin:** new (uses the intangible capital of Peters and Taylor 2017, from memory).
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `gross_profit_ttm`, `assets`, `goodwill`, `rnd_q`, `sga_q` (F+1).
- **Construction:** K = A − nz(`goodwill`) + RDC + OGC, lagged 4 quarters. score = GP / K. Ex-FIN.
- **Variants:** (a) as above; (b) keeping goodwill; (c) RDC only; (d) OP instead of GP. No strong prior on which is strongest; (a) is the cleanest test.
- **Predictions:** positive but weaker than `gross_prof`; the difference between the two is the informative number. Doubt the mismeasurement story if (a) is as strong as `gross_prof`.
- **Closest known factor / old idea:** `gross_prof`, `dx_org_capital`.
- **Priority:** B. Diagnostic value even if weak.

#### FQ13 · `gp_lease_consistent` — profitability on a lease-consistent asset base
- **Thesis:** From 2019 (ASC 842) operating leases sit in total assets; before, they did not. Asset-scaled profitability therefore falls mechanically for lessees in 2019 and ranks are not comparable over time or between owners and renters. Capitalising leases throughout fixes both.
- **Origin:** new.
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `gross_profit_ttm`, `assets`, `op_lease_liab`, `lease_commitments` (F+1; commitments are annual).
- **Construction:** for period ends before the company's first tagged `op_lease_liab`, A_adj = A + 0.8 × nz(`lease_commitments`); from then on A_adj = A. score = GP / A_adj[-4]. Ex-FIN.
- **Variants:** haircut 0.6, 0.8, 1.0; numerator OP or CBOP (FQ2). Expect CBOP with 0.8 strongest.
- **Predictions:** positive; improvement over `gross_prof` concentrated in retail, restaurants, airlines, and in 2019-2020 when the break occurs. Doubt it if results match `gross_prof` to two decimals in those industries.
- **Closest known factor / old idea:** `gross_prof`; old `dx_hidden_liabilities` (0.36) used leases as a liability, not as capital.
- **Priority:** B.

#### FQ14 · `core_roa_ex_specials` — core profitability, special charges added back
- **Thesis:** Impairments and restructuring charges are transitory. Earnings before them predict future earnings better, and investors partly fixate on the reported number, so firms with a large one-off charge are under-priced relative to their core profit.
- **Origin:** adapted from Rouen, So, Wang (2021), "Core earnings" (from memory).
- **Type · horizon:** quality · 3-12 months
- **Inputs:** `pretax_income_ttm`, `goodwill_impairment_ttm`, `asset_impairment_ttm`, `restructuring_ttm`, `assets` (F+1).
- **Construction:** ADD = nz(goodwill impairment) + nz(asset impairment) + nz(restructuring), each floored at 0 and the sum capped at 0.3 × A. score = (`pretax_income_ttm` + ADD) / A_avg. Ex-FIN.
- **Variants:** (a) core ROA level; (b) the gap ADD / A_avg alone (expected positive over 3-6 months after the filing: "big bath"); (c) excluding restructuring from ADD (it recurs); (d) (a) minus plain pretax ROA rank.
- **Predictions:** (a) positive; (b) positive for first-time charges, zero or negative for serial chargers (see FQ15). Doubt it if (a) is no better than pretax ROA.
- **Closest known factor / old idea:** profitability; old `dx_goodwill_impairment_risk` predicted charges, this prices them after the fact.
- **Priority:** B.

#### FQ15 · `serial_special_items` — firms that always have a "one-off"
- **Thesis:** A firm that books restructuring or impairment charges in most quarters is shifting ordinary costs into "special" items. Its adjusted earnings overstate its true profitability, and investors who accept the adjusted figure over-price it.
- **Origin:** new (related to McVay 2006 on classification shifting, from memory).
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `restructuring_q`, `asset_impairment_q`, `goodwill_impairment_q`, `revenue_q`, `assets` (F+1).
- **Construction:** over hist(·, 12), in quarters where `revenue_q` exists, flag c_q = 1 if any of the three items is tagged and > 0.001 × A (missing = no charge). FREQ = mean of c_q. SIZE = sum of the charges over the window / A_avg. score = −FREQ × min(SIZE, 0.3).
- **Variants:** window 8, 12, 20 quarters; FREQ alone; restructuring only (expected strongest: impairments are lumpier and less discretionary in timing).
- **Predictions:** negative for serial chargers. Stronger among large firms with analyst-adjusted earnings. Doubt it if FREQ is just a proxy for low profitability (no return after controlling for FQ2).
- **Closest known factor / old idea:** old `dx_nongaap_gap` (0.40) used the gap to adjusted EPS from estimates data; this is the XBRL-only frequency of the charges.
- **Priority:** B.

#### FQ16 · `loss_firm_rd_driven` — which loss-makers are investing and which are failing
- **Thesis:** About a quarter of smaller listed firms report operating losses. A loss that is fully explained by R&D spending is an investment; a loss before R&D is a failing business. Investors treat both as "unprofitable".
- **Origin:** adapted from Darrough and Ye (2007), "Valuation of loss firms in a knowledge-based economy" (from memory).
- **Type · horizon:** quality · 3-12 months
- **Inputs:** `op_income_ttm`, `rnd_ttm`, `gross_profit_ttm`, `assets` (F+1).
- **Construction:** only firms with OI < 0. score = (OI + nz(`rnd_ttm`)) / A_avg. Other firms missing. Ex-FIN.
- **Variants:** (a) as above; (b) also adding back SBC; (c) GP / A_avg among loss firms (expected strongest: gross profit shows there is a product); (d) non-loss firms set to 0 instead of missing so the alpha is defined universe-wide.
- **Predictions:** positive within loss firms. Stronger in ranks 1,001-2,000 and in SIC 28, 73. Doubt it if the spread is negative in 2021-2022 only because of a biotech draw-down (check by industry).
- **Closest known factor / old idea:** profitability; no old idea ranked inside the loss-makers.
- **Priority:** A. New population in the top 2,000, clear story.

#### FQ17 · `rule_of_40` — growth plus cash margin
- **Thesis:** For high-gross-margin firms, growth and current margin trade off: spending on customer acquisition lowers margin today. The sum of revenue growth and free-cash-flow margin measures the quality of the trade-off, and ranks firms better than either alone.
- **Origin:** new as a tested signal (a practitioner rule for software firms).
- **Type · horizon:** quality · 3-12 months
- **Inputs:** `revenue_ttm`, `cfo_ttm`, `capex_ttm`, `sbc_ttm`, `gross_profit_ttm` (F+1).
- **Construction:** g = `revenue_ttm` / `revenue_ttm`[-4] − 1, clipped to [−0.5, 1.5]. m = (FCF − SBC) / `revenue_ttm`, clipped to [−1, 0.6]. score = g + m, only for firms with GP / `revenue_ttm` ≥ 0.5; others missing.
- **Variants:** (a) as above (expected strongest); (b) without the SBC charge (the industry's own definition); (c) all ex-FIN firms; (d) g + 2m (margin weighted more).
- **Predictions:** positive. (a) should beat (b). Doubt it if all of the return comes from the growth term (then it belongs to FU-C).
- **Closest known factor / old idea:** profitability plus sales growth. The trade-off form and the SBC charge are new.
- **Priority:** B.

#### FQ18 · `gp_per_sga` — gross profit per dollar of selling and administrative cost
- **Thesis:** Within an industry, a firm that earns more gross profit per dollar of SG&A has a more efficient sales and overhead machine. This is a level of operating efficiency the market reads less than headline margins.
- **Origin:** new.
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `gross_profit_ttm`, `sga_ttm` (F+1).
- **Construction:** E = GP / `sga_ttm`, both must be positive; winsorise. score = irank(ln E). Ex-FIN.
- **Variants:** (a) as above; (b) SG&A net of SBC; (c) mean of irank over 8 quarterly snapshots (expected strongest); (d) SG&A plus R&D in the denominator.
- **Predictions:** positive, modest. Doubt it if it is only operating margin in another form (correlation with irank of OI / revenue above 0.9).
- **Closest known factor / old idea:** operating profitability. Old `dx_org_capital` treated SG&A as an asset (the opposite reading), so the two should be compared.
- **Priority:** C.

#### FQ19 · `rd_productivity_gp` — gross profit per dollar of R&D capital
- **Thesis:** Firms differ in how much product profit their research produces. A high and stable ratio of gross profit to accumulated R&D shows research that works; the market values R&D spending more uniformly than its results warrant.
- **Origin:** adapted from Cohen, Diether, Malloy (2013), "Misvaluing innovation" (from memory); the gross-profit-per-capital form is mine.
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `gross_profit_ttm`, `rnd_q`, `rnd_ttm`, `revenue_ttm` (F+1).
- **Construction:** only firms with `rnd_ttm` / `revenue_ttm` > 0.03 and RDC > 0. P = GP / RDC[-4]. score = irank(ln P) for GP > 0; GP ≤ 0 gets the lowest rank.
- **Variants:** (a) as above; (b) change in GP over 12 quarters / sum of `rnd_ttm` at lags 4, 8, 12 (incremental productivity; expected strongest but noisier); (c) × xrank of R&D intensity (ability matters more where spending is large).
- **Predictions:** positive, stronger at high R&D intensity. Doubt it if it reduces to gross margin rank.
- **Closest known factor / old idea:** old `dx_innov_efficiency` (0.55) used patents per R&D dollar; this needs no patent data and measures commercial output.
- **Priority:** B.

#### FQ20 · `roe_source_split` — ROE from operations against ROE from leverage
- **Thesis:** Two firms with the same ROE differ if one earns it on its operations and the other through debt. Operating return persists; the leverage contribution is fragile. Plain ROE mixes them, which may be why it failed in the old tests.
- **Origin:** adapted from Nissim and Penman (2001) (from memory).
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `net_income_ttm`, `equity`, RNOA inputs (F+1).
- **Construction:** ROE = `net_income_ttm` / mean(equity, equity[-4]) for positive mean equity. LEVPART = ROE − RNOA (FQ5). score = xrank(RNOA) − xrank(LEVPART). Ex-FIN.
- **Variants:** (a) as above; (b) −xrank(LEVPART) alone; (c) ranks within industry (expected strongest).
- **Predictions:** positive. Stronger in 2022-2023 when borrowing costs rose. Doubt it if LEVPART has no negative relation to returns once net leverage is controlled.
- **Closest known factor / old idea:** old `roe` (0.09).
- **Priority:** C.

#### FQ21 · `income_statement_altitude` — where on the income statement the profit appears
- **Thesis:** Profit earned at the gross line persists more than profit that appears only lower down (low tax, non-operating gains, cuts to overhead). A firm that ranks high on net income but low on gross profit has lower-quality earnings than the bottom line suggests.
- **Origin:** new (builds on Novy-Marx 2013's argument that higher lines are cleaner).
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `gross_profit_ttm`, `op_income_ttm`, `pretax_income_ttm`, `net_income_ttm`, `assets` (F+1).
- **Construction:** score = irank(GP / A_avg) − irank(`net_income_ttm` / A_avg). Ex-FIN.
- **Variants:** (a) as above; (b) irank(OI / A_avg) − irank(NI / A_avg) (below-the-line items only); (c) non-operating share: −(`pretax_income_ttm` − OI + nz(`interest_expense_ttm`)) / A_avg (expected strongest and most direct).
- **Predictions:** positive. Doubt it if it is negative within industries with heavy R&D (where a low net-income rank is simply R&D).
- **Closest known factor / old idea:** gross profitability, accruals. The difference of ranks is new.
- **Priority:** C.

#### FQ22 · `fin_roa_capital` — profitability and capital strength within financials
- **Thesis:** The old library largely left banks and insurers out. Within financial industries, return on assets and tangible capital ratios are the standard quality measures, and the industrial measures do not apply.
- **Origin:** new for this library (standard practice in bank analysis).
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `net_income_ttm`, `assets`, `equity`, `goodwill`, `intangibles` (F+1; `net_income_q` is REL).
- **Construction:** FIN only, ranks within each 2-digit SIC of 60-67 with at least 15 names (else all FIN). ROA = `net_income_ttm` / A_avg; CAP = TBE / A. score = irank(ROA) + 0.5 × irank(CAP).
- **Variants:** (a) as above; (b) ROA only; (c) return on tangible equity, `net_income_ttm` / mean TBE; (d) −std of quarterly ROA over 12 quarters (stability; expected to add to ROA).
- **Predictions:** positive. Stronger in banks (SIC 60) and around stress (2020, 2023). Doubt it if ROA within banks only proxies for risk-taking and reverses in stress years.
- **Closest known factor / old idea:** profitability. Coverage of financials is the new part.
- **Priority:** B.

---

## B. Quality beyond profitability: stability and earnings you can believe (FQ23-FQ34)

#### FQ23 · `gm_stability_seasonal` — stability of gross margin, seasonally adjusted
- **Thesis:** A gross margin that barely moves from year to year shows pricing power and predictable costs. Investors pay for growth and recent results more than for stability, so stable firms earn more than their risk implies.
- **Origin:** new construction (margin stability is a component of several quality definitions).
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `gross_profit_q`, `revenue_q` (gross profit F+1).
- **Construction:** gm_q = `gross_profit_q` / `revenue_q` (revenue > 0). d_q = gm_q − gm_q[-4]. score = −std of d over hist(d, 12). Ex-FIN.
- **Variants:** window 8, 12, 16 quarters (expect 12-16 strongest); operating margin instead of gross; score divided by the industry median std (`ind` on the log).
- **Predictions:** positive for stable. Stronger in 2020-2023 (large shocks separate stable from fragile). Doubt it if it is only a low-volatility proxy (no return after the volatility neutralisation).
- **Closest known factor / old idea:** low volatility; old `dx_moat_persistence` (0.36) multiplied margin stability with profitability and text similarity. This isolates stability and removes seasonality.
- **Priority:** B.

#### FQ24 · `earnings_cf_volatility` — volatility of cash flow and earnings
- **Thesis:** Firms with volatile cash flows are harder to forecast, attract optimistic investors and need outside finance at bad times. Low fundamental volatility has earned higher returns.
- **Origin:** Huang (2009), "The cross section of cashflow volatility and expected stock returns"; Dichev and Tang (2009) (from memory).
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `cfo_q`, `net_income_q` (REL), `assets` (F+1). `cfo_q` is derived from year-to-date values.
- **Construction:** x_q = (`cfo_q` − `cfo_q`[-4]) / A_avg. score = −std of hist(x, 12).
- **Variants:** (a) cash flow; (b) net income (REL-dated, so fresher); (c) average rank of (a) and (b) (expected strongest); (d) 16 or 20 quarters; (e) incl. FIN for (b).
- **Predictions:** positive for stable. Stronger among smaller firms. Doubt it if nothing is left after the return-volatility neutralisation.
- **Closest known factor / old idea:** low volatility, quality (the safety leg of quality-minus-junk).
- **Priority:** B.

#### FQ25 · `smoothness_ratio` — earnings smoother than the cash behind them
- **Thesis:** When reported earnings vary much less than operating cash flow, accruals are being used to smooth. Smooth earnings lower the perceived risk and the required return, so the unsmoothed firms should earn more; and heavily smoothed earnings eventually disappoint.
- **Origin:** adapted from Francis, LaFond, Olsson, Schipper (2004), "Costs of equity and earnings attributes" (from memory).
- **Type · horizon:** risk premia and quality · 6-12 months
- **Inputs:** `net_income_q` (REL), `cfo_q`, `assets` (F+1).
- **Construction:** over 16 quarters (at least 10), R = std(`net_income_q` / A_avg) / std(`cfo_q` / A_avg), both seasonally differenced as in FQ24. score = ln R, winsorised.
- **Variants:** window 12, 16, 20; operating income instead of net income; correlation between the change in accruals and the change in cash flow (more negative = more smoothing), score = that correlation.
- **Predictions:** positive (less smoothing, higher return), weak. Stronger among large, widely followed firms with an incentive to smooth. Doubt it if the sign differs between the two sub-periods.
- **Closest known factor / old idea:** accruals; low volatility (opposite direction to FQ24, which is why both are listed).
- **Priority:** C. Sign uncertain; cheap to test.

#### FQ26 · `loss_frequency` — how often the firm loses money
- **Thesis:** The share of recent quarters with a loss summarises earning power more robustly than the size of the latest profit. Persistent loss-makers are over-priced lottery stocks; firms that never report a loss are under-priced for their safety.
- **Origin:** new construction (loss persistence: Joos and Plesko 2005, from memory).
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `net_income_q` (REL).
- **Construction:** score = −(number of quarters with `net_income_q` < 0) / (number present) over hist(·, 12). Incl. FIN.
- **Variants:** (a) 12 quarters; (b) 8 or 20; (c) ln(1 + length of the current run of profitable quarters) (expected strongest: fresh and monotone); (d) operating income instead (F+1).
- **Predictions:** positive for rare losers. Stronger in ranks 1,001-2,000, where losses are common. Doubt it if it adds nothing to FQ2.
- **Closest known factor / old idea:** profitability. Counting removes the influence of outlier quarters and of scaling choices.
- **Priority:** B.

#### FQ27 · `margin_floor` — profitability in the firm's worst recent year
- **Thesis:** Quality is what a business earns in bad times. The lowest trailing-year return on assets over the last four to five years measures downside earning power, which average profitability hides.
- **Origin:** new.
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `op_income_ttm`, `assets` (F+1), with 2009-2011 as lookback.
- **Construction:** r_q = OI / A_avg at each quarter. score = minimum of hist(r, 16). Ex-FIN.
- **Variants:** window 12, 16, 20 quarters (expect 20 strongest: more likely to include a downturn); second-lowest value instead of the minimum (robust to one bad quarter); operating margin (OI / revenue); `cfo_ttm` / A_avg.
- **Predictions:** positive. Adds to FQ1 most after shocks (2016 energy, 2020). Doubt it if it is identical in rank to average profitability (correlation above 0.95).
- **Closest known factor / old idea:** profitability, low volatility. The worst-case form is new.
- **Priority:** B.

#### FQ28 · `prof_rank_persistence` — staying in the industry's top third
- **Thesis:** A firm that has ranked in the top third of its industry on gross profitability in nearly every one of the last twelve quarters has an advantage competitors could not copy. Mean-reversion in profitability is slower than the market assumes for such firms.
- **Origin:** new construction of the "moat" idea, without text data.
- **Type · horizon:** quality · 12 months
- **Inputs:** `gross_profit_ttm`, `assets` (F+1).
- **Construction:** on every 63rd session, record r = irank(GP / A_lag). score = (share of the last 12 records with r > 1/6) − (share with r < −1/6). Needs at least 8 records.
- **Variants:** 8, 12 or 20 records (expect 12-20 strongest); CBOP (FQ2) instead of GP; top third only (no penalty for the bottom).
- **Predictions:** positive. Stronger where industry profitability is dispersed. Doubt it if the current rank alone does as well.
- **Closest known factor / old idea:** old `dx_moat_persistence` (0.36) needed text-based peer similarity; this uses only statements and tests persistence directly.
- **Priority:** B.

#### FQ29 · `cash_backing_3y` — three years of earnings against three years of cash
- **Thesis:** Over one year, cash and earnings differ for good reasons. Over three years they should converge. A firm whose cumulative free cash flow stays far below cumulative earnings has built up assets of doubtful value, and a correction follows.
- **Origin:** adapted from Sloan (1996) and Richardson, Sloan, Soliman, Tuna (2005) (from memory); the multi-year level is the new part.
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `net_income_q` (REL), `cfo_q`, `capex_q`, `assets` (F+1).
- **Construction:** over hist(·, 12): SNI = sum of `net_income_q`, SFCF = sum of (`cfo_q` − nz(`capex_q`)). score = −(SNI − SFCF) / A_avg.
- **Variants:** (a) as above; (b) with operating cash flow only, no capex (pure operating accruals); (c) 8 or 16 quarters; (d) ratio SFCF / SNI clipped to [−1, 3] for SNI > 0 only (expected strongest among profitable firms).
- **Predictions:** positive for cash-backed. Stronger among firms with positive earnings and among smaller firms. Doubt it if the one-year `accruals` idea subsumes it.
- **Closest known factor / old idea:** old `accruals` (0.92), one year. FU-C covers accrual changes; this is the accumulated level.
- **Priority:** A. Extends one of the better old ideas with a different window.

#### FQ30 · `revenue_predictability` — how well a trend and seasons explain revenue
- **Thesis:** Recurring, contract-like revenue is worth more than lumpy revenue, and firms with predictable sales surprise less on the downside. The market prices growth more than predictability.
- **Origin:** new.
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `revenue_q` (REL).
- **Construction:** over 16 quarters (at least 12), regress ln(`revenue_q`) on a linear time trend and three fiscal-quarter dummies (quarter = position within the fiscal year). score = −residual standard deviation. Incl. FIN optional (base: ex-FIN).
- **Variants:** (a) as above; (b) −std of year-on-year revenue growth over 12 quarters; (c) 20 quarters; (d) `ind()` of (a) (expected strongest).
- **Predictions:** positive. Stronger around recessions and in industries with mixed business models (software, services). Doubt it if it is only low volatility again.
- **Closest known factor / old idea:** low volatility, quality.
- **Priority:** C.

#### FQ31 · `backlog_coverage` — revenue already contracted
- **Thesis:** Deferred revenue and remaining performance obligations are sales already sold. A high level relative to annual revenue means visibility and customers who pay in advance. Within an industry this is a quality marker.
- **Origin:** new as a level; Rajgopal, Shevlin, Venkatachalam (2003) found order backlog over-priced (from memory), so the sign is a real question.
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `deferred_rev`, `deferred_rev_cur`, `deferred_rev_noncur`, `rpo`, `revenue_ttm` (F+1).
- **Construction:** COV = DRT / `revenue_ttm`. score = ind(COV), only among firms that tag deferred revenue (others missing, not zero), and only in industries where at least 8 firms tag it.
- **Variants:** (a) deferred revenue; (b) `rpo` / `revenue_ttm`, 2019 on only (expected strongest: it includes unbilled contracts); (c) current part only; (d) non-current share of DRT (length of contracts).
- **Predictions:** positive within industry. Stronger in software and business services. Doubt it if the sign is negative as in the backlog paper.
- **Closest known factor / old idea:** old `dx_def_rev_growth` (0.44, median −0.02) tested the growth; this is the level, and it adds `rpo`.
- **Priority:** C.

#### FQ32 · `operating_float` — operations financed by customers and suppliers
- **Thesis:** A firm that collects from customers before it pays suppliers runs on other people's money. Negative working capital shows bargaining power and makes growth self-financing.
- **Origin:** new construction (related to the cash-conversion-cycle spread of Wang 2019, from memory).
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `payables`, `deferred_rev_cur`, `receivables`, `inventory`, `revenue_ttm`, `cogs_ttm` (F+1).
- **Construction:** at each quarter, W = nz(`payables`) + nz(`deferred_rev_cur`) − nz(`receivables`) − nz(`inventory`); needs receivables or payables tagged. FLOAT = mean of W over the last four quarter ends / `revenue_ttm`. score = ind(FLOAT). Ex-FIN.
- **Variants:** (a) as above (expected strongest); (b) without deferred revenue; (c) components alone: −ind(receivables / revenue), −ind(inventory / `cogs_ttm`), +ind(payables / `cogs_ttm`); (d) irank.
- **Predictions:** positive. Stronger in retail, distribution, software. Doubt it if the payables component alone carries it (stretched payables can be distress).
- **Closest known factor / old idea:** old `dx_ccc_spread` (0.25, median 0.01), in days and without deferred revenue. This is in dollars of float per dollar of sales, averaged over the year.
- **Priority:** B.

#### FQ33 · `allowance_level_vs_peers` — how conservatively receivables are reserved
- **Thesis:** A firm that carries a larger bad-debt allowance than its peers for the same receivables is either conservative (hidden reserve, future releases lift earnings) or has worse customers. If conservatism dominates, the level predicts positive returns.
- **Origin:** new as a level.
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `allowance_doubtful`, `receivables` (F+1).
- **Construction:** ALW = `allowance_doubtful` / (`receivables` + `allowance_doubtful`). score = ind(ALW), among firms that tag the allowance. Ex-FIN.
- **Variants:** (a) as above; (b) mean of ind(ALW) over 8 quarterly snapshots; (c) only firms with positive net income in each of the last 8 quarters (expected strongest: bad customers are less likely there, so the reading is conservatism).
- **Predictions:** positive, weak. Doubt it if negative overall and in variant (c).
- **Closest known factor / old idea:** old `dx_reserve_release` (0.25, median −0.17) used the change. The peer-relative level is new.
- **Priority:** C.

#### FQ34 · `conservatism_cscore` — reserves hidden by conservative accounting
- **Thesis:** Expensing R&D creates an asset that is not on the balance sheet. Where that hidden asset is large relative to recorded operating assets, book value and reported profitability levels understate the firm, and its true value is under-estimated by investors using reported numbers.
- **Origin:** adapted from Penman and Zhang (2002), "Accounting conservatism, the quality of earnings, and stock returns" (from memory). Their score also uses LIFO and advertising reserves, which we lack.
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `rnd_q`, `rnd_ttm`, `sga_q`, NOA inputs (F+1).
- **Construction:** C = RDC / max(NOA, 0.1 × A). score = ind(C). Firms with no R&D get C = 0.
- **Variants:** (a) R&D only; (b) (RDC + OGC) / NOA; (c) only firms with C > 0, ranked within industry (expected strongest; avoids a mass at zero).
- **Predictions:** positive, weak. Stronger where asset growth is low (reserves then release into profit). Doubt it if it merely reproduces R&D intensity (FQ57).
- **Closest known factor / old idea:** R&D-to-market; old `dx_org_capital` (0.27).
- **Priority:** C.

---

## C. Safety: leverage, coverage, distress, liquidity (FQ35-FQ45)

#### FQ35 · `distress_score_acct` — bankruptcy scores from the statements
- **Thesis:** Firms with a high accounting-based probability of failure have earned low returns, not high ones: they attract lottery demand and are hard to short. The top 2,000 adds many such firms.
- **Origin:** Ohlson (1980); Altman (1968); Dichev (1998) for the return evidence (from memory).
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `assets`, `liabilities`, `equity`, `current_assets`, `current_liabilities`, `net_income_ttm`, `cfo_ttm`, `op_income_ttm`, `revenue_ttm`, `mcap` (F+1).
- **Construction:** O = −1.32 − 0.407 × ln(A in $M) + 6.03 × TL/A − 1.43 × (CA − CL)/A + 0.0757 × CL/CA − 1.72 × [TL > A] − 2.37 × NI/A − 1.83 × CFO/TL + 0.285 × [NI < 0 and NI[-4] < 0] − 0.521 × (NI − NI[-4]) / (|NI| + |NI[-4]|), with NI = `net_income_ttm`. score = −O. Ex-FIN.
- **Variants:** (a) O-score; (b) Z-lite = 1.2 × (CA − CL)/A + 3.3 × OI/A + 0.6 × mcap/TL + 1.0 × revenue/A (the retained-earnings term is dropped: not in our data); (c) junk-flag count: −(number true of NI < 0, CFO < 0, equity < 0, TL/A > 0.8, interest coverage < 1); (d) mean rank of (a)-(c) (expected strongest).
- **Predictions:** positive for safe. Return concentrated in the short leg, in ranks 1,001-2,000. Doubt it if the sign flips in 2020-2021 only (junk rally) but holds otherwise: that is a known regime, not a failure; doubt it fully if flat in 2012-2019.
- **Closest known factor / old idea:** quality (safety), low volatility. Not in the old library.
- **Priority:** B.

#### FQ36 · `chs_lite` — failure probability with market-value scaling
- **Thesis:** Scaling profits, liabilities and cash by the market value of assets, not book, gives a sharper failure forecast, and high forecast failure risk has earned abnormally low returns.
- **Origin:** Campbell, Hilscher, Szilagyi (2008), "In search of distress risk" (coefficients from memory; verify before use).
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `net_income_q` (REL), `liabilities`/`assets`/`equity`, `cash`, `st_investments`, `mcap`; price and volatility from the price card for the full version.
- **Construction:** MTA = mcap + TL. NIMTA = sum over the last 4 quarters of w_k × `net_income_q` / MTA with w = (8, 4, 2, 1) / 15, most recent first (a weighted average of quarterly, not annualised, profitability). TLMTA = TL / MTA. CASHMTA = CASHX / MTA. MB = mcap / (equity + 0.1 × (mcap − equity)), floored at a small positive. D = −20.26 × NIMTA + 1.42 × TLMTA − 2.13 × CASHMTA + 0.075 × MB − 0.058 × ln(min(price, 15)). score = −D. Incl. FIN optional (base ex-FIN).
- **Variants:** (a) accounting-and-market version above (expected strongest for our neutralised setting); (b) full model adding −7.13 × average excess return and +1.41 × volatility; (c) without the price term.
- **Predictions:** positive for safe. Adds to FQ35 because of market scaling. Doubt it if (a) loses everything once value (book-to-price) is controlled.
- **Closest known factor / old idea:** distress, profitability, leverage.
- **Priority:** B.

#### FQ37 · `interest_coverage` — earnings against the interest bill
- **Thesis:** Firms whose operating profit barely covers interest have no room for error; equity holders are slow to price the constraint until a refinancing forces it. The relation is non-linear: coverage matters below about 3 times and not above 10.
- **Origin:** new construction of a standard credit ratio.
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `op_income_ttm`, `interest_expense_ttm`, `interest_paid_ttm`, `dna_ttm`, `cfo_ttm`, debt items (F+1).
- **Construction:** ICR = OI / `interest_expense_ttm` (interest > 0). If interest is missing or 0 and DEBT = 0, ICR = 15. score = clip(ICR, −5, 15). Missing if interest is missing and DEBT > 0. Ex-FIN.
- **Variants:** (a) as above; (b) EBITDA-based; (c) cash-based: (`cfo_ttm` + INTP + TAXP) / INTP; (d) "zombie" flag: −1 if ICR < 1 at the latest quarter and four quarters earlier, else 0 (expected strongest per unit of turnover); (e) debt-free firms missing instead of 15.
- **Predictions:** positive for high coverage, with most of the effect below 3 times. Stronger in 2022-2023 as rates rose. Doubt it if the low-coverage group out-performs in 2012-2019 as a whole.
- **Closest known factor / old idea:** leverage, distress. Not in the old library as a level.
- **Priority:** B.

#### FQ38 · `net_debt_ebitda` — debt against cash earnings, leases included
- **Thesis:** Net debt relative to EBITDA is the leverage measure lenders and covenants use. High values restrict the firm's choices; equity investors under-weight it when credit is easy.
- **Origin:** new construction of a standard credit ratio.
- **Type · horizon:** quality · 6-12 months
- **Inputs:** debt items, `cash`, `st_investments`, `op_income_ttm`, `dna_ttm`, lease items (F+1).
- **Construction:** if EBITDA > 0: L = NETDEBT / EBITDA clipped to [−5, 10]. If EBITDA ≤ 0 and NETDEBT > 0: L = 10. If EBITDA ≤ 0 and NETDEBT ≤ 0: missing. score = −L. Ex-FIN.
- **Variants:** (a) as above; (b) (NETDEBT + LEASE) (expected strongest: comparable across owners and renters, and across 2019); (c) adding nz(`pension_liab`); (d) `ind()`.
- **Predictions:** positive for low leverage, mainly from the high-leverage tail. Stronger in 2015-2016, 2020, 2022-2023. Doubt it if net-cash firms drive the result (then it is the cash effect of FQ40).
- **Closest known factor / old idea:** leverage; old `dx_hidden_liabilities` (0.36).
- **Priority:** C.

#### FQ39 · `excess_leverage` — leverage above what the firm's type would carry
- **Thesis:** Some leverage is normal for a firm's industry, size and assets. Leverage above that target signals past trouble or aggressive financing and is followed by low returns; leverage as such is not.
- **Origin:** adapted from Caskey, Hughes, Liu (2012), "Leverage, excess leverage, and future returns" (from memory).
- **Type · horizon:** quality · 6-12 months
- **Inputs:** debt items, `assets`, `ppe`, `op_income_ttm`, `rnd_ttm`, `revenue_ttm`, `equity`, `mcap` (F+1).
- **Construction:** LEV = DEBT / (DEBT + mcap). Monthly fit (ex-FIN): LEV on the industry median of LEV, ln A, `ppe`/A, OI/A, mcap/equity (clipped to [0, 20]; a negative-equity dummy), nz(`rnd_ttm`)/`revenue_ttm` and an R&D-missing dummy. score = −residual.
- **Variants:** (a) market leverage (base); (b) book leverage DEBT / A (expected strongest: no price in the dependent variable); (c) residual averaged over the last 4 monthly fits.
- **Predictions:** positive for under-levered. Doubt it if raw leverage does as well as the residual.
- **Closest known factor / old idea:** leverage, distress.
- **Priority:** B.

#### FQ40 · `cash_holdings_excess` — cash beyond what the firm's type would hold
- **Thesis:** Firms hold extra cash when they have risky growth options and expect to need funding. High excess cash therefore marks riskier firms with higher expected returns.
- **Origin:** Simutin (2010), "Excess cash and stock returns" (checked); Palazzo (2012) for the level (from memory).
- **Type · horizon:** risk premia · 6-12 months
- **Inputs:** `cash`, `st_investments`, `assets`, `equity`, `op_income_ttm`, working-capital items, `capex_ttm`, debt items, `rnd_ttm`, `dividends_paid_ttm`, `mcap` (F+1).
- **Construction:** y = ln(CASHX / (A − CASHX)). Monthly fit (ex-FIN) of y on ln A, industry dummies, mcap/equity (clipped), OI/A, (CA − CL − CASHX)/A, capex/A, DEBT/A, nz(R&D)/revenue, a dividend-payer dummy, and cash-flow volatility (FQ24a). score = residual.
- **Variants:** (a) residual (base); (b) raw CASHX / A; (c) CASHX / mcap (a value-like form; see FQ59).
- **Predictions:** positive. A later study found the effect weak once stocks under $5 are dropped, which is our universe, so expect it small. Stronger in ranks 1,001-2,000. Doubt it if negative in both sub-periods.
- **Closest known factor / old idea:** none in the old library; partly opposite to quality (cash-rich firms are often unprofitable).
- **Priority:** C.

#### FQ41 · `liquidity_quick` — liquid assets against short-term obligations
- **Thesis:** A firm that can meet its current liabilities from cash and receivables is not forced into dilutive financing or asset sales when conditions tighten.
- **Origin:** new construction (liquidity ratios appear in Ou and Penman 1989 and in the F-score).
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `cash`, `st_investments`, `receivables`, `current_liabilities`, `current_assets` (F+1).
- **Construction:** QR = (CASHX + nz(`receivables`)) / `current_liabilities`, capped at 5. score = ind(QR). Ex-FIN (they do not tag current items).
- **Variants:** (a) quick ratio; (b) current ratio; (c) only firms with OI < 0 (expected strongest: liquidity matters when the business burns cash); (d) irank.
- **Predictions:** positive, mainly among loss-makers and in tight-credit years. Doubt it if high-liquidity firms are simply cash-rich loss-makers that under-perform.
- **Closest known factor / old idea:** safety leg of quality.
- **Priority:** C.

#### FQ42 · `near_debt_vs_liquidity` — debt due within two years against cash and cash flow
- **Thesis:** Debt falling due matters only if the firm cannot pay or roll it. The shortfall of cash plus free cash flow against debt due within two years, relative to market cap, is the equity that would have to be raised or the terms that would have to be accepted.
- **Origin:** new construction; the old one-year "maturity wall" was flat.
- **Type · horizon:** quality · 3-12 months
- **Inputs:** `debt_current` (quarterly), `debt_due_1y`, `debt_due_2y` (annual table), `cash`, `st_investments`, `cfo_ttm`, `capex_ttm`, `mcap`, interest coverage inputs (F+1).
- **Construction:** NEAR = max(nz(`debt_current`), nz(`debt_due_1y`)) + nz(`debt_due_2y`), missing if all three are missing. LIQ = CASHX + max(FCF, 0). GAP = max(NEAR − LIQ, 0) / mcap. score = −GAP × [ICR (FQ37) < 3]; 0 for firms with debt data and no gap. Ex-FIN.
- **Variants:** (a) as above (expected strongest); (b) without the coverage condition; (c) one-year window only; (d) GAP / A.
- **Predictions:** negative for a large gap, in 2015-2016, 2020 and 2022-2023 mostly. Doubt it if (a) is as flat as the old idea in every sub-period.
- **Closest known factor / old idea:** old `dx_debt_maturity_wall` (−0.02): one-year debt against a coverage multiple. This nets cash and cash flow, extends to two years, scales by market cap and conditions on weak coverage.
- **Priority:** C.

#### FQ43 · `debt_maturity_premium` — firms with long-dated debt
- **Thesis:** Firms with long-maturity debt cannot reduce leverage quickly in downturns, so their leverage and equity risk rise in bad times. They earn a premium over firms with short-maturity debt.
- **Origin:** Chaderina, Weiss, Zechner (2022, JFE), "The maturity premium" (checked).
- **Type · horizon:** risk premia · 12 months
- **Inputs:** `debt_due_1y` … `debt_due_5y`, `debt_due_after5y` (annual, F+1 after the 10-K), `assets`.
- **Construction:** S = sum of the six buckets; need S ≥ 0.05 × A and `debt_due_after5y` tagged. WAM = (0.5 × d1 + 1.5 × d2 + 2.5 × d3 + 3.5 × d4 + 4.5 × d5 + 8 × d_after) / S. score = WAM. Firms without meaningful debt are missing. Ex-FIN.
- **Variants:** (a) WAM; (b) share due after 3 years, (d4 + d5 + d_after) / S (the paper's style of measure; expected strongest); (c) `ind()`; (d) long-term share from the balance sheet, `lt_debt` / DEBT (quarterly, wider coverage).
- **Predictions:** positive. Opposite in sign to the "maturity wall" worry, so the pair is informative. Doubt it if negative after leverage is controlled.
- **Closest known factor / old idea:** old `dx_debt_maturity_wall` (short debt bad; found nothing). This is a risk-premium reading of the same table.
- **Priority:** C.

#### FQ44 · `fin_constraint_ww` — financing constraints from statement data
- **Thesis:** Firms that look financially constrained (low cash flow, no dividend, high debt, slow sales growth in a growing industry) are a mix of distressed and junk stocks. With size neutralised, the index should predict low returns, like other junk measures.
- **Origin:** index from Whited and Wu (2006) (coefficients from memory); the sign in a size-neutral setting is my prediction, opposite to the paper's constraint premium.
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `cfo_ttm`, `dividends_paid_ttm`, `lt_debt`, `assets`, `revenue_ttm` (F+1).
- **Construction:** WW = −0.091 × `cfo_ttm`/A − 0.062 × [dividends > 0] + 0.021 × nz(`lt_debt`)/A − 0.044 × ln(A in $M) + 0.102 × (industry median sales growth) − 0.035 × (own sales growth), growth = `revenue_ttm` / `revenue_ttm`[-4] − 1. score = −WW. Ex-FIN.
- **Variants:** (a) full index; (b) without the size term (expected strongest here, since size is neutralised anyway); (c) the size-and-age index of Hadlock and Pierce (2010), with age from the first date in the price history.
- **Predictions:** positive for unconstrained. Doubt it if the constrained side earns a premium in 2012-2019, as the original paper would have it.
- **Closest known factor / old idea:** size, distress, profitability.
- **Priority:** C. Mainly useful as a conditioner (FQC9).

#### FQ45 · `negative_equity_split` — two kinds of firm with no book equity
- **Thesis:** Firms with negative or near-zero book equity are dropped from value sorts and treated as distressed. Some are: accumulated losses. Others are strong franchises that bought back more than their book. Profitability tells them apart, and the second kind is mis-classified.
- **Origin:** new.
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `equity`, `assets`, `net_income_q` (REL), CBOP inputs (F+1).
- **Construction:** only firms with `equity` ≤ 0.05 × A. score = xrank, within that set, of CBOP / A_lag (FQ2). Others missing. Ex-FIN.
- **Variants:** (a) as above; (b) rank on the sum of `net_income_q` over 12 quarters / A; (c) others set to 0 instead of missing; (d) long side only if also `buyback_ttm` > 0 (equity went negative through repurchases; expected strongest).
- **Predictions:** positive inside the group. A small set (perhaps 5-8% of names), so judged by information coefficient more than Sharpe. Doubt it if the profitable negative-equity firms under-perform other profitable firms.
- **Closest known factor / old idea:** profitability, distress. The population is new.
- **Priority:** C.

---

## D. Value: dead or mismeasured? (FQ46-FQ66)

Classic value was negative in the old tests (`value_composite` −0.10, `ebit_ev` −0.12). None of the theses below is plain book-to-price or earnings-to-price. Each changes what "fundamental value" is measured by, or conditions cheapness on something. For all of them the predicted place of strength is the same unless stated: within industries, in ranks 1,001-2,000, and in 2021-2023 more than 2017-2020.

#### FQ46 · `intangible_adj_bp` — book-to-price with home-grown intangibles added and goodwill removed
- **Thesis:** Book equity leaves out research, brands and organisation built through expensed spending, and includes goodwill paid in acquisitions. As intangibles grew, book-to-price stopped measuring cheapness. Correcting book value restores the value effect.
- **Origin:** Eisfeldt, Kim, Papanikolaou (2022), "Intangible value" (checked); Peters and Taylor (2017) for the capital stocks (from memory).
- **Type · horizon:** relative value · 6-12 months
- **Inputs:** `equity`, `goodwill`, `rnd_q`, `sga_q`, `mcap` (F+1).
- **Construction:** score = ind(IBE / mcap), IBE as in the shared definitions. Missing if `equity` is missing. Incl. FIN (for them IBE ≈ equity − goodwill).
- **Variants:** (a) as above (R&D plus 30% of SG&A); (b) the paper's version: capitalise 100% of (`sga_q` + nz(`rnd_q`)) at 20% depreciation; (c) tangible book only, TBE / mcap; (d) across industries, no `ind()`; (e) R&D capital only. Expect (a) or (b) within industry strongest.
- **Predictions:** positive. Beats plain book-to-price by most in technology and health care. Doubt it if (a) and plain book-to-price are equally flat, or if (c) beats (a).
- **Closest known factor / old idea:** value; old `value_composite` (−0.10).
- **Priority:** A. The most cited fix for value, and our data supports it fully.

#### FQ47 · `enterprise_bp` — book-to-price of the operations
- **Thesis:** Book-to-price mixes the pricing of the operating business with the effect of leverage. The operating part (net operating assets over enterprise value) is the one that carries the value premium.
- **Origin:** Penman, Richardson, Tuna (2007, JAR) (checked).
- **Type · horizon:** relative value · 6-12 months
- **Inputs:** `equity`, debt items, `cash`, `st_investments`, `mcap` (F+1).
- **Construction:** EBP = NOA / (mcap + NETDEBT), denominator floored at 0.1 × mcap; NOA may be negative (kept, winsorised). score = ind(EBP). Ex-FIN.
- **Variants:** (a) as above; (b) intangible-adjusted: (NOA − nz(`goodwill`) + RDC + OGC) / EV (expected strongest: combines FQ46 with the leverage split); (c) with LEASE added to both NOA-side debt and EV.
- **Predictions:** positive, and stronger than equity book-to-price. Doubt it if indistinguishable from book-to-price.
- **Closest known factor / old idea:** value.
- **Priority:** B.

#### FQ48 · `net_leverage_given_ebp` — the leverage part of book-to-price
- **Thesis:** Once the operating book-to-price is held fixed, more net leverage has been followed by lower returns, not higher: the market does not charge enough for financing risk, or levered firms are low-quality in ways book value misses.
- **Origin:** Penman, Richardson, Tuna (2007) (checked). A later paper by the same group argues for the opposite sign under a different framework, so this is a live test.
- **Type · horizon:** relative value · 6-12 months
- **Inputs:** as FQ47.
- **Construction:** ND = NETDEBT / mcap, winsorised. Each session, regress ND on EBP (FQ47) across ex-FIN universe members; score = −residual.
- **Variants:** (a) as above; (b) −ind(ND) with no control; (c) DEBT only, ignoring cash; (d) including LEASE. Expect (a) strongest.
- **Predictions:** positive for low net leverage. Doubt it if the sign is positive for leverage in both sub-periods.
- **Closest known factor / old idea:** leverage; FQ39.
- **Priority:** C.

#### FQ49 · `owner_earnings_yield` — cash the owners could take, over enterprise value
- **Thesis:** Earnings yields are distorted by accruals, by stock pay (excluded from cash flow), and by growth capex (which is a choice). Cash flow after stock pay and maintenance capex, before interest, over enterprise value is the yield an acquirer would compute. The old result that SBC-adjusted profitability works suggests the same correction may revive value.
- **Origin:** new construction.
- **Type · horizon:** relative value · 6-12 months
- **Inputs:** `cfo_ttm`, `sbc_ttm`, `capex_ttm`, `dna_ttm`, `interest_expense_ttm`, EV inputs (F+1).
- **Construction:** MCAP = min(nz(`capex_ttm`), `dna_ttm`) if `dna` tagged, else nz(`capex_ttm`). OE = `cfo_ttm` − SBC − MCAP + nz(`interest_expense_ttm`) × (1 − TAU). score = OE / EV. Ex-FIN.
- **Variants:** (a) as above (expected strongest); (b) over EV_all (leases and pensions in the price); (c) no SBC charge; (d) full capex (free cash flow yield); (e) `ind()`.
- **Predictions:** positive. (a) should beat (c) by most in technology. Doubt it if (c) equals (a), or if all versions are as flat as `ebit_ev`.
- **Closest known factor / old idea:** value; old `ebit_ev` (−0.12), old `dx_sbc_adjusted_quality` (1.10).
- **Priority:** A.

#### FQ50 · `gp_ev` — gross profit over enterprise value
- **Thesis:** Gross profit is the cleanest income line and enterprise value the cleanest price. Their ratio equals gross profitability times assets-to-value, so it buys profitable firms that are also cheap in one number.
- **Origin:** adapted from Novy-Marx (2013), who shows the two effects are complementary (from memory).
- **Type · horizon:** relative value · 6-12 months
- **Inputs:** `gross_profit_ttm`, EV inputs (F+1).
- **Construction:** score = ind(GP / EV). Ex-FIN.
- **Variants:** (a) as above; (b) (GP − SBC) / EV (expected strongest); (c) OP / EV (after SG&A, before R&D); (d) no `ind()`.
- **Predictions:** positive. Doubt it if it behaves like sales-to-price (loads on low-margin firms) with no return.
- **Closest known factor / old idea:** value × profitability.
- **Priority:** B.

#### FQ51 · `magic_formula` — cheap and good, by ranks
- **Thesis:** Ranking on earnings yield alone buys bad businesses; ranking on return on capital alone buys expensive ones. Adding the two ranks buys good businesses at fair prices.
- **Origin:** Greenblatt (2006) (from memory).
- **Type · horizon:** relative value · 6-12 months
- **Inputs:** `op_income_ttm`, EV inputs, FQ6 inputs (F+1).
- **Construction:** score = xrank(OI / EV) + xrank(return on tangible capital, FQ6). Ex-FIN.
- **Variants:** (a) as above; (b) irank for both; (c) product of (rank + 0.5); (d) owner earnings yield (FQ49) in place of OI / EV and CBOP (FQ2) in place of FQ6 (expected strongest).
- **Predictions:** positive. Doubt it if no better than the return-on-capital leg alone.
- **Closest known factor / old idea:** value plus profitability.
- **Priority:** B.

#### FQ52 · `value_trap_filter` — cheapness that counts only if the business is sound
- **Thesis:** The cheapest stocks contain a group that is cheap because the business is failing. Removing low-quality names from the long side of value, and leaving the short side alone, keeps the premium and drops the traps.
- **Origin:** adapted from Piotroski (2000), who applied a quality score within cheap stocks (from memory); the asymmetric filter is mine.
- **Type · horizon:** relative value · 6-12 months
- **Inputs:** FQ49 and FQ89 inputs (F+1).
- **Construction:** V = irank(owner earnings yield, FQ49). Q = cross-sectional percentile of the believable-earnings composite (FQ89). score = V if V ≤ 0; score = V if V > 0 and Q ≥ 0.3; score = 0 if V > 0 and Q < 0.3.
- **Variants:** threshold 0.2, 0.3, 0.5; Q = F-score ≥ 5 (FQ86); Q = not in the worst fifth of the O-score (FQ35); V = FQ46. Expect the composite Q at 0.3 strongest.
- **Predictions:** positive and above V alone. Doubt it if filtered and unfiltered value do not differ.
- **Closest known factor / old idea:** value conditioned on quality.
- **Priority:** B.

#### FQ53 · `multiple_residual_quality` — cheap for its quality
- **Thesis:** A firm's multiple should reflect its margins, growth, stability and leverage. The part of the multiple these do not explain is mispricing (or an omitted quality), and it reverts.
- **Origin:** adapted from Rhodes-Kropf, Robinson, Viswanathan (2005) (from memory) and Bartram and Grinblatt (2018) (checked).
- **Type · horizon:** relative value · 3-12 months
- **Inputs:** EV inputs, `revenue_ttm`, `gross_profit_ttm`, `op_income_ttm`, `rnd_ttm`, `assets`, debt items, FQ23 (F+1).
- **Construction:** monthly fit, ex-FIN, EV > 0, revenue > 0: y = ln(EV / `revenue_ttm`) on gross margin; operating margin (clipped ±1); a loss dummy; year-on-year revenue growth (clipped [−0.5, 1.5]); nz(R&D)/revenue; ln A; DEBT / A; gross-margin stability (FQ23, missing → cross-sectional median); 2-digit SIC dummies. Huber loss. score = −residual, recomputed daily with current EV.
- **Variants:** (a) as above; (b) y = ln(mcap / IBE) with return on equity, growth, payout and leverage (book-based); (c) plain OLS; (d) fitted separately in ranks 1-1,000 and 1,001-2,000 (expected strongest: pricing of growth differs by size).
- **Predictions:** positive. Faster than other value ideas (3-6 months) because the residual contains recent price moves. Doubt it if the return is only the short-term reversal already in the residual (check by lagging the price input a month).
- **Closest known factor / old idea:** value; long-term reversal.
- **Priority:** A.

#### FQ54 · `agnostic_fair_value` — fair value from a regression on statement items in dollars
- **Thesis:** A linear combination of statement items that best reproduces market values across firms gives a peer-implied fair value with no model choices. Firms priced below it converge upward.
- **Origin:** Bartram and Grinblatt (2018, JFE), "Agnostic fundamental analysis works" (checked).
- **Type · horizon:** relative value · 3-12 months
- **Inputs:** `mcap`; `assets`, `equity`, `lt_debt`, `debt_current`, `cash`, `current_assets`, `current_liabilities`, `ppe`, `goodwill`, `intangibles`, `revenue_ttm`, `cogs_ttm`, `sga_ttm`, `rnd_ttm`, `op_income_ttm`, `pretax_income_ttm`, `net_income_ttm`, `cfo_ttm`, `capex_ttm`, `dividends_paid_ttm`, `buyback_ttm`, `dna_ttm`, `tax_expense_ttm` (all F+1).
- **Construction:** monthly fit, ex-FIN: mcap on the 23 items in dollars (missing → 0, plus a missing dummy times assets for `cogs`, `sga`, `rnd`, `current_assets`), with intercept, weighted by 1 / A² (so it is a regression of mcap/A on items/A). Fair value P = fitted. M = (P − mcap) / mcap, clipped to [−3, 3]. score = M, recomputed daily with current mcap.
- **Variants:** (a) as above; (b) unweighted OLS in dollars (closest to the paper; dominated by the largest firms); (c) fitted within 1-digit SIC groups; (d) ridge with a small penalty. Expect (a) or (c) strongest.
- **Predictions:** positive. Decays over many months. Doubt it if the signal is mostly size (large fitted errors for small firms) or reduces to earnings yield.
- **Closest known factor / old idea:** value. Differs from FQ53: dollar levels and no chosen ratios.
- **Priority:** B.

#### FQ55 · `normalised_earnings_yield` — earnings power averaged over the cycle
- **Thesis:** One year of earnings is a poor guide for cyclical firms: the yield looks highest at the peak. Averaging operating income over five years, or applying the firm's median margin to current sales, gives the earning power the price should be compared with.
- **Origin:** adapted from Graham and Dodd's averaged earnings (from memory).
- **Type · horizon:** relative value · 6-12 months
- **Inputs:** `op_income_ttm`, `revenue_ttm`, EV inputs (F+1); 2009-2011 as lookback.
- **Construction:** take OI at lags 0, 4, 8, 12, 16 quarters (at least 3 present). NE = mean. score = NE / EV. Ex-FIN.
- **Variants:** (a) 5-year mean; (b) 3-year mean; (c) margin-normalised: `revenue_ttm` × median of (OI / revenue) at those lags, over EV (expected strongest: uses today's scale); (d) peak: maximum of the lags over EV (recovery potential).
- **Predictions:** positive. Stronger in energy, materials, industrials, semiconductors. Doubt it if (a)-(c) are no better than one-year OI / EV.
- **Closest known factor / old idea:** value; old `ebit_ev`.
- **Priority:** B.

#### FQ56 · `cash_vs_accrual_yield` — the cash part of the earnings yield
- **Thesis:** Earnings yield is cash-flow yield plus accrual yield. The cash part predicts returns positively; the accrual part negatively. Sorting on earnings yield nets them against each other.
- **Origin:** adapted from Desai, Rajgopal, Venkatachalam (2004), "Value-glamour and accruals mispricing" (from memory).
- **Type · horizon:** relative value · 6-12 months
- **Inputs:** `cfo_ttm`, `net_income_ttm`, `mcap` (F+1).
- **Construction:** score = xrank(`cfo_ttm` / mcap) − xrank((`net_income_ttm` − `cfo_ttm`) / mcap). Incl. FIN optional (base ex-FIN).
- **Variants:** (a) as above; (b) irank; (c) free cash flow in place of operating cash flow; (d) the cash leg alone, `cfo_ttm` / mcap (expected to carry most of it).
- **Predictions:** positive. Doubt it if the accrual leg has no negative sign once scaled by price.
- **Closest known factor / old idea:** value, accruals (`accruals` 0.92 scaled by assets).
- **Priority:** B.

#### FQ57 · `rd_to_mcap` — research spending relative to market value
- **Thesis:** Firms that spend heavily on R&D relative to their market value are either mispriced after poor returns or carry risk from uncertain projects. Either way they have earned more.
- **Origin:** Chan, Lakonishok, Sougiannis (2001) (from memory).
- **Type · horizon:** relative value · 6-12 months
- **Inputs:** `rnd_ttm`, `rnd_q`, `sga_ttm`, `mcap` (F+1).
- **Construction:** only firms with `rnd_ttm` > 0. score = ind(`rnd_ttm` / mcap), `ind` computed among R&D firms only.
- **Variants:** (a) as above; (b) RDC / mcap (expected strongest: a stock, less noisy); (c) (`rnd_ttm` + 0.3 × `sga_ttm`) / mcap, all firms; (d) non-R&D firms set to 0 instead of missing.
- **Predictions:** positive. Stronger among past losers and small firms. Doubt it if negative within biotech and positive nowhere else.
- **Closest known factor / old idea:** value; overlaps the intangible part of FQ46.
- **Priority:** B.

#### FQ58 · `net_payout_yield` — cash returned net of cash raised, covered by free cash flow
- **Thesis:** What a firm pays out net of what it raises is a yield that cannot be managed like earnings. It is most informative when the payout is covered by free cash flow rather than borrowed.
- **Origin:** Boudoukh, Michaely, Richardson, Roberts (2007) for net payout yield (from memory); the coverage cap is mine.
- **Type · horizon:** relative value · 6-12 months
- **Inputs:** `dividends_paid_ttm`, `buyback_ttm`, `equity_issued_ttm`, `cfo_ttm`, `capex_ttm`, `sbc_ttm`, `mcap` (F+1). Payment items are tagged only when paid: missing = 0 where `cfo_ttm` exists.
- **Construction:** PAY = nz(dividends) + nz(buybacks). COVERED = min(PAY, max(FCF − SBC, 0)). score = (COVERED − nz(`equity_issued_ttm`)) / mcap. Incl. FIN.
- **Variants:** (a) as above (expected strongest); (b) uncapped net payout yield; (c) average of the last 3 fiscal years (lags 0, 4, 8); (d) dividends only.
- **Predictions:** positive. Doubt it if (a) is no better than (b), or if both fail as net issuance did (0.22).
- **Closest known factor / old idea:** value, net issuance; old `dx_payout_funding_gap` (0.03) scored the uncovered part as a negative. Payout changes and events are FU-S's.
- **Priority:** B.

#### FQ59 · `asset_floor_value` — net cash and liquidation value against market cap
- **Thesis:** A firm trading near the value of its cash and saleable assets net of all liabilities has limited downside and attracts buyers, acquirers and activists. The market neglects such firms, especially small loss-makers.
- **Origin:** adapted from Graham's net-current-asset rule; liquidation weights from Berger, Ofek, Swary (1996) (from memory).
- **Type · horizon:** relative value · 6-12 months
- **Inputs:** `cash`, `st_investments`, `receivables`, `inventory`, `ppe`, `current_assets`, `liabilities`/`assets`/`equity`, `cfo_ttm`, `capex_ttm`, `mcap` (F+1).
- **Construction:** LIQV = CASHX + 0.715 × nz(`receivables`) + 0.547 × nz(`inventory`) + 0.535 × nz(`ppe`) − TL. If FCF < 0, subtract |FCF| (a year of burn). score = LIQV / mcap, clipped to [−3, 2]. Ex-FIN.
- **Variants:** (a) as above; (b) net cash: (CASHX − DEBT) / mcap; (c) net current assets: (`current_assets` − TL) / mcap; (d) (a) without the burn charge; (e) top tail only: score = max(LIQV / mcap, 0). Expect (a) strongest; (e) tests whether only the extreme matters.
- **Predictions:** positive, from the top tail. Stronger in ranks 1,001-2,000 and biotech. Doubt it if the top tail under-performs (cash being burnt faster than one year assumed).
- **Closest known factor / old idea:** value; cash holdings (FQ40).
- **Priority:** B.

#### FQ60 · `residual_income_vp` — value from book and fading profitability, over price
- **Thesis:** Intrinsic value is book value plus the present value of profits above the cost of equity, which fade toward the industry norm. The ratio of this value to price combines book-to-price and profitability with a stated fade, and predicts returns better than either.
- **Origin:** adapted from Frankel and Lee (1998), who used analyst forecasts (from memory); here profitability is faded from the trailing value, so no estimates are needed.
- **Type · horizon:** relative value · 6-12 months
- **Inputs:** `equity`, `net_income_ttm`, `dividends_paid_ttm`, `mcap` (F+1).
- **Construction:** needs equity > 0. r = 0.10. ROE_0 = `net_income_ttm` / mean(equity, equity[-4]), clipped to [−0.5, 0.5]. Target T = industry median ROE that session, clipped to [0, 0.25]. ROE_t = T + (ROE_0 − T) × 0.6^t for t = 1..5. Payout k = clip(dividends / net income, 0, 1) if net income > 0, else 0. B_0 = equity; B_t = B_{t−1} × (1 + ROE_t × (1 − k)). V = B_0 + Σ_{t=1..5} (ROE_t − r) × B_{t−1} / (1 + r)^t + (ROE_5 − r) × B_4 / (r × (1 + r)^5). score = ind(V / mcap). Incl. FIN.
- **Variants:** fade 0.4, 0.6, 0.8 a year; book = IBE (FQ46) with earnings adjusted by adding back R&D and subtracting 0.2 × RDC[-4] (expected strongest); r = 0.08 or 0.12.
- **Predictions:** positive. Doubt it if no better than book-to-price within industry.
- **Closest known factor / old idea:** value plus profitability.
- **Priority:** B.

#### FQ61 · `model_forecast_ep` — next year's earnings from a cross-sectional model, over price
- **Thesis:** Trailing earnings are a noisy guide to next year's, especially for loss-makers and high-accrual firms. A simple cross-sectional model forecasts next year's earnings; the forecast over price is a forward earnings yield that needs no analysts and covers every firm.
- **Origin:** adapted from Hou, van Dijk, Zhang (2012) and Li and Mohanram (2014) (from memory).
- **Type · horizon:** relative value · 6-12 months
- **Inputs:** `net_income_ttm`, `cfo_ttm`, `assets`, `equity`, `dividends_paid_ttm`, `mcap` (F+1).
- **Construction:** observation = company × period end. Target y = `net_income_ttm`[+4] / A. Predictors (all / A): net income; a loss dummy; loss dummy × net income; accruals (net income − CFO); dividends; a payer dummy; equity; asset growth A / A[-4] − 1. At the last session of each calendar quarter, fit pooled OLS on observations whose target has `avail` on or before that session and whose period end is within the previous 5 years (winsorised). Apply to each company's latest available period: Ê = fitted × A. score = Ê / mcap. Incl. FIN with a FIN dummy.
- **Variants:** (a) as above; (b) plus industry dummies; (c) adding CBOP (FQ2) and SBC / A as predictors (expected strongest); (d) forecast of operating income over EV.
- **Predictions:** positive; better than trailing earnings yield, most among loss-makers. Doubt it if rank correlation with trailing earnings yield exceeds 0.95.
- **Closest known factor / old idea:** value (earnings yield); the "expected growth" part of old `roe`.
- **Priority:** B.

#### FQ62 · `equity_duration` — how far in the future the value lies
- **Thesis:** Stocks whose value depends on distant cash flows (low current profits and payout relative to price) have earned less than stocks that pay back soon. Duration summarises book-to-price, profitability and growth in one risk-based number.
- **Origin:** Dechow, Sloan, Soliman (2004), "Implied equity duration" (checked; parameter values from memory).
- **Type · horizon:** risk premia · 12 months
- **Inputs:** `equity`, `net_income_ttm`, `revenue_ttm`, `mcap` (F+1).
- **Construction:** needs equity > 0. r = 0.12, T = 10. ROE_0 = `net_income_ttm` / equity[-4] (clipped ±0.5); g_0 = `revenue_ttm` / `revenue_ttm`[-4] − 1 (clipped [−0.3, 1]). ROE_t = 0.12 + 0.57 × (ROE_{t−1} − 0.12); g_t = 0.06 + 0.24 × (g_{t−1} − 0.06). B_t = B_{t−1} × (1 + g_t); CF_t = ROE_t × B_{t−1} − (B_t − B_{t−1}). PV = Σ_{t=1..T} CF_t / (1 + r)^t. DUR = Σ t × CF_t / (1 + r)^t / mcap + (T + (1 + r) / r) × (mcap − PV) / mcap. score = −DUR.
- **Variants:** (a) as above; (b) T = 15; (c) `ind()` (expected strongest); (d) ROE from CBOP-based earnings.
- **Predictions:** positive for short duration. Works with falling and with rising rates only if it is a premium, not a rate bet: 2022 strong positive, 2020 negative is the rate-bet pattern. Doubt it as an alpha if all of it comes from 2022.
- **Closest known factor / old idea:** value, profitability. Also a conditioner (FQC7).
- **Priority:** C.

#### FQ63 · `value_own_history` — cheap against its own past
- **Thesis:** A firm trading at a much lower multiple of gross profit than its own five-year norm has been de-rated. When the fundamentals behind the multiple are intact, part of the de-rating reverses.
- **Origin:** new construction (related to long-term reversal, De Bondt and Thaler 1985, from memory).
- **Type · horizon:** reversal · 6-12 months
- **Inputs:** `gross_profit_ttm`, EV inputs (F+1).
- **Construction:** y = ln(EV / GP) for GP > 0, recorded on every 63rd session. z = (y today − mean of the last 20 records) / std of those records (at least 12). score = −z, only if GP ≥ GP[-4] (fundamentals not falling); else 0.
- **Variants:** (a) as above; (b) without the condition; (c) y measured relative to the industry median before the z-score (expected strongest: removes sector re-ratings); (d) 12 records.
- **Predictions:** positive. Overlaps long-term price reversal; the gross-profit condition should improve on it. Doubt it if (a) is no better than (b).
- **Closest known factor / old idea:** long-term reversal, value.
- **Priority:** C.

#### FQ64 · `billings_adj_sales_ev` — sales including what has been billed and not yet recognised
- **Thesis:** For firms paid in advance, recognised revenue lags the business. Revenue plus the change in deferred revenue (billings) over enterprise value measures cheapness on what customers actually committed this year.
- **Origin:** new.
- **Type · horizon:** relative value · 3-12 months
- **Inputs:** `revenue_ttm`, deferred-revenue items, EV inputs (F+1).
- **Construction:** only firms with DRT / `revenue_ttm` > 0.1. BILL = `revenue_ttm` + (DRT − DRT[-4]) (change = 0 across ASC 606 adoption or if missing). score = ind(BILL / EV), `ind` within the eligible set.
- **Variants:** (a) as above; (b) BILL × gross margin / EV (expected strongest); (c) using `rpo` change, 2019 on.
- **Predictions:** positive, small set of names. Doubt it if it only ranks firms by sales-to-EV.
- **Closest known factor / old idea:** sales-to-price; old `dx_def_rev_growth` (growth, not value).
- **Priority:** C.

#### FQ65 · `fin_ptbv_rote_resid` — banks and insurers: price-to-tangible-book against return on tangible equity
- **Thesis:** Financial stocks are priced along a line: higher return on tangible equity earns a higher price-to-tangible-book. A firm well below the line is cheap for its profitability, and analysts and acquirers use exactly this comparison, so gaps close.
- **Origin:** new for this library (standard practice in bank valuation).
- **Type · horizon:** relative value · 3-12 months
- **Inputs:** `equity`, `goodwill`, `intangibles`, `net_income_ttm`, `assets`, `mcap` (F+1).
- **Construction:** FIN only; within each 2-digit SIC group of 60-67 with at least 15 names (else all FIN). TBE > 0. ROTE = `net_income_ttm` / mean(TBE, TBE[-4]), clipped to [−0.1, 0.4]. Each session: ln(mcap / TBE) on ROTE and ln A. score = −residual.
- **Variants:** (a) as above; (b) adding TBE / A (capital) as a regressor; (c) simple irank(TBE / mcap) + irank(`net_income_ttm` / mcap) within FIN; (d) ROTE averaged over 3 years (lags 0, 4, 8; expected strongest: through-the-cycle).
- **Predictions:** positive. Stronger for banks than for insurers or brokers. Doubt it if negative in stress years (2020, early 2023), where cheap banks were cheap for cause.
- **Closest known factor / old idea:** value × profitability. Financials were not treated separately before.
- **Priority:** B.

#### FQ66 · `value_remeasured_composite` — value built only from the corrected measures
- **Thesis:** If value is mismeasured, not dead, a composite of the corrected measures should work where the old composite of book, earnings, cash flow and sales yields did not.
- **Origin:** new composite; motivation from Gonçalves and Leonard (2023, JFE), who find a fundamental-to-market ratio keeps the premium that book-to-market lost (checked).
- **Type · horizon:** relative value · 6-12 months
- **Inputs:** those of FQ46, FQ49, FQ50, FQ55, FQ58, FQ69.
- **Construction:** score = mean of irank of: IBE / mcap (FQ46a); owner earnings yield (FQ49a); (GP − SBC) / EV (FQ50b); margin-normalised earnings yield (FQ55c); covered net payout yield (FQ58a); taxable income yield (FQ69). At least 3 present. Ex-FIN.
- **Variants:** (a) equal weights; (b) dropping one component at a time (six runs, to see which carries it); (c) xrank instead of irank; (d) times the trap filter of FQ52.
- **Predictions:** positive where the old composite was not. Doubt the whole "mismeasured" story if this is as flat as `value_composite` in 2012-2019 and in ranks 1,001-2,000.
- **Closest known factor / old idea:** old `value_composite` (−0.10).
- **Priority:** A. The single cleanest answer to the brief's question.

---

## E. Tax as a lens on earnings and value (FQ67-FQ74)

Tax notes are annual for most firms, so these signals step once a year at the 10-K. All tax quantities are missing in the TCJA window unless stated. FIN included unless stated.

#### FQ67 · `tax_backed_earnings` — three years of book profit against three years of tax paid
- **Thesis:** Income reported to the tax authority is harder to inflate than income reported to shareholders. A firm whose cash taxes over several years confirm its pretax profit has earnings that persist; one that reports profit and pays little tax, year after year, more often disappoints.
- **Origin:** adapted from Lev and Nissim (2004, TAR) (checked) and Hanlon (2005) (from memory). The multi-year cash-tax ratio within industry is the new construction.
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `taxes_paid_ttm`, `tax_current_ttm`, `pretax_income_ttm` (F+1; annual for many firms).
- **Construction:** at lags k = 0, 4, 8 quarters outside the TCJA window (at least 2): TI_k = TAXP_k / TAU_k (TAXP without its third fallback), PT_k = `pretax_income_ttm`. Need Σ PT_k > 0. R = Σ TI_k / Σ PT_k, clipped to [0, 2]. score = ind(R). Firms with Σ PT_k ≤ 0 are missing.
- **Variants:** (a) as above (expected strongest); (b) current tax expense only, no cash taxes; (c) one year; (d) scaled by assets: (Σ TI − Σ PT) / A; (e) "fresh": (a) only in the 60 sessions after a 10-K became available.
- **Predictions:** positive for tax-backed earnings. Stronger among domestic-focused industries (foreign income is taxed at other rates and adds noise) and among profitable small firms. Doubt it if low-tax multinationals (technology, pharma) drive a negative result within industry.
- **Closest known factor / old idea:** old `dx_btd_quality` (0.34): one year, current tax expense, scaled by assets, not industry-relative.
- **Priority:** B.

#### FQ68 · `cash_etr_volatility` — a tax rate that jumps around
- **Thesis:** What matters for risk is not how low a firm's tax rate is but how unstable. A volatile cash tax rate reflects positions that may be reversed, lumpy settlements and earnings whose after-tax level is hard to forecast.
- **Origin:** adapted from Guenther, Matsunaga, Williams (2017), "Is tax avoidance related to firm risk?" (from memory).
- **Type · horizon:** quality · 12 months
- **Inputs:** `taxes_paid_ttm`, `tax_expense_q`, `pretax_income_ttm`, `pretax_income_q` (F+1).
- **Construction:** annual rate e_k = `taxes_paid_ttm` / `pretax_income_ttm` at lags k = 0, 4, 8, 12, 16 with pretax > 0, clipped to [0, 1], TCJA-window lags dropped; at least 3. score = −std of e_k.
- **Variants:** (a) cash rate, annual (base); (b) book rate, quarterly: std of `tax_expense_q` / `pretax_income_q` over 12 quarters with pretax > 0 (wider coverage; expected strongest in information coefficient); (c) `ind()`.
- **Predictions:** positive for stable. Doubt it if it only repeats earnings volatility (FQ24).
- **Closest known factor / old idea:** earnings volatility; old `dx_tax_surprise` (0.88) is the quarterly change, FU-C's area.
- **Priority:** C.

#### FQ69 · `taxable_income_yield` — the profit declared to the tax authority, over price
- **Thesis:** Estimated taxable income (current tax divided by the statutory rate) is an earnings number computed under rules that allow little discretion. Its yield is a value measure free of the accruals, write-downs and stock-pay effects that blur the earnings yield.
- **Origin:** new as a value measure (the income estimate follows Lev and Nissim 2004).
- **Type · horizon:** relative value · 6-12 months
- **Inputs:** `tax_current_ttm`, `taxes_paid_ttm`, `mcap` (F+1; annual steps).
- **Construction:** TI = `tax_current_ttm` / TAU, else `taxes_paid_ttm` / TAU. score = TI / mcap, clipped to [−0.2, 0.5]. Missing if neither tax item is tagged.
- **Variants:** (a) as above; (b) cash taxes first; (c) mean of the last 3 years' TI over mcap (expected strongest: tax payments are lumpy); (d) `ind()`; (e) kept through the TCJA window.
- **Predictions:** positive. Stronger than earnings yield among firms with large accruals or special items. Weaker for multinationals. Doubt it if it is negative within industries while earnings yield is flat (it would then only identify high-tax firms).
- **Closest known factor / old idea:** value (earnings yield); old `dx_btd_quality` used the same income estimate as a quality gap, not a yield.
- **Priority:** B.

#### FQ70 · `fully_taxed_ey` — earnings yield at a normal tax rate
- **Thesis:** Net income is flattered when the tax rate is temporarily low (loss carry-forwards, one-off benefits) and depressed when it is temporarily high. Pretax income taxed at the statutory rate gives a comparable earnings yield; the gap between reported and fully taxed income does not persist.
- **Origin:** new.
- **Type · horizon:** relative value · 6-12 months
- **Inputs:** `pretax_income_ttm`, `net_income_ttm`, `mcap` (F+1). Not masked in the TCJA window (pretax income is unaffected), except variant (b).
- **Construction:** score = `pretax_income_ttm` × (1 − TAU) / mcap.
- **Variants:** (a) as above; (b) the gap: −(`net_income_ttm` − `pretax_income_ttm` × (1 − TAU)) / mcap (expected strongest as a separate signal: low-tax earnings fade); (c) `ind()` of (a).
- **Predictions:** (a) positive, a little better than net-income yield; (b) positive (penalises tax-flattered earnings). Doubt (b) if firms with structurally low rates (stable for years) dominate; then use the gap relative to the firm's own 3-year mean.
- **Closest known factor / old idea:** value; old `dx_tax_surprise`.
- **Priority:** C.

#### FQ71 · `deferred_tax_share` — book profit running ahead of taxable profit
- **Thesis:** Deferred tax expense arises when income is recognised in the accounts before it is taxed. A large positive amount over two years marks income pulled forward through accounting choices, which is less persistent.
- **Origin:** Hanlon (2005); Phillips, Pincus, Rego (2003) (from memory).
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `tax_deferred_ttm`, `assets` (F+1).
- **Construction:** D2 = (`tax_deferred_ttm` + `tax_deferred_ttm`[-4]) / A_avg, both outside the TCJA window (else the one available). score = −D2. Ex-FIN.
- **Variants:** (a) as above; (b) one year; (c) only the positive part: −max(D2, 0) (expected strongest: negative deferred tax has other causes); (d) `ind()`.
- **Predictions:** negative for large positive deferred tax. Stronger outside capital-intensive industries, where accelerated depreciation creates deferred tax for benign reasons (hence variant d). Doubt it if nothing remains within industry.
- **Closest known factor / old idea:** accruals; old `dx_btd_quality`. This isolates temporary differences.
- **Priority:** C.

#### FQ72 · `unrecognised_dta_value` — a tax shield the balance sheet does not show
- **Thesis:** A valuation allowance is a deferred tax asset the firm was not allowed to recognise because future profit was doubtful. Once the firm is profitable, that allowance is a real shield against future tax and will be released into earnings. Relative to market cap, it is a hidden asset investors overlook.
- **Origin:** new as a level; the old idea tested the release event.
- **Type · horizon:** relative value · 6-12 months
- **Inputs:** `dta_valuation_allowance`, `dta_gross` (annual, F+1 after the 10-K), `pretax_income_ttm`, `op_income_ttm`, `mcap`.
- **Construction:** only firms with a tagged allowance and `pretax_income_ttm` > 0 at the latest period. score = min(`dta_valuation_allowance` / mcap, 0.5). Others missing.
- **Variants:** (a) as above; (b) requiring also OI > 0 in the last two quarters' TTM values (two confirmations of profit; expected strongest); (c) requiring allowance / `dta_gross` > 0.5 (mostly unrecognised); (d) others set to 0.
- **Predictions:** positive. Small set of names (recent turnarounds), mostly ranks 1,001-2,000. Doubt it if these firms under-perform (their profit was temporary and the allowance was justified).
- **Closest known factor / old idea:** old `dx_val_allowance_release` (−0.06) bought or sold after the release. This buys before it, conditional on profit.
- **Priority:** B.

#### FQ73 · `loss_firm_va_signal` — what the auditors think of a loss-maker's future
- **Thesis:** A loss-making firm must judge, with its auditor, whether future profits will be enough to use its tax losses. A firm that still recognises most of its deferred tax assets is telling us the losses are expected to be temporary; a full allowance says they are not. This is private information stated in the tax note.
- **Origin:** adapted from Dhaliwal, Kaplan, Laux, Weisbrod (2013), "The information content of tax expense for firms reporting losses" (from memory).
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `dta_valuation_allowance`, `dta_gross` (annual), `pretax_income_ttm` (F+1).
- **Construction:** only firms with `pretax_income_ttm` < 0 and `dta_gross` > 0. VR = clip(allowance / `dta_gross`, 0, 1). score = −VR.
- **Variants:** (a) as above; (b) only firms with losses in both of the last two years (expected strongest: the judgement is hardest there); (c) universe-wide with profitable firms set to 0; (d) change in VR over a year (list for FU-C).
- **Predictions:** positive for low allowance ratios. Stronger outside biotech (where full allowances are universal and uninformative). Doubt it if low-allowance loss firms do worse, which would mean the non-recognition is aggressive accounting, not information.
- **Closest known factor / old idea:** old `dx_val_allowance_release`. Different population and reading.
- **Priority:** B.

#### FQ74 · `utb_intensity` — reserves for uncertain tax positions
- **Thesis:** Reserves for uncertain tax positions have historically been settled for much less than booked, so a large reserve is partly a hidden cushion that later flows into earnings. Against this, large reserves mark aggressive tax planning. The level relative to peers tests which view prices.
- **Origin:** new as a return signal; the settlement evidence is Robinson, Stomberg, Towery (2016) (from memory).
- **Type · horizon:** quality · 12 months
- **Inputs:** `unrecognized_tax_benefits` (annual, F+1 after the 10-K), `assets`, `mcap`.
- **Construction:** U = `unrecognized_tax_benefits` / A. score = ind(U), among firms that tag it. Ex-FIN.
- **Variants:** (a) / assets; (b) / mcap (expected strongest if the cushion view holds: it is a yield); (c) / sum of the last 3 years' cash taxes (years of tax at stake).
- **Predictions:** positive, weak. Doubt it if negative in both sub-periods; the aggressive-planning view then wins and the sign should be flipped in later use.
- **Closest known factor / old idea:** conservatism (FQ34). Not in the old library.
- **Priority:** C. Sign uncertain.

---

## F. Balance-sheet structure (FQ75-FQ81)

#### FQ75 · `noa_level` — a bloated operating balance sheet
- **Thesis:** Net operating assets are the running total of all past earnings not yet received in cash. A high level relative to assets means years of earnings ahead of cash flows; investors who focus on earnings over-value such firms.
- **Origin:** Hirshleifer, Hou, Teoh, Zhang (2004), "Do investors overvalue firms with bloated balance sheets?" (from memory).
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `equity`, debt items, `cash`, `st_investments`, `assets` (F+1).
- **Construction:** score = −NOA / A_lag. Ex-FIN.
- **Variants:** (a) as above; (b) −ind(NOA / A_lag) (expected strongest: capital intensity is an industry trait); (c) excluding goodwill and intangibles from NOA (organic bloat only); (d) NOA / `revenue_ttm`.
- **Predictions:** positive for lean balance sheets. Doubt it if it is subsumed by asset growth, which was negative in the old tests (−0.14); then expect it flat too.
- **Closest known factor / old idea:** accruals, investment. Old `accruals` was labelled "accruals + net operating assets" but its code uses only one-year accruals, so the level is untested.
- **Priority:** B.

#### FQ76 · `goodwill_share` — how much of the firm was bought
- **Thesis:** Goodwill is what acquirers paid above identifiable assets. Firms whose balance sheet is mostly goodwill grew by acquisition, earn low returns on the price paid and are exposed to write-downs. Investors rarely discount it until an impairment.
- **Origin:** new as a plain level.
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `goodwill`, `intangibles`, `assets`, `equity`, `mcap` (F+1).
- **Construction:** G = nz(`goodwill`) / A (untagged goodwill = none, where assets exist). score = −G. Incl. FIN.
- **Variants:** (a) goodwill / assets; (b) (goodwill + intangibles) / assets; (c) goodwill / mcap (expected strongest: large where the market already doubts the asset and a write-down is near); (d) −ind(G); (e) only firms with G > 0.
- **Predictions:** negative for high goodwill. Stronger in downturns (2015-2016 energy, 2020). Doubt it if serial acquirers with high returns on capital dominate and the sign is positive.
- **Closest known factor / old idea:** old `dx_goodwill_impairment_risk` (0.56) was an event forecast; old `dx_acq_vs_organic_growth` (0.72) used growth. This is the stock.
- **Priority:** C.

#### FQ77 · `capital_age` — old plant and equipment
- **Thesis:** Firms operating old capital are more exposed to technology shocks, because replacing it is costly, and have earned a premium. Old capital also means low recent investment, which the investment effect rewards.
- **Origin:** Lin, Palazzo, Yang (2020, JME), "The risks of old capital age" (checked). The proxies below are mine; the paper builds age from investment histories.
- **Type · horizon:** risk premia · 12 months
- **Inputs:** `capex_ttm`, `ppe`, `dna_ttm` (F+1); 2009-2011 as lookback.
- **Construction:** renewal rate RR = (sum of `capex_ttm` at lags 0, 4, 8) / (3 × mean of `ppe` at lags 0, 4, 8, 12). score = −ind(RR). Needs `ppe` > 0.02 × A. Ex-FIN.
- **Variants:** (a) renewal rate, 3 years; (b) 5 years (lags to 16); (c) remaining life: −ind(`ppe` / `dna_ttm`) (low remaining life = old; note `dna` includes amortisation); (d) recursive age: K_t = 0.9 × K_{t−1} + capex_t, AGE_t = 0.9 × K_{t−1} × (AGE_{t−1} + 1) / K_t, yearly, started at K = `ppe`, AGE = 5 (expected closest to the paper, but needs long history).
- **Predictions:** positive for old capital. Stronger in manufacturing. Doubt it if flat like `asset_growth` (−0.14), which shares the low-investment side.
- **Closest known factor / old idea:** investment; old `asset_growth`.
- **Priority:** C.

#### FQ78 · `operating_leverage` — operating costs relative to assets
- **Thesis:** Firms with large operating costs relative to their assets have profits that swing more than sales. They carry more systematic risk than their beta shows and have earned a premium, within industry.
- **Origin:** Novy-Marx (2011), "Operating leverage" (from memory).
- **Type · horizon:** risk premia · 12 months
- **Inputs:** `cogs_ttm`, `sga_ttm`, `revenue_ttm`, `op_income_ttm`, `assets` (F+1).
- **Construction:** OL = (`cogs_ttm` + nz(`sga_ttm`)) / A; if `cogs` is not tagged, (`revenue_ttm` − OI) / A. score = ind(OL). Ex-FIN.
- **Variants:** (a) as above; (b) fixed-cost share: (nz(`sga_ttm`) + nz(`rnd_ttm`) + nz(`dna_ttm`)) / `revenue_ttm` (costs that do not move with sales; expected to be the purer measure); (c) elasticity: slope of year-on-year change in ln OI on year-on-year change in ln revenue over 16 quarters, for OI > 0 throughout.
- **Predictions:** positive, weak. Doubt it if it equals asset turnover (FQ9) in rank; then it carries no separate information.
- **Closest known factor / old idea:** value (Novy-Marx links the two); old `dx_opex_stickiness` (0.32) tested cost behaviour around sales falls.
- **Priority:** C.

#### FQ79 · `inflexibility` — firms that cannot adjust their scale
- **Thesis:** A firm whose cost-to-sales ratio has ranged widely relative to the volatility of its sales has shown it cannot shrink or expand costs with demand. For such firms operating leverage is real risk, and they earn a premium.
- **Origin:** Gu, Hackbarth, Johnson (2018, RFS), "Inflexibility and stock returns" (checked; construction from memory of the paper's proxy).
- **Type · horizon:** risk premia · 12 months
- **Inputs:** `cogs_q`, `sga_q`, `revenue_q` (REL), `op_income_q` (F+1); 2009-2011 as lookback.
- **Construction:** c_q = (`revenue_q` − `op_income_q`) / `revenue_q` (operating costs to sales). Over 20 quarters (at least 12): RANGE = max(c) − min(c); VOL = std of ln(`revenue_q` / `revenue_q`[-4]). INFLEX = RANGE / VOL. score = xrank(INFLEX). Ex-FIN.
- **Variants:** (a) as above; (b) expanding window from 2009 (the paper uses the full history; expected strongest late in the sample); (c) interaction: (xrank(INFLEX) + 0.5) × (xrank(OL, FQ78) + 0.5).
- **Predictions:** positive; the interaction should beat either alone. Doubt it if INFLEX only identifies firms with one disastrous quarter (then winsorise c before the range).
- **Closest known factor / old idea:** operating leverage; old `dx_opex_stickiness`.
- **Priority:** C.

#### FQ80 · `organic_intangible_share` — intangibles built against intangibles bought
- **Thesis:** Two firms can be equally "intangible": one built its knowledge and brands through its own spending, the other bought them and carries goodwill. Builders show an ability to create value; buyers paid market price for it. The balance sheet shows only the bought kind, so builders look weaker on book measures than they are.
- **Origin:** new.
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `rnd_q`, `sga_q`, `goodwill`, `intangibles`, `assets` (F+1).
- **Construction:** BUILT = RDC + OGC; BOUGHT = nz(`goodwill`) + nz(`intangibles`). Needs BUILT + BOUGHT > 0.05 × A. score = BUILT / (BUILT + BOUGHT). Ex-FIN.
- **Variants:** (a) as above; (b) R&D capital only as BUILT, among R&D firms (expected strongest); (c) `ind()`; (d) flow version: `rnd_ttm` / (`rnd_ttm` + `acquisitions_ttm` averaged over 3 years).
- **Predictions:** positive. Stronger in technology, health care, consumer brands. Doubt it if it is only the negative of FQ76.
- **Closest known factor / old idea:** old `dx_acq_vs_organic_growth` (0.72), in growth rates. This is the stock analogue.
- **Priority:** B.

#### FQ81 · `life_cycle_cf` — stage of life from the pattern of cash flows
- **Thesis:** The signs of operating and financing cash flows place a firm in its life cycle. Mature firms (operations produce cash, financing returns it) earn more than investors expect; firms that burn cash and live on outside finance earn less.
- **Origin:** adapted from Dickinson (2011), "Cash flow patterns as a proxy for firm life cycle" (from memory). She also uses investing cash flow, which we do not have in total.
- **Type · horizon:** quality · 12 months
- **Inputs:** `cfo_ttm`, `debt_issued_ttm`, `debt_repaid_ttm`, `equity_issued_ttm`, `buyback_ttm`, `dividends_paid_ttm` (F+1; payment items missing = 0).
- **Construction:** CFF = nz(debt issued) − nz(debt repaid) + nz(equity issued) − nz(buybacks) − nz(dividends). State: mature (CFO > 0, CFF < 0) = +1; growth (CFO > 0, CFF ≥ 0) = 0; decline (CFO ≤ 0, CFF < 0) = −0.5; start-up or shake-out (CFO ≤ 0, CFF ≥ 0) = −1. score = mean of the state over the last 3 fiscal years (lags 0, 4, 8). Ex-FIN.
- **Variants:** (a) as above; (b) latest year only; (c) continuous: xrank(CFO / A) − xrank(CFF / A) (expected strongest in information coefficient); (d) adding an investing proxy, −(capex + nz(`acquisitions_ttm`)).
- **Predictions:** positive for mature. Doubt it if nothing is left after profitability (FQ2) and net payout (FQ58).
- **Closest known factor / old idea:** old `dx_nef_xbrl` (net external financing, 0.32), profitability.
- **Priority:** C.

---

## G. Levels against peers (FQ82-FQ85)

#### FQ82 · `margin_gap_upside` — value if margins reached the industry's good firms
- **Thesis:** A firm with sales but a margin far below its industry's better firms is worth much more if the gap closes, through new management, an activist, a buyer, or ordinary catch-up. Scaled by enterprise value, the gap measures an option the market prices at little.
- **Origin:** new.
- **Type · horizon:** reversal (fundamental mean reversion) · 6-12 months
- **Inputs:** `op_income_ttm`, `revenue_ttm`, `gross_profit_ttm`, EV inputs (F+1).
- **Construction:** M = OI / `revenue_ttm`. P80 = 80th percentile of M among universe members in the same 2-digit SIC that session (at least 8). UP = max(P80 − M, 0) × `revenue_ttm` × (1 − TAU) / EV, capped at 1. score = UP, only for firms whose gross margin is at least the industry's 30th percentile (the product is competitive; the gap is in overhead); others 0. Ex-FIN.
- **Variants:** (a) as above (expected strongest); (b) without the gross-margin condition; (c) gap to the industry median; (d) raw gap P80 − M without scaling (expected negative: it is inverse profitability; included to show the scaling matters).
- **Predictions:** positive for (a). Stronger in ranks 1,001-2,000 and in industries with takeover activity. Doubt it if (a) is negative like (d).
- **Closest known factor / old idea:** sales-to-price; old `dx_activism_threat` (0.28) used ownership data. Competes with FQ84 (high margin against peers is good): both are tested on purpose.
- **Priority:** B.

#### FQ83 · `knn_peer_value_gap` — cheap against firms with the same economics
- **Thesis:** SIC codes group firms with different economics and split firms with the same. Twenty nearest neighbours in the space of margins, growth, asset mix and size are better comparables; a firm priced below them converges.
- **Origin:** new construction (peer choice by fundamentals; cf. Bhojraj and Lee 2002, "Who is my peer?", from memory).
- **Type · horizon:** relative value · 3-12 months
- **Inputs:** `assets`, `gross_profit_ttm`, `op_income_ttm`, `sga_ttm`, `rnd_ttm`, `revenue_ttm`, `ppe`, `cash`, debt items, `capex_ttm`, `dna_ttm`, EV inputs (F+1).
- **Construction:** monthly, ex-FIN: features ln A; GP / revenue; OI / revenue; nz(SG&A) / revenue; nz(R&D) / revenue; revenue growth year on year; `ppe` / A; CASHX / A; DEBT / A; revenue / A; nz(capex) / revenue. Each winsorised and z-scored across the universe; missing → 0. Peers = the 20 nearest firms by Euclidean distance (other CIKs). Daily: y = ln(EV / GP) for GP > 0. score = (median of peers' y) − own y.
- **Variants:** (a) as above; (b) 10 or 40 peers; (c) peers restricted to the same 1-digit SIC; (d) y = ln(EV / revenue) so loss-makers are included (expected most useful in ranks 1,001-2,000); (e) peers found by k-means clusters (30 clusters) instead of neighbours.
- **Predictions:** positive. Better than the same multiple relative to SIC industry. Doubt it if the SIC-relative version is as good.
- **Closest known factor / old idea:** value within industry; the old `rx_fund_*` ideas used fundamental-similarity peers for price signals (1.2-1.7), which suggests such peer groups carry information.
- **Priority:** A.

#### FQ84 · `knn_peer_operator_edge` — better run than firms with the same product economics
- **Thesis:** Among firms with the same gross margin, size, growth and asset mix, the one that keeps more operating profit runs its overhead better. This isolates management quality from the industry and product, which plain margins cannot.
- **Origin:** new.
- **Type · horizon:** quality · 6-12 months
- **Inputs:** as FQ83.
- **Construction:** monthly, ex-FIN: features ln(`revenue_ttm`); GP / revenue; revenue growth; `ppe` / A; nz(`inventory`) / A; nz(`receivables`) / A; CASHX / A; nz(`goodwill`) / A; nz(capex) / revenue. Standardised as in FQ83. Peers = 20 nearest. e = (OI + nz(`rnd_ttm`)) / `revenue_ttm`. score = own e − median of peers' e.
- **Variants:** (a) as above; (b) e after SBC is added to costs: subtract SBC / revenue (expected strongest); (c) cash version: e = (`cfo_ttm` + nz(R&D)) / revenue; (d) mean over the last 4 monthly values.
- **Predictions:** positive. Doubt it if negative (that would support the catch-up story of FQ82 instead).
- **Closest known factor / old idea:** operating profitability, FQ18. The matched-peer control is new.
- **Priority:** B.

#### FQ85 · `frontier_efficiency` — output for a given set of inputs
- **Thesis:** Firms that produce more revenue from the same costs and capital than their industry's norm are efficient, and efficiency reflects managerial ability that persists.
- **Origin:** adapted from Demerjian, Lev, McVay (2012), "Quantifying managerial ability" (from memory), who use data envelopment analysis; a regression residual is the simple version.
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `revenue_ttm`, `cogs_ttm`, `sga_ttm`, `ppe`, `goodwill`, `intangibles`, `rnd_q`, lease items (F+1).
- **Construction:** monthly fit, ex-FIN, with 2-digit SIC dummies: ln(`revenue_ttm`) on ln(`cogs_ttm`), ln(1 + `sga_ttm`), ln(1 + `ppe` + LEASE), ln(1 + RDC), ln(1 + nz(`goodwill`) + nz(`intangibles`)), all in $M. Needs `cogs` tagged. score = residual.
- **Variants:** (a) as above; (b) fitted within 1-digit SIC groups (slopes differ by sector; expected strongest); (c) residual averaged over 12 monthly fits; (d) the residual after also removing ln A and a loss dummy (the paper's second stage removes firm traits to leave "ability").
- **Predictions:** positive. Doubt it if it is a noisy copy of operating margin, or if inefficient firms out-perform (a risk reading found in some efficiency studies).
- **Closest known factor / old idea:** profitability, asset turnover.
- **Priority:** C.

---

## H. Composites, thresholds and timed versions (FQ86-FQ94)

#### FQ86 · `fscore` — Piotroski's nine checks
- **Thesis:** Nine simple yes/no checks of profitability, funding and efficiency separate improving from deteriorating firms. The market is slow to use information that is public but scattered across the statements, most of all among cheap and neglected stocks.
- **Origin:** Piotroski (2000) (from memory).
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `net_income_ttm`, `cfo_ttm`, `assets`, `lt_debt`, `current_assets`, `current_liabilities`, `equity_issued_ttm`, `gross_profit_ttm`, `revenue_ttm` (F+1).
- **Construction:** one point each: (1) NI / A_lag > 0; (2) CFO / A_lag > 0; (3) NI / A_lag above its value 4 quarters earlier; (4) CFO > NI; (5) `lt_debt` / A_avg below 4 quarters earlier (no debt at both dates = 1); (6) current ratio above 4 quarters earlier; (7) nz(`equity_issued_ttm`) < 0.01 × A; (8) gross margin above 4 quarters earlier; (9) revenue / A_lag above 4 quarters earlier. A check with missing inputs counts 0.5. Need at least 6 computable. score = sum. Ex-FIN.
- **Variants:** (a) all firms; (b) only the cheapest third by IBE / mcap (the paper's setting; others missing); (c) only ranks 1,001-2,000; (d) continuous: mean of xrank of the nine underlying quantities (expected strongest: no ties).
- **Predictions:** positive. Stronger in (b) and (c). Doubt it if nothing remains once CBOP (FQ2) is controlled.
- **Closest known factor / old idea:** quality composite. Not in the old library. Five of the nine checks are changes, which overlap FU-C.
- **Priority:** A. The brief asks for it; small-cap half is where it was found.

#### FQ87 · `gscore` — Mohanram's checks for growth firms
- **Thesis:** Among expensive, low book-to-price firms, traditional value signals say nothing. What separates winners is profit above the industry's, stable earnings and growth, and investment in the future (R&D, capex). The market extrapolates glamour without checking these.
- **Origin:** Mohanram (2005) (from memory). The advertising check is dropped (no tag).
- **Type · horizon:** quality · 6-12 months
- **Inputs:** `net_income_q` (REL), `net_income_ttm`, `cfo_ttm`, `revenue_q`, `rnd_ttm`, `capex_ttm`, `assets`, `equity`, `mcap` (F+1).
- **Construction:** only firms in the lowest 40% of `equity` / mcap (negative equity included). One point each, medians taken over the same 2-digit SIC among eligible firms: (1) NI / A_avg > median; (2) CFO / A_avg > median; (3) CFO > NI; (4) std of `net_income_q` / A over 16 quarters < median; (5) std of year-on-year revenue growth over 16 quarters < median; (6) nz(R&D) / A > median; (7) capex / A > median. score = sum. Others missing. Ex-FIN.
- **Variants:** (a) as above; (b) all firms; (c) lowest 20%; (d) continuous mean of iranks (expected strongest).
- **Predictions:** positive within growth firms. Stronger in technology and health care, and in ranks 1,001-2,000. Doubt it if checks 6-7 (investment) hurt: then the conservatism reading fails here.
- **Closest known factor / old idea:** quality within growth. Not in the old library.
- **Priority:** B.

#### FQ88 · `qmj_legs` — which parts of quality add to profitability
- **Thesis:** Quality-minus-junk combines profitability, safety and payout. Profitability is known to work here; the open question is whether safety and payout carry return of their own. Testing each leg after removing profitability answers it.
- **Origin:** Asness, Frazzini, Pedersen (2019), "Quality minus junk" (from memory); the residualised legs are my addition.
- **Type · horizon:** quality · 6-12 months
- **Inputs:** those of FQ2, FQ24, FQ35, FQ58 plus `gross_profit_ttm`, `net_income_ttm`, `cfo_ttm`, `equity`, debt items, `assets` (F+1).
- **Construction:** z = cross-sectional z-score of ranks. PROF = z(mean of z of GP / A, NI / equity (equity > 0), NI / A, CFO / A, GP / revenue, −(NI − CFO) / A). SAFE = z(mean of z of −DEBT / A, −O-score (FQ35a), −earnings volatility (FQ24b)); market beta is left out because the portfolio is beta-neutral. PAY = z(mean of z of −nz(`equity_issued_ttm`) / mcap, uncapped net payout yield (FQ58b), 3-year net payout / 3-year gross profit). score = PROF + SAFE + PAY. Ex-FIN.
- **Variants:** (a) total; (b) SAFE alone; (c) PAY alone; (d) SAFE and (e) PAY each as the residual of a daily cross-sectional regression on CBOP / A_lag (FQ2); (f) SAFE + PAY residualised. Expect (a) strongest; (f) is the informative one.
- **Predictions:** positive. Residual safety should be positive mainly in falling markets; residual payout weakly positive. Doubt the "more than profitability" view if (f) is flat in both sub-periods.
- **Closest known factor / old idea:** quality. The legs net of profitability have not been tested here.
- **Priority:** A.

#### FQ89 · `believable_earnings_composite` — earnings confirmed from several directions
- **Thesis:** Each check on earnings (cash received, tax paid, stock pay counted, no serial one-offs, few losses) is noisy alone. A firm that passes all of them has profits that are real and repeatable; the market prices the reported number.
- **Origin:** new composite, built from the best old results (cash profitability, SBC adjustment, accruals, tax) and their extensions here.
- **Type · horizon:** quality · 6-12 months
- **Inputs:** those of FQ2, FQ4, FQ15, FQ26, FQ29, FQ67.
- **Construction:** score = mean of irank of: CBOP / A_lag (FQ2a); 3-year cash backing (FQ29a); tax-backed earnings (FQ67a, before its `ind`); −SBC burden (FQ4a); −loss frequency (FQ26a); −serial special items (FQ15, 12 quarters). At least 3 present. Ex-FIN.
- **Variants:** (a) equal weights; (b) drop-one (six runs); (c) only the three "confirmation" items (cash backing, tax, SBC), leaving the level of profitability out (expected to show what confirmation adds); (d) xrank.
- **Predictions:** positive; the best single quality idea in this file if the old results carry over. Doubt it if no better than FQ2 alone.
- **Closest known factor / old idea:** `cash_prof`, `dx_sbc_adjusted_quality`, `accruals`, `dx_btd_quality`.
- **Priority:** A.

#### FQ90 · `profit_threshold_cross` — the day trailing-year profit turns positive
- **Thesis:** Many investors and index rules require positive trailing earnings (S&P index eligibility needs positive GAAP earnings over the last four quarters and in the latest quarter; quality and value screens drop loss-makers). When a firm's four-quarter sum first turns positive, the set of possible holders widens, and buying follows over weeks. Our release dating gives the exact day.
- **Origin:** new.
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `net_income_q` (REL: usable from the release).
- **Construction:** at each new quarter, NI4 = sum of the last four `net_income_q`, dated by the latest quarter's `avail`. Up-event: NI4 > 0 and latest `net_income_q` > 0, and NI4 ≤ 0 at each of the previous 8 quarters (at least 6 observed). Down-event: NI4 < 0 after NI4 > 0 at each of the previous 8. score = +1 or −1 with decay h = 42 sessions from the event day. Incl. FIN.
- **Variants:** h = 21, 42, 84; previous-streak length 4 or 8 quarters; operating income or free cash flow in place of net income (F+1, so dated by the 10-Q); up-events only; magnitude: × xrank of |NI4| / mcap.
- **Predictions:** positive after up-events, negative after down-events (weaker: sellers act faster). Stronger for firms large enough for major indices and in the 1,001-2,000 half for screens. Doubt it if the return is no larger than for an equal earnings surprise without a crossing (compare with `eps_sue` matched events).
- **Closest known factor / old idea:** post-earnings drift; old `dx_sp500_queue` (−0.22) needed index data and a full eligibility model. This is the earnings condition alone.
- **Priority:** A. Uses exact dates, clear flow story, cheap to build.

#### FQ91 · `coverage_threshold_breach` — crossing the levels lenders watch
- **Thesis:** Interest coverage below about 1.5 and net debt above about 4.5 times EBITDA are where covenants, rating agencies and loan committees act. Equity investors follow earnings and react late to the first filing that crosses such a level.
- **Origin:** new.
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** as FQ37 and FQ38 (F+1).
- **Construction:** at each filing compute ICR (FQ37a) and L (FQ38a). Breach: ICR < 1.5 now and ≥ 1.5 at each of the previous 8 quarters, or L > 4.5 now and ≤ 4.5 at each of the previous 8 (at least 6 observed). Cure: the reverse crossing after 4 or more quarters in breach. score = −1 for a breach, +0.5 for a cure, decay h = 63 sessions. Ex-FIN.
- **Variants:** thresholds 1.0 / 1.5 / 2.0 for coverage and 4.0 / 4.5 / 6.0 for leverage; coverage only; h = 21, 63, 126; breach only.
- **Predictions:** negative after breaches; stronger in 2015-2016, 2020, 2022-2023 and in ranks 1,001-2,000. Doubt it if the effect is the same for an equal fall in coverage that does not cross a threshold.
- **Closest known factor / old idea:** distress; old `dx_credit_to_equity` (0.65) used credit-market moves. This is a statement-level trigger.
- **Priority:** B.

#### FQ92 · `quality_index_adds` — predicted changes in quality-index membership
- **Thesis:** Quality index funds grew large after 2013 and select on three statement ratios (return on equity, debt to equity, earnings variability), rebalancing twice a year. A firm whose ratios moved it into the selection set since the last review will be bought on a known date; one that fell out will be sold.
- **Origin:** new. The index rules (three variables, semi-annual reviews at the end of May and November) are from memory and must be checked against the index provider's method document.
- **Type · horizon:** event-driven · 1-4 weeks
- **Inputs:** `net_income_ttm`, `equity`, debt items, `eps_q` history, `mcap` (F+1); the review calendar.
- **Construction:** within the largest 600 firms by mcap: Qz = mean of z-scores (winsorised at ±3) of NI / equity, −DEBT / equity, and −std of year-on-year growth of trailing-year EPS over the last 5 years (split-adjusted). At each session rank Qz; "in" = top 125. Review dates T = last business day of May and November. For sessions in [T − 30, T]: score = +1 if in now and not in at the previous review date, −1 if the reverse, 0 otherwise. After T: 0.
- **Variants:** window 15, 30, 45 sessions; top 100 / 125 / 150; continuous: change in Qz rank since the previous review; a reversal leg (opposite sign in [T + 1, T + 10]).
- **Predictions:** positive before the review, growing after 2014 with assets in such funds. Zero in 2012-2013. Doubt it if there is no difference between pre- and post-2014.
- **Closest known factor / old idea:** index-event ideas; quality. Cross-checks with the dividends-and-index cluster would help.
- **Priority:** C. Depends on index details we cannot verify from our data.

#### FQ93 · `ep_rank_reset` — cheaper after the release than before it
- **Thesis:** After an earnings release, both earnings and price have moved. If earnings rose more than the price did, the stock is cheaper on trailing earnings than it was two days earlier. Value-driven buyers adjust over the following weeks, so the change in the earnings-yield rank across the release predicts drift.
- **Origin:** new.
- **Type · horizon:** drift · 1-2 months
- **Inputs:** `eps_q` (REL), `earnings_ann`, close prices and split factors from the price card.
- **Construction:** t0 = the session a release becomes usable. EPS4_new = sum of the last four `eps_q` including the new one; EPS4_old = the previous four; both put on the current share basis with split factors. EP_pre = EPS4_old / close[t0 − 2]; EP_post = EPS4_new / close[t0]. Δ = irank(EP_post) − irank(EP_pre), each rank taken on its own day with every other firm's latest trailing EPS over that day's close. From session t0 + 1: score = Δ with decay h = 21. Incl. FIN.
- **Variants:** h = 10, 21, 42; xrank; only Δ > 0 (long side); net income over mcap instead of EPS (avoids split handling).
- **Predictions:** positive. Stronger for firms with positive earnings on both dates and for cheap stocks (where value buyers look). Doubt it if nothing remains after `eps_sue` and the announcement return are controlled: then it is ordinary drift.
- **Closest known factor / old idea:** post-earnings drift; old `sue_rev` (0.63). Earnings-surprise ideas proper belong to FU-C; this is a valuation-level reading.
- **Priority:** C.

#### FQ94 · `annual_note_fresh` — the first weeks after the 10-K reveals the notes
- **Thesis:** Several level signals here use items published only in the 10-K's notes (tax paid and current tax, valuation allowances, uncertain tax positions, the debt maturity table). The release weeks earlier did not contain them, and few investors read the notes on the day. If the information is absorbed slowly, these signals should earn most in the weeks after the 10-K.
- **Origin:** new (the old `dx_cfo_surprise_10q`, 0.97, showed that statement items arriving after the release matter).
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** those of FQ43, FQ67, FQ72, FQ73, FQ74 (annual, F+1 after the 10-K); `filings.parquet` for the 10-K date.
- **Construction:** C = mean of irank of: tax-backed earnings (FQ67a), unrecognised tax shield (FQ72a, missing → skip), loss-firm allowance signal (FQ73a), debt maturity (FQ43b), uncertain-tax reserve (FQ74a); at least 2 present. a = sessions since the latest 10-K's `avail`. score = C if a ≤ 40, else 0.
- **Variants:** window 20, 40, 80 sessions; the complement (C only if a > 80) as a control; each component separately in the window; C minus its value from the previous 10-K (the news; list for FU-C).
- **Predictions:** positive, and larger per day in the window than in the complement. Doubt slow absorption if the complement is as strong as the window.
- **Closest known factor / old idea:** old `dx_cfo_surprise_10q`. Here the test is on annual note levels.
- **Priority:** B.

---

## Conditioners

Variables that may not predict returns alone but should change how strongly other signals work. No sign prediction. All are point in time by the shared rules.

#### FQC1 · `info_age` — how old the statements are
- **Thesis:** The same level is fresher for a firm that filed last week than for one that filed ten weeks ago, and fiscal calendars differ. Slow signals may still earn more when fresh; stale ones may already be priced.
- **Origin:** new.
- **Inputs:** `avail` and period end of the latest 10-Q/10-K per company; `filings.parquet`.
- **Construction:** a1 = sessions since the latest filing became available (`age` of the laid value). a2 = calendar days from the period end to today. Both capped at 250.
- **Variants:** a1; a2; a1 for the latest 10-K only (for annual-note signals); indicator a1 ≤ 20.
- **Strengthens / weakens:** all level signals in this file (expected stronger when a1 is small); post-earnings drift and 10-Q arrival signals of FU-C; weakens nothing by itself but identifies stale inputs.

#### FQC2 · `loss_maker_regime` — profitable or not
- **Thesis:** Ratios with earnings in them mean different things for loss-makers, and investors value loss-makers on sales, cash and optionality. Most fundamental signals should be fitted separately on the two groups.
- **Origin:** new (loss firms: Hayn 1995, from memory).
- **Inputs:** `net_income_q` (REL), `op_income_ttm`, `cfo_ttm` (F+1).
- **Construction:** state = 0 if the four-quarter sum of `net_income_q` > 0 and OI > 0; 1 if net income ≤ 0 but `cfo_ttm` > 0; 2 if both ≤ 0.
- **Variants:** binary on net income; share of loss quarters (FQ26) as a continuous version.
- **Strengthens / weakens:** value signals (earnings-based work only in state 0; asset-floor and sales-based in states 1-2); earnings-surprise drift (weaker for loss firms, where earnings are less informative); momentum (stronger among loss-makers).

#### FQC3 · `intangible_intensity` — how much of the firm is hard to value
- **Thesis:** Firms whose value rests on research and organisation are harder to value from statements, so news is absorbed more slowly and sentiment matters more.
- **Origin:** adapted from the hard-to-value literature (Kumar 2009; Baker and Wurgler 2006, from memory).
- **Inputs:** `rnd_ttm`, `revenue_ttm`, `rnd_q`, `sga_q`, `assets` (F+1).
- **Construction:** I1 = nz(`rnd_ttm`) / `revenue_ttm`, capped at 1. I2 = (RDC + OGC) / (A + RDC + OGC).
- **Variants:** I1; I2; cross-sectional rank; a three-way split (none, moderate, high).
- **Strengthens / weakens:** momentum, drift and news signals (stronger where intensity is high); statement-based value (weaker for book-based, less so for FQ46); reversal (weaker if moves are informational).

#### FQC4 · `fundamental_uncertainty` — volatile earnings
- **Thesis:** When past earnings have been erratic, a given surprise carries less information and beliefs are more dispersed.
- **Origin:** new as a conditioner; measure from FQ24.
- **Inputs:** as FQ24.
- **Construction:** std of seasonally differenced `net_income_q` / A_avg over 12 quarters, cross-sectional rank.
- **Variants:** cash-flow version; 20 quarters; margin volatility (FQ23).
- **Strengthens / weakens:** earnings-surprise drift (the standardised surprise already divides by volatility; test whether more remains); short-term reversal (stronger where uncertainty is high and moves overshoot); quality signals (stronger in the uncertain half).

#### FQC5 · `distress_level` — close to failure or not
- **Thesis:** Near failure, equity behaves like an option: bad news is amplified, momentum is stronger, and forced selling is more likely.
- **Origin:** Avramov, Chordia, Jostova, Philipov (2007), "Momentum and credit rating" (from memory), with statement-based distress in place of ratings.
- **Inputs:** as FQ35, FQ37.
- **Construction:** cross-sectional rank of the O-score (FQ35a); alternatively the indicator ICR < 1.5.
- **Variants:** O-score; market-scaled version (FQ36a); junk-flag count (FQ35c).
- **Strengthens / weakens:** momentum and drift (stronger among distressed firms); reversal after sharp falls (weaker: falls are informative); credit-market signals (stronger); value (cheap distressed firms are the traps).

#### FQC6 · `valuation_level` — glamour or value
- **Thesis:** Expensive stocks react more to disappointments than cheap ones react to good news, because high prices embed high expectations.
- **Origin:** Skinner and Sloan (2002), "Earnings expectations, growth expectations, and stock returns" (from memory).
- **Inputs:** as FQ46, FQ49.
- **Construction:** cross-sectional rank of the corrected value composite (FQ66), or of IBE / mcap alone.
- **Variants:** composite; book-based; EV / gross profit.
- **Strengthens / weakens:** negative earnings and guidance surprises (stronger for expensive stocks); positive surprises (stronger for cheap ones); quality signals (FQ87 logic: quality matters most among expensive firms).

#### FQC7 · `equity_duration` — sensitivity to discount rates
- **Thesis:** Long-duration stocks move more with interest rates and risk appetite. Signals that are really rate bets can be separated from stock-specific ones.
- **Origin:** Dechow, Sloan, Soliman (2004) (checked).
- **Inputs:** as FQ62.
- **Construction:** DUR from FQ62, cross-sectional rank.
- **Variants:** T = 10 or 15; the simple proxy −(owner earnings yield).
- **Strengthens / weakens:** macro and rate-driven signals (stronger for long duration); value and quality composites (check their returns within duration terciles to see what is left).

#### FQC8 · `operating_rigidity` — operating leverage and inflexibility
- **Thesis:** Profits of rigid, high-fixed-cost firms respond more to a given change in demand, so any signal about sales matters more for them.
- **Origin:** Novy-Marx (2011); Gu, Hackbarth, Johnson (2018) (checked).
- **Inputs:** as FQ78, FQ79.
- **Construction:** mean of xrank of the fixed-cost share (FQ78b) and of inflexibility (FQ79a).
- **Variants:** each alone; the elasticity (FQ78c).
- **Strengthens / weakens:** revenue surprises and revenue nowcasts (stronger); macro-demand and customer-link signals (stronger); margin signals of FU-C.

#### FQC9 · `financial_constraint` — needs outside money or not
- **Thesis:** A constrained firm's value depends on market access. Issuance, buybacks, rate moves and credit conditions mean different things for constrained and unconstrained firms.
- **Origin:** Whited and Wu (2006); Hadlock and Pierce (2010) (from memory).
- **Inputs:** as FQ44; cash and burn from FQ59.
- **Construction:** WW index without the size term (FQ44b), cross-sectional rank. Alternative: months of cash = CASHX / max(−FCF / 12, small) for FCF < 0, capped at 60; 60 for FCF ≥ 0.
- **Variants:** WW; size-age index; months of cash.
- **Strengthens / weakens:** issuance and offering signals of FU-S (more negative when constrained); buyback signals (more credible when unconstrained); monetary-policy and credit signals (stronger when constrained).

#### FQC10 · `peer_uniqueness` — no close comparables
- **Thesis:** A firm far from every other firm in fundamental space has no good peer multiple and no informative peer returns. Relative-value and peer lead-lag signals should work less for it; firm-specific news should matter more.
- **Origin:** new (comparability: De Franco, Kothari, Verdi 2011, from memory).
- **Inputs:** as FQ83.
- **Construction:** mean Euclidean distance to the 20 nearest neighbours in the FQ83 feature space, monthly, cross-sectional rank.
- **Variants:** distance to the 5th or 20th neighbour; distance to the SIC-industry centroid.
- **Strengthens / weakens:** peer-relative value (FQ83) and all peer lead-lag and pairs signals (weaker when unique); own-news drift (stronger).

#### FQC11 · `fiscal_calendar` — off-cycle reporters and fourth quarters
- **Thesis:** Firms whose fiscal year does not end in December report when attention is elsewhere. Fourth-quarter filings come later and carry audited, more detailed numbers.
- **Origin:** new as a conditioner (attention: Hirshleifer, Lim, Teoh 2009, from memory).
- **Inputs:** period-end dates; `filings.parquet` form type.
- **Construction:** c1 = 1 if the fiscal year end is not December. c2 = 1 if the latest available period is a fiscal fourth quarter (from a 10-K). c3 = number of universe firms whose release was usable on the same session.
- **Variants:** each; c3 scaled by its yearly mean.
- **Strengthens / weakens:** earnings and filing drift (stronger for off-cycle reporters and on crowded days); annual-note signals (FQ94) only when c2 = 1.

#### FQC12 · `statement_coverage` — how much of the statements we can see
- **Thesis:** A signal built from many fallbacks and missing items is noisier. A count of the core items actually tagged tells a model how much to trust a firm's fundamental scores.
- **Origin:** new.
- **Inputs:** presence of 20 core items at the latest period (`revenue`, `cogs`, `gross_profit`, `op_income`, `sga`, `rnd`, `cfo`, `capex`, `current_assets`, `current_liabilities`, `lt_debt`, `inventory`, `receivables`, `ppe`, `payables`, `dna`, `sbc`, `interest_expense`, `tax_expense`, `goodwill`).
- **Construction:** share of the 20 items present. Not a signal: missing is not zero, and the count must not be used with a sign.
- **Variants:** count restricted to the items a given composite uses.
- **Strengthens / weakens:** every composite here (weight by coverage). Reporting-quality readings of tagging belong to FU-S.

#### FQC13 · `quality_for_reversal` — who is falling
- **Thesis:** When a high-quality, soundly financed stock falls sharply with no news, the cause is more likely liquidity than information, and it rebounds. For a low-quality stock the fall is more likely deserved.
- **Origin:** new.
- **Inputs:** as FQ89, FQ35.
- **Construction:** cross-sectional rank of the believable-earnings composite (FQ89), or its mean with the rank of −O-score.
- **Variants:** composite; safety only; with the asset floor (FQC18).
- **Strengthens / weakens:** short-term reversal and intraday reversal (stronger for high quality); momentum (stronger for low quality).

#### FQC14 · `price_of_quality_and_value_spread` — market-wide states
- **Thesis:** Quality and value pay more when the market charges little for them. The cross-sectional slope of valuation on quality, and the valuation gap between cheap and expensive stocks, are time-series states for timing these families.
- **Origin:** Asness, Frazzini, Pedersen (2019) for the price of quality; Cohen, Polk, Vuolteenaho (2003) for the value spread (from memory).
- **Inputs:** as FQ53, FQ66, FQ89; `mcap`.
- **Construction:** monthly: s1 = slope of ln(mcap / IBE) on the rank of FQ89 across the universe, with industry dummies. s2 = difference in median ln(EV / gross profit) between the top and bottom fifth of FQ66 within industry. Each as a z-score against its own trailing 5 years (available history only).
- **Variants:** 3- or 5-year normalisation; by size half.
- **Strengthens / weakens:** all quality signals (stronger after s1 is low); all value signals (stronger after s2 is wide). One number per date, so few independent observations: use with caution.

#### FQC15 · `profitability_disagreement` — measures that do not agree
- **Thesis:** When gross, cash and net profitability rank a firm very differently, its true earning power is uncertain, and so is any signal built on one of them.
- **Origin:** new.
- **Inputs:** `gross_profit_ttm`, `cfo_ttm`, `net_income_ttm`, `op_income_ttm`, `assets` (F+1).
- **Construction:** std across the four iranks of GP / A, OI / A, CFO / A, NI / A.
- **Variants:** range instead of std; three measures.
- **Strengthens / weakens:** single-measure profitability signals (weaker when disagreement is high); composites (FQ89) and accrual signals (stronger there).

#### FQC16 · `sector_accounting_regime` — which statements apply
- **Thesis:** Banks, insurers, utilities and biotech have statements of a different nature. A model should know which regime a firm is in before reading its ratios.
- **Origin:** new.
- **Inputs:** 2-digit SIC; presence of `current_assets`, `cogs`; `rnd_ttm`, `revenue_ttm`.
- **Construction:** categorical: bank (SIC 60-61), insurer (63-64), other financial (62, 65-67), utility (49), pre-revenue research firm (`revenue_ttm` < 2 × `rnd_ttm`), other.
- **Variants:** finer splits for energy and real-asset firms.
- **Strengthens / weakens:** selects which of FQ1-FQ94 apply (FQ22 and FQ65 for financials, FQ16 and FQ59 for research firms).

#### FQC17 · `revenue_visibility` — sales known in advance
- **Thesis:** Where much of next year's revenue is already under contract, earnings surprise less and prices react less to each report; where little is, reports matter more.
- **Origin:** new.
- **Inputs:** as FQ31, FQ30.
- **Construction:** DRT / `revenue_ttm` (0 for firms that never tag deferred revenue), averaged with the rank of revenue predictability (FQ30).
- **Variants:** with `rpo` from 2019; predictability alone.
- **Strengthens / weakens:** revenue-surprise and earnings-drift signals (weaker when visibility is high); deferred-revenue and billings signals of FU-C (only meaningful when it is high).

#### FQC18 · `asset_floor` — downside backed by assets
- **Thesis:** A stock with net cash or liquidation value near its price has a floor. Sell-offs toward the floor should revert more, and bad news should move it less.
- **Origin:** new.
- **Inputs:** as FQ59.
- **Construction:** max(LIQV / mcap, 0) capped at 1 (FQ59a without the burn charge), and net cash / mcap.
- **Variants:** with the burn charge; net cash only.
- **Strengthens / weakens:** short-term and medium-term reversal after falls (stronger near the floor); negative-news drift (weaker); takeover and activism signals (stronger).

---

## Cross-source ideas

Ideas that need a source outside the fundamentals card. Not developed here.

1. **Duration × rates.** Long-duration stocks (FQ62) against changes in the 10-year yield and term premium: a timed long-short on duration. Needs macro and rates.
2. **Leverage and maturity × credit spreads.** The near-debt gap (FQ42) and low coverage (FQ37) interacted with high-yield spread changes. Extends old `dx_credit_to_equity` (0.65) with better statement inputs. Needs macro.
3. **Quality × market stress.** Quality composites (FQ88, FQ89) scaled up when volatility indices or credit spreads rise (flight to quality), down in junk rallies. Needs macro and volatility data.
4. **Profit-threshold crossing × index data.** FQ90 restricted to firms that also meet size and float rules for index entry, with actual index membership. Needs the dividends-and-index source.
5. **Value × insider buying.** Corrected-value longs (FQ66) confirmed by insider purchases; cheap firms with insider selling as traps. Needs insider trades.
6. **Value × short interest.** Cheap and lightly shorted against expensive and heavily shorted. Needs short interest.
7. **Believable earnings × consensus surprise.** The same analyst surprise should drift more when earnings are cash- and tax-backed (FQ89 high). Needs the earnings calendar and estimates.
8. **Model-forecast earnings against analyst consensus.** The gap between FQ61's forecast and the consensus forecasts analyst error (So 2013, from memory). Needs estimates.
9. **Quality crowding.** FQ88 or FQ92 names by the share held by funds, from 13F: quality that is under-owned against quality that is crowded. Needs institutional ownership.
10. **Fundamental peers for price signals.** The FQ83 neighbour sets as a peer graph for lead-lag and peer-reversal signals, next to the old `rx_fund_*` graphs. Needs the peer and price clusters.
11. **Tax notes × filing text.** FQ73 and FQ74 with the wording of the tax note (reasons for an allowance, audits in progress). Needs filing text.
12. **Operating rigidity × macro demand.** FQC8 as the exposure to industrial-production or sector-ETF surprises. Needs macro and ETFs.
13. **Distress × option skew or borrow cost.** Whether the distress short leg (FQ35, FQ36) survives borrow costs. Needs options or securities-lending data, which we may not have.

## For another fundamentals agent

Ideas that came up and belong to FU-C (changes) or FU-S (structure and actions).

- **FU-C:** Beneish M-score and the Dechow et al. misstatement F-score (mostly built from changes in receivables, margins, asset quality, accruals).
- **FU-C:** the change in the valuation-allowance ratio and in uncertain-tax reserves at the 10-K (the "news" version of FQ72-FQ74 and FQ94).
- **FU-C:** change in interest coverage and in net debt / EBITDA as continuous signals (FQ91 is only the threshold event).
- **FU-C:** change in the tax-backed ratio (FQ67) year on year; cash tax rate swings.
- **FU-C:** capex against depreciation as an investment signal (the flow side of FQ77), and the step in assets and leverage at ASC 842 adoption as a possible artefact in any 2019 change.
- **FU-C:** billings growth (revenue plus change in deferred revenue), the growth side of FQ64.
- **FU-C:** the change in the four-quarter earnings yield at the release, without the price leg of FQ93.
- **FU-S:** implied interest rate (interest expense over debt) and refinancing risk; cash runway of loss-makers (months of cash, FQC9) as an offering predictor.
- **FU-S:** net payout changes, dividend cuts and initiations (FQ58 is only the level).
- **FU-S:** the share of items tagged and changes in tagging as reporting behaviour (FQC12 is only a reliability weight).
- **FU-S:** goodwill per dollar of acquisitions paid and later impairments (the event side of FQ76); life-cycle transitions (a firm moving between the FQ81 states).

## Open questions and data we lack

**Unclear on the data card**
- **Is `mcap` usable at 15:30?** The card says market cap is "shares × that day's close". Every ratio to price here assumes the previous close is used at 15:30. If the panel value at session t uses close t, value signals would see 30 minutes ahead.
- **Does `lt_debt` include the current portion?** If it does for some tags, DEBT = `lt_debt` + `debt_current` double-counts. The fallback tags for `debt_current` "mix close concepts". A per-tag note would settle it.
- **Does `sga` include R&D** when a firm reports them combined, and is `sga` filled when a firm tags selling and general costs separately? FQ1, FQ2, FQ18 and the organisation-capital stock depend on it.
- **Do all extended flow items have both `_q` and `_ttm` rows?** The coverage table implies yes; the recursions for RDC and OGC need `rnd_q` and `sga_q`, and FQ15 needs `restructuring_q`.
- **`ppe` coverage falls from 88% to 80% in 2023** and `shares_wavg` rises from 82% to 91%. If a tag changed, PP&E-based signals (FQ6, FQ59, FQ77) may break at the end of the sample.
- **`equity` and `net_income` fall back to values including minorities.** For firms with large minority interests, ratios to market cap mix bases. A flag for which tag won would help.
- **Is `asset_impairment` inclusive of `goodwill_impairment`** for some tags? FQ14 may double-count.
- **Coverage of `mcap` on the top 2,000** is not yet measured; every value thesis depends on it.

**Items that would add theses**
- Retained earnings (retained-earnings-to-market, full Altman Z, accumulated deficit of loss firms).
- Total investing and financing cash flows (proper life-cycle classification, FQ81).
- Gross PP&E and accumulated depreciation (true capital age, FQ77).
- Amortisation of intangibles separate from depreciation (cash earnings of acquirers).
- Interest income and non-operating income lines (cleaner operating profit, FQ21).
- Operating lease cost or rent expense (lease-adjusted margins before 2019).
- Preferred stock and minority interest on the balance sheet (cleaner enterprise value).
- Short-term borrowings separate from the current portion of long-term debt.
- Advertising expense; capitalised software; employee counts before 2020.
- Segment tables for ranks 1,001-2,000 (peer sets by segment mix).
- First listing date or founding year (firm age for the constraint index).
- The index provider's exact quality-index rules and review dates (FQ92).

## Second pass: what was merged or removed

**Merged into a kept thesis as a variant (15):** tangible book-to-price (FQ46c); Altman Z without retained earnings (FQ35b); junk-flag count (FQ35c); cash interest coverage (FQ37c); zombie flag (FQ37d); lease-adjusted leverage (FQ38b); net cash to market cap (FQ59b); net-current-asset value (FQ59c); margin-normalised value (FQ55c); peak earnings yield (FQ55d); receivable days against peers and inventory days against peers (both FQ32c); quality net of profitability (FQ88f); k-means peer clusters (FQ83e); non-operating income share (FQ21c).

**Removed (22):**

| Idea | Reason |
|---|---|
| Plain book-to-price | Known factor, negative in old tests; kept only as a benchmark variant of FQ46 |
| Plain earnings yield | Known factor; nothing added |
| Plain sales-to-price or sales-to-EV | Known factor; nothing added |
| Plain EBIT / EV | Exact repeat of old `ebit_ev` |
| Plain gross profit / assets | Exact repeat of old `gross_prof` |
| (CFO + R&D − SBC) / assets | Exact repeat of old `dx_sbc_adjusted_quality` |
| Plain ROE with expected growth | Repeat of old `roe` |
| Sustainable growth rate (ROE × retention) | Same as the expected-growth part of old `roe` |
| Dividend yield | Known and weak; dividends are on the price card |
| Pension deficit / market cap | Repeat of old `dx_hidden_liabilities`; funded status not available |
| Organisation capital / assets | Repeat of old `dx_org_capital` |
| SG&A intensity against peers | No defensible sign (cost or investment); covered by FQ18 |
| Retained earnings to market | No retained-earnings item |
| Full Altman Z | No retained-earnings item; lite version kept |
| Earnings before amortisation of acquired intangibles | Amortisation is not separate from depreciation |
| Advertising or brand capital | No advertising tag |
| Sales or profit per employee | No employee counts before 2020 |
| Firm-level earnings persistence (AR(1)) | Too few quarters for a stable estimate; covered by FQ24-FQ26 |
| Reverse-DCF implied growth | A monotone transform of free-cash-flow yield |
| Industry concentration (HHI) | Industry-level; removed by industry neutralisation |
| Market share within industry | A size proxy; removed by size neutralisation |
| Earnings yield plus past growth (PEG-like) | Past growth does not persist, sign unclear; growth is FU-C's |
