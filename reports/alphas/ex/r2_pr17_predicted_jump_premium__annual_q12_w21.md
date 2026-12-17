# r2_pr17_predicted_jump_premium__annual_q12_w21

As __annual_q12_w14 with window -21..+3 (plateau check).

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.04** |
| Sharpe, gross, unsmoothed | 1.04 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.01 / 1.01 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.94 / 0.94 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -3% / 11% / 18% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.88 |
| IC t-stat (Newey-West, 10 lags) | 2.78 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 2.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.31 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.08 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.64% / 0.03% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.04 | 1.03 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.04 | 1.03 |
| residual Sharpe after momentum and reversal | 1.01 | 0.98 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.93 |
| rank IC x 100 | 0.24 | 0.24 |
| IC t-stat | 2.78 | 2.87 |
| P&L t-stat, gross, unsmoothed | 3.31 | 3.18 |
| Sharpe, gross, best-net half-life | 0.45 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.04 | **1.01** | -0.00 | 0.01 | 0.00 |
| unsmoothed (h0) | 1.04 | 1.01 | -0.00 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.09 | -0.14 | 0.04 | 0.01 | 0.07 | -0.19 | -0.01 | -0.34 | 0.10 | 0.08 | 0.14 | 0.23 | 0.11 | -0.18 | 0.18 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.08 | 1.04 | -1.13% | 1.97% | 15.6% |
| 2 | -0.62 | 0.96 | -0.67% | 1.47% | 11.7% |
| 5 | -0.60 | 0.75 | -0.68% | 1.28% | 10.2% |
| 10 | -0.67 | 0.49 | -0.79% | 1.11% | 8.8% |
| 20 | -0.55 | 0.37 | -0.69% | 0.91% | 7.2% |
| 40 | -0.28 | 0.40 | -0.39% | 0.69% | 5.5% |
| 60 | -0.10 | 0.45 | -0.15% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.22 | 0.20 | 0.15 | 0.14 | 0.08 | 0.07 | 0.02 | 0.00 | -0.05 | -0.11 | -0.15 | -0.16 | -0.20 | -0.23 | -0.23 | -0.25 | -0.26 | -0.29 | -0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.57 | 1.74 | -0.67 | 1.74 | -0.67 | -0.31 | -0.93 |
| 2013 | 0.14 | -0.20 | -3.30 | -0.20 | -3.30 | 0.87 | 0.15 |
| 2014 | 0.14 | 0.89 | -1.80 | 0.89 | -1.80 | 0.16 | -0.54 |
| 2015 | 0.42 | 0.18 | -1.97 | 0.18 | -1.97 | 0.12 | -0.42 |
| 2016 | 0.89 | 2.54 | 0.22 | 2.54 | 0.22 | 2.21 | 1.74 |
| 2017 | 0.09 | 1.55 | -0.87 | 1.55 | -0.87 | -0.70 | -1.32 |
| 2018 | 0.11 | 0.35 | -1.90 | 0.35 | -1.90 | -0.56 | -1.21 |
| 2019 | 0.34 | 1.65 | -0.57 | 1.65 | -0.57 | -0.63 | -1.26 |
| 2020 | -0.00 | 2.01 | 0.60 | 2.01 | 0.60 | -0.10 | -0.57 |
| 2021 | -0.33 | -0.53 | -2.35 | -0.53 | -2.35 | 2.35 | 1.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.04

- Top 1% of name-days: -3% of the gross P&L (11% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 0.93% against 1.09%).
- Against the market: long side 1.05% a year (Sharpe 1.21), short side 0.05% (Sharpe 0.08; positive = its names lagged the market); long share 95%. Raw: long 8.88%, short -7.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.48% | 0.69 | 0.32 |
| mid | 46% | 0.51% | 0.77 | 0.33 |
| high | 10% | 0.11% | 0.18 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.045% | 4.2% | 1412 |
| CIR@2004-01-02 | CIR | 0.036% | 3.3% | 2454 |
| GME@2004-01-02 | GME | 0.034% | 3.1% | 2285 |
| UNFI@2004-01-02 | UNFI | 0.032% | 2.9% | 2517 |
| CONN@2004-01-02 | CONN | 0.029% | 2.7% | 1970 |
| TDSC@2004-01-02 | DDD | -0.029% | -2.6% | 2420 |
| PTCT@2013-06-20 | PTCT | -0.026% | -2.4% | 1643 |
| ECPG@2004-01-02 | ECPG | 0.025% | 2.3% | 2417 |
| ALGT@2006-12-08 | ALGT | 0.025% | 2.3% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.024% | 2.2% | 2331 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00141 | 193.5% | 0.2729% | 2.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00165 | 146.0% | 0.2403% | 2.2% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00104 | 229.0% | 0.2375% | 2.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00100 | 171.6% | 0.1718% | 1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00072 | 230.9% | 0.1661% | 1.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00099 | 145.0% | 0.1437% | 1.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00068 | 199.7% | 0.1349% | 1.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00095 | 134.8% | 0.1284% | 1.2% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00157 | 76.6% | 0.1199% | 1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00068 | 170.8% | -0.1156% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.21 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **4,104**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
