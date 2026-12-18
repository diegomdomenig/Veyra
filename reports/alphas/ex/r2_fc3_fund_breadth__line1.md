# r2_fc3_fund_breadth__line1

Diagnostic: signal 1 alone as a magnitude (revenue growth G4), state from t_Q.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.13 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.44 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -102% / 13% / -0% |
| rank IC (1 session ahead), mean | 0.0074 |
| IC information ratio, annualised | 1.65 |
| IC t-stat (Newey-West, 10 lags) | 4.98 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0072 / 4.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.24 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.16 |
| annual return, net of 5 bps | 0.50% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / 0.58% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.22 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.41 | 0.22 |
| residual Sharpe after momentum and reversal | 0.13 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.22 |
| rank IC x 100 | 0.74 | 0.67 |
| IC t-stat | 4.98 | 4.05 |
| P&L t-stat, gross, unsmoothed | 1.24 | 0.69 |
| Sharpe, gross, best-net half-life | 0.41 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.04 |
| best-net half-life | 0 | 0 |
| style R² | 0.77 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.41 | **0.13** | 0.50 | 0.04 | 0.58 |
| unsmoothed (h0) | 0.41 | 0.13 | 0.50 | 0.04 | 0.58 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.14 | 0.24 | 0.03 | -0.03 | 0.13 | 0.69 | -0.07 | 0.48 | 0.07 | -0.43 | -0.41 | -0.33 | -0.32 | 0.59 | 0.77 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.17 | 0.41 | 0.50% | 0.47% | 3.7% |
| 2 | 0.15 | 0.37 | 0.46% | 0.39% | 3.1% |
| 5 | 0.15 | 0.35 | 0.44% | 0.36% | 2.9% |
| 10 | 0.15 | 0.35 | 0.47% | 0.34% | 2.7% |
| 20 | 0.16 | 0.35 | 0.49% | 0.32% | 2.6% |
| 40 | 0.15 | 0.33 | 0.47% | 0.31% | 2.4% |
| 60 | 0.13 | 0.31 | 0.39% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.74 | 0.73 | 0.73 | 0.72 | 0.71 | 0.70 | 0.70 | 0.70 | 0.68 | 0.67 | 0.67 | 0.66 | 0.66 | 0.65 | 0.64 | 0.64 | 0.65 | 0.65 | 0.65 | 0.65 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 0.57 | 0.17 | 0.57 | 0.17 | 0.57 | 0.17 |
| 2013 | 0.39 | 0.40 | -0.04 | 0.40 | -0.04 | 0.40 | -0.04 |
| 2014 | 0.47 | 1.02 | 0.58 | 1.02 | 0.58 | 1.02 | 0.58 |
| 2015 | 1.62 | 1.58 | 1.34 | 1.58 | 1.34 | 1.58 | 1.34 |
| 2016 | -0.41 | -2.20 | -2.42 | -2.20 | -2.42 | -2.20 | -2.42 |
| 2017 | 1.85 | 3.08 | 2.79 | 3.08 | 2.79 | 3.08 | 2.79 |
| 2018 | 0.75 | 0.41 | 0.08 | 0.41 | 0.08 | 0.41 | 0.08 |
| 2019 | 0.59 | -0.06 | -0.34 | -0.06 | -0.34 | -0.06 | -0.34 |
| 2020 | 1.12 | 0.53 | 0.38 | 0.53 | 0.38 | 0.53 | 0.38 |
| 2021 | 0.64 | 0.16 | -0.09 | 0.16 | -0.09 | 0.16 | -0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.41

- Top 1% of name-days: -102% of the gross P&L (13% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 1.28% against 1.22%).
- Against the market: long side 0.62% a year (Sharpe 0.31), short side 0.58% (Sharpe 0.38; positive = its names lagged the market); long share 52%. Raw: long 8.49%, short -7.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -9% | -0.11% | -0.09 | 0.34 |
| mid | 80% | 0.98% | 0.76 | 0.34 |
| high | 28% | 0.35% | 0.25 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.113% | -9.3% | 2285 |
| ACAD@2004-05-27 | ACAD | -0.045% | -3.7% | 2245 |
| SGEN@2004-01-02 | SGEN | 0.042% | 3.4% | 2517 |
| DXCM@2005-04-14 | DXCM | 0.042% | 3.4% | 2517 |
| WLL@2004-01-02 | WLL | 0.040% | 3.3% | 1985 |
| TSLA@2010-06-29 | TSLA | 0.039% | 3.2% | 2517 |
| BCRX@2004-01-02 | BCRX | -0.037% | -3.0% | 987 |
| ARNA@2004-01-02 | ARNA | -0.037% | -3.0% | 1614 |
| CVNA@2017-04-28 | CVNA | 0.035% | 2.8% | 903 |
| ZONA@2004-01-02 | RPRX | 0.034% | 2.8% | 674 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00120 | 230.9% | 0.2781% | 2.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00193 | 134.8% | -0.2597% | -2.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00232 | 103.9% | -0.2415% | -2.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00139 | 172.2% | 0.2398% | 2.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00201 | -92.8% | 0.1861% | 1.5% | yes |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00187 | 98.0% | 0.1828% | 1.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00192 | 92.7% | -0.1778% | -1.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00258 | 68.6% | -0.1769% | -1.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00155 | 112.2% | -0.1739% | -1.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00103 | 168.1% | -0.1727% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.65 | 0.76 | 0.85 |

## Trials

Trials in this window, every evaluation counted: **21,464**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
