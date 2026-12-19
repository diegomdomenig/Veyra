# r2_an34_pt_against_price__up

Raise-after-fall leg only (dT > 0 after gapP < 0) against every other universe name at 0 (ungated z), DECAY 42.

Family AN, catalogue idea AN34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.88 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.93 / 0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 316% / 37% / 37% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.23 |
| IC t-stat (Newey-West, 10 lags) | 0.48 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0061 / 0.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.36 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.62 |
| Sharpe, net, traded one session later | 0.64 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 1.32% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.71% / 0.09% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 40% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.54.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.82 |
| best-gross half-life | 5 | 40 |
| Sharpe, gross, unsmoothed | 0.71 | 0.70 |
| residual Sharpe after momentum and reversal | 0.88 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.84 |
| rank IC x 100 | 0.14 | -0.03 |
| IC t-stat | 0.48 | -0.12 |
| P&L t-stat, gross, unsmoothed | 2.36 | 2.22 |
| Sharpe, gross, best-net half-life | 0.85 | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.62 | 0.66 |
| best-net half-life | 5 | 40 |
| style R² | 0.06 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.85 | **0.88** | 0.04 | -0.04 | 0.01 |
| unsmoothed (h0) | 0.71 | 0.72 | 0.03 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.17 | 0.04 | 0.00 | 0.05 | -0.01 | 0.04 | 0.02 | 0.06 | 0.02 | -0.08 | -0.08 | -0.05 | -0.12 | 0.11 | 0.06 | 0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.41 | 0.71 | 0.89% | 0.56% | 4.4% |
| 2 | 0.58 | 0.82 | 1.26% | 0.43% | 3.4% |
| 5 | 0.62 | 0.85 | 1.32% | 0.38% | 3.0% |
| 10 | 0.61 | 0.84 | 1.27% | 0.35% | 2.8% |
| 20 | 0.58 | 0.79 | 1.24% | 0.32% | 2.6% |
| 40 | 0.61 | 0.82 | 1.24% | 0.26% | 2.1% |
| 60 | 0.40 | 0.60 | 0.87% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.20 | 0.23 | 0.25 | 0.26 | 0.17 | 0.18 | 0.20 | 0.19 | 0.17 | 0.19 | 0.22 | 0.17 | 0.30 | 0.28 | 0.30 | 0.29 | 0.24 | 0.25 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -2.48 | 0.72 | 0.61 | 0.92 | 0.79 | 0.72 | 0.61 |
| 2013 | 0.82 | 0.37 | 0.01 | 0.82 | 0.23 | 0.37 | 0.01 |
| 2014 | 0.67 | 1.44 | 1.14 | 0.82 | 0.33 | 1.44 | 1.14 |
| 2015 | 11.90 | 1.82 | 1.53 | -1.03 | -1.35 | 1.82 | 1.53 |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | 0.11 | 1.93 | 1.78 | 1.65 | 1.44 | 1.93 | 1.78 |
| 2019 | -0.76 | -0.95 | -1.26 | -0.70 | -1.12 | -0.95 | -1.26 |
| 2020 | -0.44 | 1.62 | 1.36 | 1.35 | 1.01 | 1.62 | 1.36 |
| 2021 | 0.67 | 1.97 | 1.63 | 1.57 | 1.19 | 1.97 | 1.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.85

