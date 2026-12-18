# r2_fl28_rare_item_reaction_drift__level_x502

FL28 rarity level: u - 0.5 summed over non-earnings 8-Ks (no reaction), u the rank of the filing's item surprisal for the firm among the prior 231 sessions' filings; bare 5.02 filings left out; held sessions t0+1 .. t0+10.

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.95 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.92 / 0.92 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.96 / 0.96 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 113% / 20% / 4% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.20 |
| IC t-stat (Newey-West, 10 lags) | -0.67 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 80% |
| event IC (scored names only), mean / t-stat | 0.0035 / 3.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.00 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.44 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.02% / 0.68% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 1.10 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.95 | 1.10 |
| residual Sharpe after momentum and reversal | 0.92 | 1.13 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 1.10 |
| rank IC x 100 | -0.06 | -0.02 |
| IC t-stat | -0.67 | -0.25 |
| P&L t-stat, gross, unsmoothed | 3.00 | 3.49 |
| Sharpe, gross, best-net half-life | 0.54 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | -0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.95 | **0.92** | 0.00 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.95 | 0.92 | 0.00 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.12 | -0.11 | 0.07 | 0.01 | -0.14 | 0.11 | 0.07 | 0.12 | 0.08 | -0.09 | -0.09 | 0.04 | -0.11 | 0.01 | 0.08 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.44 | 0.95 | -2.05% | 3.15% | 25.0% |
| 2 | -1.24 | 0.63 | -1.68% | 2.28% | 18.1% |
| 5 | -1.19 | 0.36 | -1.52% | 1.74% | 13.8% |
| 10 | -0.96 | 0.26 | -1.18% | 1.25% | 9.9% |
| 20 | -0.65 | 0.26 | -0.78% | 0.84% | 6.7% |
| 40 | -0.28 | 0.40 | -0.34% | 0.57% | 4.5% |
| 60 | -0.05 | 0.54 | -0.06% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.04 | -0.13 | -0.15 | -0.16 | -0.13 | -0.12 | -0.10 | -0.09 | -0.07 | -0.03 | -0.03 | 0.01 | -0.00 | 0.01 | 0.02 | 0.06 | 0.03 | -0.05 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.25 | -0.53 | -3.48 | -0.53 | -3.48 | -0.52 | -1.22 |
| 2013 | 0.06 | 1.74 | -1.15 | 1.74 | -1.15 | 0.16 | -0.57 |
| 2014 | 0.51 | 2.15 | -1.16 | 2.15 | -1.16 | 0.19 | -0.48 |
| 2015 | -0.30 | 0.94 | -1.63 | 0.94 | -1.63 | 2.22 | 1.70 |
| 2016 | -0.05 | 1.43 | -1.02 | 1.43 | -1.02 | 0.97 | 0.39 |
| 2017 | -0.38 | 0.64 | -2.00 | 0.64 | -2.00 | -1.43 | -2.12 |
| 2018 | 0.08 | 0.43 | -1.80 | 0.43 | -1.80 | 1.64 | 1.05 |
| 2019 | -0.10 | 0.83 | -1.59 | 0.83 | -1.59 | -0.97 | -1.56 |
| 2020 | -0.37 | 0.55 | -1.16 | 0.55 | -1.16 | 1.17 | 0.66 |
| 2021 | 0.17 | 1.75 | -0.31 | 1.75 | -0.31 | 0.82 | 0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.95

- Top 1% of name-days: 113% of the gross P&L (20% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 1.30% against 1.35%).
- Against the market: long side 0.61% a year (Sharpe 0.48), short side 0.82% (Sharpe 0.71; positive = its names lagged the market); long share 42%. Raw: long 8.41%, short -7.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.49% | 0.54 | 0.30 |
| mid | 1% | 0.02% | 0.02 | 0.32 |
| high | 62% | 0.84% | 1.01 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.117% | 8.7% | 2285 |
| SM@2004-01-02 | SM | -0.078% | -5.8% | 2307 |
| PBYI@2012-10-19 | PBYI | 0.072% | 5.3% | 1951 |
| RUTH@2005-08-09 | RUTH | 0.056% | 4.2% | 756 |
| OMI@2004-01-02 | OMI | -0.052% | -3.8% | 2367 |
| PATK@2004-01-02 | PATK | -0.052% | -3.8% | 1491 |
| NAV@2004-01-02 |  | -0.051% | -3.8% | 2411 |
| AXSM@2015-11-19 | AXSM | -0.051% | -3.7% | 695 |
| WFR@2004-01-02 | SUNE | 0.048% | 3.6% | 671 |
| BLUE@2013-06-19 | BLUE | 0.048% | 3.5% | 1868 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00219 | 172.2% | 0.3765% | 2.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00146 | 230.9% | -0.3371% | -2.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00257 | 130.4% | 0.3356% | 2.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00226 | 134.8% | 0.3048% | 2.3% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00341 | 81.4% | -0.2778% | -2.1% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00261 | 103.9% | 0.2713% | 2.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00267 | 92.7% | 0.2477% | 1.8% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00271 | -81.2% | 0.2197% | 1.6% | yes |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00219 | 96.0% | -0.2101% | -1.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00230 | 87.7% | 0.2020% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | -0.28 | -0.16 |

## Trials

Trials in this window, every evaluation counted: **23,634**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
