# r2_ps56_rev_gate_ac_lag__lag1_neg_w63

The old K19 form with its own 63-session window.

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.23 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.79 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 117% / 15% / -7% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.29 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 44% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.58 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.46 |
| Sharpe, net, traded one session later | -0.60 |
| Sharpe, net of the cost model ($100M) | -1.95 |
| annual return, net of 5 bps | -1.42% |
| daily turnover | 18.2% |
| cost-model cost a year | 7.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / 0.56% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.61 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.54 | 0.20 |
| residual Sharpe after momentum and reversal | 0.23 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.64 |
| rank IC x 100 | 0.02 | 0.00 |
| IC t-stat | 0.29 | 0.04 |
| P&L t-stat, gross, unsmoothed | 1.58 | 0.66 |
| Sharpe, gross, best-net half-life | 0.35 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 | -0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.63 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.77 | **0.23** | -0.03 | 0.59 | 0.72 |
| unsmoothed (h0) | 0.54 | 0.12 | 0.01 | 0.28 | 0.30 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.27 | -0.02 | -0.08 | 0.05 | 0.14 | -0.66 | -0.30 | -0.29 | -0.29 | 0.28 | 0.34 | 0.23 | 0.23 | -0.17 | 0.63 | -0.84 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.56 | 0.54 | -14.58% | 15.36% | 121.9% |
| 2 | -3.46 | 0.77 | -9.05% | 10.81% | 85.8% |
| 5 | -2.02 | 0.76 | -5.58% | 7.44% | 59.1% |
| 10 | -1.25 | 0.76 | -3.49% | 5.36% | 42.5% |
| 20 | -0.78 | 0.63 | -2.24% | 3.80% | 30.1% |
| 40 | -0.51 | 0.45 | -1.58% | 2.72% | 21.6% |
| 60 | -0.44 | 0.35 | -1.42% | 2.29% | 18.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | -0.10 | 0.05 | -0.21 | -0.10 | 0.05 | -0.06 | -0.04 | -0.13 | -0.09 | 0.06 | -0.00 | 0.10 | -0.06 | -0.05 | 0.03 | 0.02 | -0.05 | -0.08 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.60 | 3.38 | -3.44 | 3.79 | -8.58 | 0.97 | 0.26 |
| 2013 | 0.12 | 1.90 | -6.85 | 1.22 | -13.07 | 0.82 | -0.54 |
| 2014 | -0.13 | -0.00 | -6.05 | -0.82 | -13.16 | 0.49 | -0.77 |
| 2015 | 0.06 | 0.24 | -4.68 | -0.00 | -8.80 | -1.21 | -1.93 |
| 2016 | -0.35 | -1.38 | -6.86 | -0.66 | -10.02 | 1.13 | 0.00 |
| 2017 | 0.13 | 0.89 | -5.97 | 0.67 | -10.41 | 0.36 | -0.77 |
| 2018 | 0.24 | 1.35 | -4.45 | 1.82 | -8.44 | -0.29 | -1.20 |
| 2019 | -0.38 | -0.24 | -5.69 | -0.69 | -10.92 | 1.00 | 0.08 |
| 2020 | 0.09 | 2.13 | 0.06 | 1.28 | -3.08 | 0.44 | -0.02 |
| 2021 | -0.14 | -0.16 | -3.36 | -0.31 | -6.20 | 0.37 | -0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.77

- Top 1% of name-days: 117% of the gross P&L (15% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 2.00% against 2.01%).
- Against the market: long side 1.16% a year (Sharpe 0.84), short side 0.85% (Sharpe 0.59; positive = its names lagged the market); long share 58%. Raw: long 9.03%, short -7.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.57% | 0.48 | 0.34 |
| mid | 41% | 0.81% | 0.70 | 0.33 |
| high | 31% | 0.63% | 0.58 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.067% | -3.3% | 2328 |
| BZH@2004-01-02 | BZH | 0.038% | 1.9% | 2307 |
| KRO@2004-01-02 | KRO | -0.035% | -1.7% | 1990 |
| MGNX@2013-10-10 | MGNX | 0.031% | 1.6% | 1742 |
| HOLI@2008-08-01 | HOLI | 0.031% | 1.6% | 2390 |
| MXWL@2004-01-02 | MXWL | -0.031% | -1.5% | 901 |
| GME@2004-01-02 | GME | -0.029% | -1.4% | 2285 |
| AXK@2004-01-02 | AXDX | -0.028% | -1.4% | 1302 |
| XONE@2013-02-07 |  | -0.028% | -1.4% | 1189 |
| MBI@2004-01-02 | MBI | -0.028% | -1.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00293 | 199.7% | -0.5857% | -2.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00171 | 171.6% | 0.2940% | 1.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00160 | 130.4% | 0.2089% | 1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00139 | 146.0% | 0.2035% | 1.0% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.00491 | -41.2% | 0.2025% | 1.0% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00229 | 81.1% | -0.1856% | -0.9% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00191 | 86.9% | 0.1659% | 0.8% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | 0.00230 | -71.0% | -0.1636% | -0.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00106 | 145.0% | 0.1532% | 0.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00140 | 109.7% | 0.1531% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.54

- Top 1% of name-days: 63% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.06% against 1.03%).
- Against the market: long side 0.58% a year (Sharpe 0.57), short side 0.45% (Sharpe 0.41; positive = its names lagged the market); long share 56%. Raw: long 8.46%, short -7.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.35% | 0.36 | 0.34 |
| mid | 37% | 0.38% | 0.40 | 0.33 |
| high | 29% | 0.30% | 0.36 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.049% | -4.7% | 2285 |
| OSTK@2004-01-02 | OSTK | -0.039% | -3.8% | 2180 |
| ZAGG@2009-11-10 | ZAGG | 0.032% | 3.1% | 1087 |
| MXWL@2004-01-02 | MXWL | -0.029% | -2.8% | 901 |
| AEIS@2004-01-02 | AEIS | 0.028% | 2.7% | 2517 |
| DDS@2004-01-02 | DDS | 0.027% | 2.6% | 2517 |
| BBBY@2004-01-02 | BBBY | 0.026% | 2.5% | 2496 |
| ERF@2004-01-02 | ERF | -0.026% | -2.5% | 1886 |
| AXK@2004-01-02 | AXDX | -0.026% | -2.5% | 1302 |
| AG@2010-12-15 | AG | 0.026% | 2.5% | 2245 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00120 | 171.6% | 0.2054% | 2.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00095 | 199.7% | -0.1907% | -1.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00086 | 193.5% | 0.1658% | 1.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00115 | 130.4% | 0.1503% | 1.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00108 | 130.0% | -0.1410% | -1.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00129 | 103.9% | -0.1345% | -1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00090 | 145.0% | 0.1311% | 1.3% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00117 | 106.0% | -0.1244% | -1.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00087 | 121.7% | 0.1056% | 1.0% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00146 | 71.9% | -0.1047% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.05 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **65,991**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
