# r2_ps55_rev_gate_illiq_shock__spread

-Z_3 (1 + 2 R(sh)): the spread part only.

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.05** |
| Sharpe, gross, unsmoothed | 1.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.76 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.08 / 1.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 12% / 6% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.44 |
| IC t-stat (Newey-West, 10 lags) | 1.20 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.61 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.19 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.89 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 18.1% |
| cost-model cost a year | 5.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.55% / 1.05% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.05 | 0.84 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 1.05 | 0.82 |
| residual Sharpe after momentum and reversal | 0.76 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 1.08 | 0.87 |
| rank IC x 100 | 0.17 | 0.30 |
| IC t-stat | 1.20 | 1.67 |
| P&L t-stat, gross, unsmoothed | 2.61 | 2.39 |
| Sharpe, gross, best-net half-life | 0.67 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.05 |
| best-net half-life | 20 | 20 |
| style R² | 0.63 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.05 | **0.76** | -0.01 | 0.71 | 0.74 |
| unsmoothed (h0) | 1.05 | 0.76 | -0.01 | 0.71 | 0.74 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.37 | 0.00 | -0.11 | 0.07 | 0.24 | -0.44 | -0.53 | -0.14 | -0.32 | 0.22 | 0.32 | 0.23 | 0.22 | -0.09 | 0.63 | -0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.19 | 1.05 | -6.75% | 9.74% | 77.3% |
| 2 | -0.74 | 1.03 | -2.60% | 5.96% | 47.3% |
| 5 | -0.26 | 0.96 | -0.95% | 4.18% | 33.2% |
| 10 | -0.02 | 0.88 | -0.07% | 3.10% | 24.6% |
| 20 | 0.02 | 0.67 | 0.08% | 2.27% | 18.1% |
| 40 | -0.07 | 0.39 | -0.31% | 1.69% | 13.4% |
| 60 | -0.16 | 0.24 | -0.68% | 1.45% | 11.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.12 | 0.00 | -0.09 | -0.04 | 0.06 | -0.11 | -0.17 | -0.12 | 0.07 | 0.20 | 0.07 | -0.07 | -0.08 | -0.02 | 0.06 | 0.04 | 0.08 | -0.10 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.84 | 4.36 | -2.58 | 4.36 | -2.58 | 2.41 | 1.41 |
| 2013 | 0.38 | 2.49 | -5.71 | 2.49 | -5.71 | 0.21 | -1.08 |
| 2014 | -0.07 | -0.29 | -5.48 | -0.29 | -5.48 | -0.76 | -1.55 |
| 2015 | 0.22 | 1.00 | -3.58 | 1.00 | -3.58 | -0.93 | -1.58 |
| 2016 | -0.41 | 0.02 | -4.66 | 0.02 | -4.66 | 1.13 | 0.21 |
| 2017 | 0.25 | 1.28 | -4.33 | 1.28 | -4.33 | 0.93 | -0.08 |
| 2018 | 0.38 | 2.00 | -3.35 | 2.00 | -3.35 | 0.04 | -0.93 |
| 2019 | -0.51 | -0.60 | -5.62 | -0.60 | -5.62 | 2.10 | 1.16 |
| 2020 | 0.73 | 2.27 | 0.84 | 2.27 | 0.84 | 1.09 | 0.78 |
| 2021 | -0.13 | 0.11 | -2.45 | 0.11 | -2.45 | 1.22 | 0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.05

- Top 1% of name-days: 52% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.08 (return a year 3.22% against 3.24%).
- Against the market: long side 1.87% a year (Sharpe 1.12), short side 1.38% (Sharpe 0.88; positive = its names lagged the market); long share 57%. Raw: long 9.75%, short -6.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 1.08% | 0.89 | 0.34 |
| mid | 40% | 1.31% | 1.01 | 0.34 |
| high | 26% | 0.86% | 0.67 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.048% | -1.5% | 2285 |
| SLCA@2012-02-01 | SLCA | 0.030% | 0.9% | 1740 |
| VRX@2004-01-02 | BHC | 0.028% | 0.9% | 2517 |
| CRZO@2004-01-02 |  | 0.027% | 0.8% | 2009 |
| WYNw@2006-07-19 | TNL | 0.026% | 0.8% | 2516 |
| CAKE@2004-01-02 | CAKE | 0.025% | 0.8% | 2517 |
| QSII@2004-01-02 | NXGN | 0.025% | 0.8% | 2517 |
| KOP@2006-02-01 | KOP | 0.025% | 0.8% | 2517 |
| ONCE@2015-01-30 |  | 0.024% | 0.8% | 974 |
| XHR@2015-02-04 | XHR | 0.024% | 0.7% | 1491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00117 | 172.2% | 0.2017% | 0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00078 | 230.9% | -0.1810% | -0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00057 | 295.4% | 0.1691% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00162 | 95.2% | -0.1541% | -0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00087 | 171.6% | 0.1487% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00102 | 145.0% | 0.1479% | 0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00085 | 168.1% | 0.1430% | 0.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00106 | 134.8% | -0.1428% | -0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00072 | 193.5% | 0.1400% | 0.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00093 | 140.1% | 0.1301% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.22 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **56,744**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
