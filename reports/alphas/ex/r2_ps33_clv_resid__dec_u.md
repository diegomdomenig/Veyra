# r2_ps33_clv_resid__dec_u

Decomposition of the retimed clv_5d: minus the 5-day mean of u (the residual part).

Family PS, catalogue idea PS33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.61 / 0.61 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.70 / 0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 117% / 12% / 2% |
| rank IC (1 session ahead), mean | -0.0026 |
| IC information ratio, annualised | -1.38 |
| IC t-stat (Newey-West, 10 lags) | -4.17 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0026 / -4.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.45 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.95 |
| annual return, net of 5 bps | -0.47% |
| daily turnover | 7.3% |
| cost-model cost a year | 2.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / 0.38% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.42 |
| best-gross half-life | 0 | 10 |
| Sharpe, gross, unsmoothed | 0.70 | 0.41 |
| residual Sharpe after momentum and reversal | 0.61 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.70 | 0.35 |
| rank IC x 100 | -0.26 | -0.37 |
| IC t-stat | -4.17 | -4.77 |
| P&L t-stat, gross, unsmoothed | 2.08 | 1.28 |
| Sharpe, gross, best-net half-life | 0.31 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.57 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.70 | **0.61** | -0.07 | 0.10 | 0.16 |
| unsmoothed (h0) | 0.70 | 0.61 | -0.07 | 0.10 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.10 | -0.03 | -0.06 | -0.01 | 0.18 | -0.65 | -0.04 | -0.40 | -0.19 | 0.31 | 0.29 | 0.16 | 0.24 | -0.24 | 0.57 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.45 | 0.70 | -6.53% | 7.12% | 56.5% |
| 2 | -2.63 | 0.57 | -3.38% | 3.87% | 30.7% |
| 5 | -1.46 | 0.65 | -2.06% | 2.72% | 21.6% |
| 10 | -0.81 | 0.64 | -1.26% | 2.01% | 15.9% |
| 20 | -0.46 | 0.50 | -0.83% | 1.46% | 11.6% |
| 40 | -0.26 | 0.39 | -0.53% | 1.08% | 8.6% |
| 60 | -0.21 | 0.31 | -0.47% | 0.92% | 7.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.26 | -0.26 | -0.24 | -0.24 | -0.24 | -0.18 | -0.15 | -0.19 | -0.18 | -0.15 | -0.10 | -0.08 | -0.09 | -0.11 | -0.10 | -0.14 | -0.18 | -0.20 | -0.20 | -0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.22 | 2.05 | -5.59 | 2.05 | -5.59 | 2.72 | 1.90 |
| 2013 | -0.16 | 2.49 | -5.92 | 2.49 | -5.92 | 2.04 | 1.29 |
| 2014 | -0.06 | 1.20 | -6.24 | 1.20 | -6.24 | 0.35 | -0.42 |
| 2015 | -0.09 | 0.78 | -5.06 | 0.78 | -5.06 | -1.15 | -1.62 |
| 2016 | -0.68 | -0.95 | -7.86 | -0.95 | -7.86 | 1.03 | 0.41 |
| 2017 | -0.52 | -1.01 | -8.38 | -1.01 | -8.38 | -0.11 | -0.80 |
| 2018 | -0.21 | -0.18 | -7.34 | -0.18 | -7.34 | -0.94 | -1.52 |
| 2019 | -0.04 | 1.05 | -5.83 | 1.05 | -5.83 | 0.55 | -0.00 |
| 2020 | -0.23 | 0.73 | -3.19 | 0.73 | -3.19 | -0.33 | -0.68 |
| 2021 | -0.41 | 1.28 | -3.90 | 1.28 | -3.90 | 0.86 | 0.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.70

- Top 1% of name-days: 117% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 0.82% against 0.84%).
- Against the market: long side 0.48% a year (Sharpe 0.74), short side 0.36% (Sharpe 0.50; positive = its names lagged the market); long share 57%. Raw: long 8.36%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.01% | -0.01 | 0.35 |
| mid | 2% | 0.01% | 0.02 | 0.33 |
| high | 99% | 0.84% | 1.25 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.062% | 7.4% | 2279 |
| PBYI@2012-10-19 | PBYI | -0.031% | -3.7% | 1948 |
| REGI@2012-01-19 | REGI | -0.030% | -3.5% | 2095 |
| AMHC@2004-01-02 | TVTY | -0.028% | -3.4% | 2517 |
| ZGNX@2010-11-23 | ZGNX | 0.027% | 3.2% | 1571 |
| AIMT@2015-08-06 |  | -0.026% | -3.1% | 930 |
| MU@2004-01-02 | MU | -0.026% | -3.1% | 2517 |
| NABI@2004-01-02 | VXRT | 0.026% | 3.0% | 310 |
| SPWRA@2008-09-30 | SPWR | 0.024% | 2.9% | 2325 |
| OSTK@2004-01-02 | OSTK | 0.024% | 2.8% | 2175 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00099 | 295.4% | -0.2930% | -3.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00122 | 134.8% | 0.1642% | 1.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00126 | 130.4% | 0.1640% | 1.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00121 | 121.7% | -0.1474% | -1.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00086 | 146.0% | 0.1262% | 1.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00083 | 151.2% | -0.1260% | -1.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00070 | 170.8% | -0.1200% | -1.4% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00171 | 67.9% | 0.1161% | 1.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00120 | 92.7% | 0.1112% | 1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00063 | 171.6% | -0.1089% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.36 | -0.35 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **79,907**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
