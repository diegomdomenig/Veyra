# r2_fq88_qmj_legs__ps

PROF + SAFE: the total without the payout leg.

Family FU-Q, catalogue idea FQ88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.93 / 0.93 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.02 / 1.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -63% / 12% / 11% |
| rank IC (1 session ahead), mean | 0.0076 |
| IC information ratio, annualised | 2.48 |
| IC t-stat (Newey-West, 10 lags) | 6.89 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0076 / 6.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.23 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.56 |
| Sharpe, net, traded one session later | 0.48 |
| Sharpe, net of the cost model ($100M) | 0.22 |
| annual return, net of 5 bps | 1.11% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.20% / 0.52% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.66.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.14 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.88 | 0.14 |
| residual Sharpe after momentum and reversal | 0.93 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 1.02 | 0.26 |
| rank IC x 100 | 0.76 | 1.01 |
| IC t-stat | 6.89 | 5.35 |
| P&L t-stat, gross, unsmoothed | 2.23 | 0.38 |
| Sharpe, gross, best-net half-life | 0.88 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 | -0.00 |
| best-net half-life | 0 | 0 |
| style R² | 0.43 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.88 | **0.93** | 0.07 | -0.07 | 0.05 |
| unsmoothed (h0) | 0.88 | 0.93 | 0.07 | -0.07 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.20 | -0.21 | -0.26 | 0.06 | 0.09 | -0.30 | 0.12 | 0.13 | 0.11 | 0.18 | -0.04 | -0.16 | 0.33 | -0.32 | -0.02 | 0.43 | 0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.56 | 0.88 | 1.11% | 0.37% | 3.0% |
| 2 | 0.50 | 0.78 | 0.99% | 0.31% | 2.4% |
| 5 | 0.45 | 0.72 | 0.90% | 0.29% | 2.3% |
| 10 | 0.42 | 0.69 | 0.84% | 0.28% | 2.2% |
| 20 | 0.41 | 0.67 | 0.82% | 0.27% | 2.1% |
| 40 | 0.42 | 0.68 | 0.83% | 0.26% | 2.1% |
| 60 | 0.43 | 0.69 | 0.85% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.76 | 0.73 | 0.70 | 0.69 | 0.68 | 0.68 | 0.68 | 0.67 | 0.66 | 0.65 | 0.64 | 0.63 | 0.63 | 0.63 | 0.63 | 0.63 | 0.63 | 0.63 | 0.62 | 0.62 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | -1.24 | -1.60 | -1.24 | -1.60 | -1.24 | -1.60 |
| 2013 | 0.03 | -1.34 | -1.74 | -1.34 | -1.74 | -1.34 | -1.74 |
| 2014 | 0.95 | 0.99 | 0.62 | 0.99 | 0.62 | 0.99 | 0.62 |
| 2015 | 0.97 | 2.00 | 1.66 | 2.00 | 1.66 | 2.00 | 1.66 |
| 2016 | 0.69 | 1.98 | 1.64 | 1.98 | 1.64 | 1.98 | 1.64 |
| 2017 | 0.88 | 0.45 | 0.06 | 0.45 | 0.06 | 0.45 | 0.06 |
| 2018 | 1.56 | 3.01 | 2.70 | 3.01 | 2.70 | 3.01 | 2.70 |
| 2019 | -0.02 | -1.45 | -1.81 | -1.45 | -1.81 | -1.45 | -1.81 |
| 2020 | 0.33 | 0.19 | -0.08 | 0.19 | -0.08 | 0.19 | -0.08 |
| 2021 | 1.80 | 2.96 | 2.71 | 2.96 | 2.71 | 2.96 | 2.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.88

- Top 1% of name-days: -63% of the gross P&L (12% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 1.98% against 1.74%).
- Against the market: long side 1.20% a year (Sharpe 0.82), short side 0.52% (Sharpe 0.36; positive = its names lagged the market); long share 70%. Raw: long 9.07%, short -7.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 88% | 1.52% | 1.43 | 0.32 |
| mid | 13% | 0.23% | 0.22 | 0.34 |
| high | -1% | -0.02% | -0.02 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MED@2004-01-02 | MED | 0.071% | 4.1% | 2465 |
| TSLA@2010-06-29 | TSLA | -0.063% | -3.6% | 2478 |
| AVII@2004-01-02 | SRPT | -0.054% | -3.1% | 2328 |
| USNA@2004-01-02 | USNA | 0.051% | 3.0% | 2466 |
| GME@2004-01-02 | GME | -0.050% | -2.9% | 2285 |
| ALGN@2004-01-02 | ALGN | 0.050% | 2.9% | 2517 |
| MPWR@2004-11-19 | MPWR | 0.050% | 2.9% | 2468 |
| TWP@2004-01-02 | TREX | 0.050% | 2.9% | 2471 |
| AMBA@2012-10-10 | AMBA | 0.047% | 2.7% | 2078 |
| EDMC@2009-10-02 | EDMC | 0.047% | 2.7% | 147 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00142 | 199.7% | -0.2835% | -1.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00143 | 168.1% | -0.2410% | -1.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00063 | 295.4% | -0.1854% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00106 | 171.6% | -0.1814% | -1.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00126 | 114.4% | -0.1441% | -0.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00138 | 103.9% | -0.1435% | -0.8% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00179 | 76.6% | 0.1371% | 0.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00136 | 97.6% | -0.1326% | -0.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00088 | 146.0% | 0.1288% | 0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00095 | 134.8% | -0.1281% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.03 | 0.70 | 0.62 |

## Trials

Trials in this window, every evaluation counted: **86,879**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
