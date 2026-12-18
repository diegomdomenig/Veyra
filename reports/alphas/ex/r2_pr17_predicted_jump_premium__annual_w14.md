# r2_pr17_predicted_jump_premium__annual_w14

As __annual with a wider window, -14..+3.

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.02** |
| Sharpe, gross, unsmoothed | 1.02 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.94 / 0.94 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.97 / 0.97 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 104% / 15% / 26% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.44 |
| IC t-stat (Newey-West, 10 lags) | 1.41 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.07 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.12 |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -1.11 |
| annual return, net of 5 bps | -0.64% |
| daily turnover | 5.1% |
| cost-model cost a year | 1.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / -0.14% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.02 | 1.01 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.02 | 1.01 |
| residual Sharpe after momentum and reversal | 0.94 | 0.93 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 0.96 |
| rank IC x 100 | 0.15 | 0.19 |
| IC t-stat | 1.41 | 1.87 |
| P&L t-stat, gross, unsmoothed | 3.07 | 2.92 |
| Sharpe, gross, best-net half-life | 0.17 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 | -0.39 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.02 | **0.94** | 0.01 | 0.04 | 0.01 |
| unsmoothed (h0) | 1.02 | 0.94 | 0.01 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.11 | -0.09 | -0.00 | 0.01 | 0.07 | -0.14 | -0.03 | -0.27 | 0.11 | 0.05 | 0.08 | 0.16 | 0.13 | -0.11 | 0.12 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.12 | 1.02 | -1.46% | 2.54% | 20.2% |
| 2 | -0.67 | 0.83 | -0.91% | 1.78% | 14.1% |
| 5 | -0.82 | 0.47 | -1.10% | 1.48% | 11.8% |
| 10 | -0.95 | 0.18 | -1.24% | 1.23% | 9.8% |
| 20 | -0.89 | 0.04 | -1.17% | 0.98% | 7.8% |
| 40 | -0.62 | 0.10 | -0.86% | 0.76% | 6.0% |
| 60 | -0.44 | 0.17 | -0.64% | 0.64% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.13 | 0.07 | 0.05 | 0.00 | -0.06 | -0.11 | -0.20 | -0.18 | -0.16 | -0.20 | -0.21 | -0.18 | -0.19 | -0.19 | -0.15 | -0.17 | -0.12 | -0.18 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | 1.94 | -0.54 | 1.94 | -0.54 | -0.50 | -1.26 |
| 2013 | -0.02 | -1.09 | -4.31 | -1.09 | -4.31 | 0.90 | 0.12 |
| 2014 | 0.29 | 1.50 | -1.31 | 1.50 | -1.31 | -0.17 | -0.98 |
| 2015 | 0.60 | 0.49 | -1.90 | 0.49 | -1.90 | 0.24 | -0.36 |
| 2016 | 0.59 | 3.01 | 0.50 | 3.01 | 0.50 | 1.95 | 1.38 |
| 2017 | -0.10 | 0.82 | -1.60 | 0.82 | -1.60 | -0.72 | -1.47 |
| 2018 | -0.24 | -0.03 | -2.46 | -0.03 | -2.46 | -1.53 | -2.27 |
| 2019 | -0.06 | 0.58 | -1.78 | 0.58 | -1.78 | -1.13 | -1.85 |
| 2020 | 0.11 | 2.44 | 1.14 | 2.44 | 1.14 | -0.44 | -0.88 |
| 2021 | 0.01 | -0.24 | -2.08 | -0.24 | -2.08 | 2.22 | 1.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.02

- Top 1% of name-days: 104% of the gross P&L (15% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 1.19% against 1.33%).
- Against the market: long side 1.35% a year (Sharpe 1.03), short side -0.01% (Sharpe -0.01; positive = its names lagged the market); long share 100%. Raw: long 9.21%, short -7.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 0.63% | 0.70 | 0.32 |
| mid | 37% | 0.50% | 0.62 | 0.33 |
| high | 15% | 0.21% | 0.29 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.063% | 4.7% | 1412 |
| GEB@2004-01-02 | INO | 0.053% | 3.9% | 1122 |
| CIR@2004-01-02 | CIR | 0.044% | 3.3% | 2454 |
| GIII@2004-01-02 | GIII | 0.043% | 3.2% | 2517 |
| BBBY@2004-01-02 | BBBY | -0.041% | -3.0% | 2496 |
| CONN@2004-01-02 | CONN | 0.038% | 2.9% | 1970 |
| GME@2004-01-02 | GME | 0.038% | 2.8% | 2285 |
| MOV@2004-01-02 | MOV | 0.037% | 2.8% | 2517 |
| AIMT@2015-08-06 |  | 0.034% | 2.6% | 762 |
| SPWRA@2008-09-30 | SPWR | 0.034% | 2.5% | 2331 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00297 | 193.5% | 0.5750% | 4.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00253 | 146.0% | 0.3689% | 2.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00175 | 171.6% | 0.3005% | 2.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00102 | 230.9% | 0.2354% | 1.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00176 | 121.7% | 0.2136% | 1.6% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00218 | 86.9% | 0.1893% | 1.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00148 | 124.5% | 0.1839% | 1.4% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00217 | -82.8% | -0.1796% | -1.3% | yes |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.00222 | 78.7% | 0.1750% | 1.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00149 | 114.4% | 0.1699% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.06 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **6,988**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
