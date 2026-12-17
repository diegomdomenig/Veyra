# r2_lc59_linked_corr_rev__w3

Contrast: minus own 3-session residual move vs correlated peers inside its SIC2.

Family LC, catalogue idea LC59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.26** |
| Sharpe, gross, unsmoothed | 1.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.07 / 1.07 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.28 / 1.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 73% / 11% / 3% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.43 |
| IC t-stat (Newey-West, 10 lags) | 1.10 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.04 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.04 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -1.40 |
| annual return, net of 5 bps | -0.65% |
| daily turnover | 13.5% |
| cost-model cost a year | 4.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / 0.43% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 65% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.26 | 1.02 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.26 | 1.02 |
| residual Sharpe after momentum and reversal | 1.07 | 0.84 |
| Sharpe, gross, returns clipped at ±30% | 1.28 | 1.04 |
| rank IC x 100 | 0.11 | 0.10 |
| IC t-stat | 1.10 | 0.93 |
| P&L t-stat, gross, unsmoothed | 3.04 | 2.76 |
| Sharpe, gross, best-net half-life | 0.48 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | -0.10 |
| best-net half-life | 40 | 40 |
| style R² | 0.59 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.26 | **1.07** | -0.00 | 0.47 | 0.61 |
| unsmoothed (h0) | 1.26 | 1.07 | -0.00 | 0.47 | 0.61 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.26 | -0.05 | -0.10 | 0.06 | 0.16 | -0.59 | -0.35 | -0.21 | -0.30 | 0.21 | 0.31 | 0.23 | 0.12 | -0.13 | 0.59 | -0.87 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.04 | 1.26 | -6.93% | 9.55% | 75.8% |
| 2 | -1.19 | 1.18 | -2.99% | 5.71% | 45.3% |
| 5 | -0.59 | 1.10 | -1.49% | 4.05% | 32.1% |
| 10 | -0.37 | 0.94 | -0.94% | 3.06% | 24.3% |
| 20 | -0.27 | 0.70 | -0.71% | 2.27% | 18.0% |
| 40 | -0.24 | 0.48 | -0.65% | 1.70% | 13.5% |
| 60 | -0.36 | 0.24 | -1.02% | 1.46% | 11.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.05 | -0.07 | -0.12 | -0.03 | 0.04 | -0.06 | -0.10 | -0.08 | 0.06 | 0.10 | 0.06 | -0.06 | -0.09 | -0.02 | 0.00 | -0.02 | -0.11 | -0.18 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.57 | 3.21 | -4.50 | 3.21 | -4.50 | 2.07 | 1.17 |
| 2013 | 0.31 | 2.62 | -6.32 | 2.62 | -6.32 | 0.92 | -0.20 |
| 2014 | -0.08 | 0.69 | -5.70 | 0.69 | -5.70 | 0.37 | -0.72 |
| 2015 | 0.10 | 0.62 | -6.37 | 0.62 | -6.37 | -1.43 | -2.20 |
| 2016 | -0.19 | 0.69 | -6.02 | 0.69 | -6.02 | 1.90 | 0.98 |
| 2017 | 0.61 | 3.12 | -5.12 | 3.12 | -5.12 | 0.13 | -0.87 |
| 2018 | 0.13 | 2.13 | -4.52 | 2.13 | -4.52 | 0.34 | -0.48 |
| 2019 | -0.33 | -0.17 | -6.95 | -0.17 | -6.95 | -0.11 | -0.81 |
| 2020 | 0.33 | 1.83 | 0.04 | 1.83 | 0.04 | 0.58 | 0.20 |
| 2021 | -0.32 | 0.80 | -3.05 | 0.80 | -3.05 | 0.66 | -0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.26

- Top 1% of name-days: 73% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.28 (return a year 2.79% against 2.86%).
- Against the market: long side 1.40% a year (Sharpe 1.04), short side 1.46% (Sharpe 1.01; positive = its names lagged the market); long share 49%. Raw: long 9.25%, short -6.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.95% | 0.96 | 0.30 |
| mid | 36% | 1.02% | 0.98 | 0.34 |
| high | 31% | 0.89% | 0.86 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ACAD@2004-05-27 | ACAD | 0.041% | 1.4% | 1953 |
| HZNP@2011-07-28 | HZNP | 0.040% | 1.4% | 1977 |
| HA@2004-01-02 | HA | -0.040% | -1.4% | 2355 |
| FIZ@2004-01-02 | FIZZ | -0.036% | -1.3% | 1011 |
| INSM@2004-01-02 | INSM | 0.036% | 1.3% | 2040 |
| CVI@2007-10-23 | CVI | -0.035% | -1.2% | 2517 |
| WYNw@2006-07-19 | TNL | 0.034% | 1.2% | 2370 |
| LPSN@2004-01-02 | LPSN | 0.034% | 1.2% | 2328 |
| IDIX@2004-07-22 |  | 0.034% | 1.2% | 231 |
| FPRX@2013-09-18 | FPRX | -0.033% | -1.1% | 1031 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00127 | 295.4% | 0.3737% | 1.3% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00142 | 229.0% | 0.3247% | 1.1% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00120 | 188.8% | 0.2268% | 0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00129 | 171.6% | 0.2207% | 0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00149 | 130.0% | -0.1941% | -0.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00151 | 121.7% | 0.1832% | 0.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00185 | 95.1% | -0.1756% | -0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00118 | 145.0% | 0.1710% | 0.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00163 | 99.8% | 0.1623% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00121 | 130.4% | 0.1575% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.10 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **534**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