- Top 1% of name-days: 316% of the gross P&L (37% of the absolute contributions); top 10 names: 37%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 1.91% against 1.82%).
- Against the market: long side 1.71% a year (Sharpe 0.69), short side 0.09% (Sharpe 0.06; positive = its names lagged the market); long share 95%. Raw: long 7.46%, short -5.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.19% | 0.14 | 0.10 |
| mid | 33% | 0.61% | 0.40 | 0.14 |
| high | 56% | 1.02% | 0.68 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TRGP@2010-12-07 | TRGP | 0.126% | 6.9% | 1135 |
| MXWL@2004-01-02 | MXWL | 0.124% | 6.8% | 387 |
| SNAP@2017-03-02 | SNAP | 0.117% | 6.4% | 734 |
| FANG@2012-10-12 | FANG | 0.114% | 6.3% | 948 |
| AVII@2004-01-02 | SRPT | -0.107% | -5.9% | 1098 |
| TSLA@2010-06-29 | TSLA | 0.102% | 5.6% | 1135 |
| COTY@2013-06-13 | COTY | 0.101% | 5.5% | 706 |
| LULU@2007-07-30 | LULU | 0.100% | 5.5% | 1135 |
| DPLO@2014-10-10 | DPLO | -0.094% | -5.2% | 115 |
| FB@2012-05-18 | FB | 0.092% | 5.0% | 1000 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-22 | DPLO@2014-10-10 | DPLO | 0.01625 | -56.4% | -0.9162% | -5.0% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.01405 | 61.9% | 0.8700% | 4.8% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.01303 | -61.3% | -0.7980% | -4.4% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | 0.01636 | 45.4% | 0.7423% | 4.1% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.01002 | 62.4% | 0.6248% | 3.4% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00860 | 69.2% | 0.5948% | 3.3% |  |
| 2019-09-27 | CNCE@2014-02-13 | CNCE | 0.01474 | -36.7% | -0.5406% | -3.0% |  |
| 2013-04-05 | RIGL@2004-01-02 | RIGL | 0.01301 | -40.2% | -0.5237% | -2.9% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.00697 | 74.3% | 0.5183% | 2.9% |  |
| 2014-03-05 | MXWL@2004-01-02 | MXWL | 0.02267 | 22.8% | 0.5171% | 2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.71

- Top 1% of name-days: 374% of the gross P&L (39% of the absolute contributions); top 10 names: 57%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 1.57% against 1.55%).
- Against the market: long side 1.58% a year (Sharpe 0.63), short side -0.04% (Sharpe -0.03; positive = its names lagged the market); long share 103%. Raw: long 7.34%, short -5.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.11% | 0.08 | 0.09 |
| mid | 27% | 0.42% | 0.26 | 0.13 |
| high | 66% | 1.03% | 0.72 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LULU@2007-07-30 | LULU | 0.123% | 7.9% | 1016 |
| TSLA@2010-06-29 | TSLA | 0.119% | 7.7% | 1016 |
| TRGP@2010-12-07 | TRGP | 0.119% | 7.7% | 1016 |
| SNAP@2017-03-02 | SNAP | 0.115% | 7.4% | 703 |
| FANG@2012-10-12 | FANG | 0.108% | 7.0% | 858 |
| MXWL@2004-01-02 | MXWL | 0.107% | 6.9% | 309 |
| VIR@2019-10-11 | VIR | 0.099% | 6.4% | 315 |
| FATE@2013-10-01 | FATE | 0.097% | 6.3% | 671 |
| COTY@2013-06-13 | COTY | 0.094% | 6.1% | 645 |
| CNCE@2014-02-13 | CNCE | -0.094% | -6.0% | 346 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.01881 | 74.3% | 1.3978% | 9.0% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.01488 | 61.9% | 0.9213% | 5.9% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.01075 | -61.3% | -0.6584% | -4.2% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00946 | 69.2% | 0.6541% | 4.2% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.01004 | 62.4% | 0.6263% | 4.0% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00667 | -89.9% | -0.5997% | -3.9% | yes |
| 2013-04-05 | RIGL@2004-01-02 | RIGL | 0.01418 | -40.2% | -0.5704% | -3.7% |  |
| 2019-09-27 | CNCE@2014-02-13 | CNCE | 0.01495 | -36.7% | -0.5484% | -3.5% |  |
| 2019-10-29 | PCG@2004-01-02 | PCG | 0.01692 | 32.4% | 0.5477% | 3.5% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | 0.01173 | 45.4% | 0.5325% | 3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.19 | 0.58 |

## Trials

Trials in this window, every evaluation counted: **92,003**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
