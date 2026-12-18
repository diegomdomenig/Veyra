# r2_pr17_predicted_jump_premium__annual_q12_w21

As __annual_q12_w14 with window -21..+3 (plateau check).

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.00** |
| Sharpe, gross, unsmoothed | 1.00 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.98 / 0.98 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.92 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -9% / 11% / 14% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.81 |
| IC t-stat (Newey-West, 10 lags) | 2.55 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 2.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.15 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.16 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.44% / 0.10% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.00 | 0.97 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.00 | 0.97 |
| residual Sharpe after momentum and reversal | 0.98 | 0.92 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.89 |
| rank IC x 100 | 0.22 | 0.22 |
| IC t-stat | 2.55 | 2.65 |
| P&L t-stat, gross, unsmoothed | 3.15 | 2.97 |
| Sharpe, gross, best-net half-life | 0.37 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.00 | **0.98** | -0.00 | 0.01 | 0.00 |
| unsmoothed (h0) | 1.00 | 0.98 | -0.00 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.10 | -0.17 | 0.03 | 0.02 | 0.03 | -0.20 | 0.01 | -0.34 | 0.11 | 0.11 | 0.15 | 0.23 | 0.19 | -0.18 | 0.18 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.16 | 1.00 | -1.19% | 1.97% | 15.6% |
| 2 | -0.70 | 0.91 | -0.75% | 1.47% | 11.7% |
| 5 | -0.70 | 0.68 | -0.78% | 1.28% | 10.2% |
| 10 | -0.76 | 0.42 | -0.88% | 1.12% | 8.9% |
| 20 | -0.64 | 0.29 | -0.80% | 0.91% | 7.2% |
| 40 | -0.36 | 0.32 | -0.50% | 0.69% | 5.5% |
| 60 | -0.20 | 0.37 | -0.29% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.19 | 0.19 | 0.14 | 0.12 | 0.05 | 0.04 | -0.00 | -0.02 | -0.08 | -0.15 | -0.19 | -0.20 | -0.23 | -0.26 | -0.24 | -0.27 | -0.29 | -0.31 | -0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.52 | 1.87 | -0.58 | 1.87 | -0.58 | -0.60 | -1.30 |
| 2013 | 0.17 | 0.16 | -2.81 | 0.16 | -2.81 | 1.27 | 0.54 |
| 2014 | 0.13 | 0.44 | -2.30 | 0.44 | -2.30 | -0.05 | -0.75 |
| 2015 | 0.30 | -0.32 | -2.57 | -0.32 | -2.57 | -0.22 | -0.78 |
| 2016 | 0.83 | 2.13 | -0.19 | 2.13 | -0.19 | 2.20 | 1.70 |
| 2017 | 0.14 | 1.50 | -0.94 | 1.50 | -0.94 | -0.92 | -1.53 |
| 2018 | 0.09 | 0.58 | -1.67 | 0.58 | -1.67 | -0.75 | -1.40 |
| 2019 | 0.25 | 1.51 | -0.74 | 1.51 | -0.74 | -0.59 | -1.19 |
| 2020 | 0.02 | 2.13 | 0.67 | 2.13 | 0.67 | -0.17 | -0.63 |
| 2021 | -0.29 | -0.38 | -2.29 | -0.38 | -2.29 | 2.44 | 2.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.00

- Top 1% of name-days: -9% of the gross P&L (11% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 0.90% against 1.03%).
- Against the market: long side 0.93% a year (Sharpe 1.11), short side 0.11% (Sharpe 0.18; positive = its names lagged the market); long share 90%. Raw: long 8.79%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 0.48% | 0.71 | 0.32 |
| mid | 47% | 0.48% | 0.73 | 0.33 |
| high | 6% | 0.06% | 0.11 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.045% | 4.4% | 1412 |
| CIR@2004-01-02 | CIR | 0.034% | 3.3% | 2454 |
| GME@2004-01-02 | GME | 0.030% | 3.0% | 2285 |
| UNFI@2004-01-02 | UNFI | 0.030% | 2.9% | 2517 |
| TDSC@2004-01-02 | DDD | -0.030% | -2.9% | 2420 |
| CONN@2004-01-02 | CONN | 0.028% | 2.7% | 1970 |
| ECPG@2004-01-02 | ECPG | 0.027% | 2.6% | 2517 |
| ALGT@2006-12-08 | ALGT | 0.025% | 2.5% | 2517 |
| PTCT@2013-06-20 | PTCT | -0.025% | -2.4% | 1643 |
| LACO@2004-01-02 | GDEN | -0.025% | -2.4% | 400 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00141 | 193.5% | 0.2736% | 2.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00157 | 146.0% | 0.2300% | 2.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00098 | 171.6% | 0.1686% | 1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00071 | 230.9% | 0.1630% | 1.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00099 | 145.0% | 0.1437% | 1.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00097 | 134.8% | 0.1307% | 1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00070 | 170.8% | -0.1191% | -1.2% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00152 | 76.6% | 0.1166% | 1.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00089 | 121.7% | 0.1085% | 1.1% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00118 | 86.9% | 0.1021% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.16 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **6,834**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
