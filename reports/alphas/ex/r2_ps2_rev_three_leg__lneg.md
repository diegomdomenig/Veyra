# r2_ps2_rev_three_leg__lneg

lambda = -0.5: the overnight leg reverted too (close panel, d = t-1).

Family PS, catalogue idea PS2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.01** |
| Sharpe, gross, unsmoothed | 0.94 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.95 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.05 / 0.98 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 13% / -1% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.30 |
| IC t-stat (Newey-West, 10 lags) | 0.82 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 0.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.32 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.69 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.90 |
| annual return, net of 5 bps | -0.01% |
| daily turnover | 17.6% |
| cost-model cost a year | 5.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.56% / 0.90% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.01 | 0.83 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.94 | 0.68 |
| residual Sharpe after momentum and reversal | 0.95 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 1.05 | 0.86 |
| rank IC x 100 | 0.12 | 0.23 |
| IC t-stat | 0.82 | 1.21 |
| P&L t-stat, gross, unsmoothed | 2.32 | 2.00 |
| Sharpe, gross, best-net half-life | 0.62 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 | 0.02 |
| best-net half-life | 20 | 20 |
| style R² | 0.65 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.01 | **0.95** | -0.04 | 0.92 | 0.91 |
| unsmoothed (h0) | 0.94 | 0.53 | -0.01 | 0.73 | 0.69 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.36 | 0.02 | -0.11 | 0.07 | 0.25 | -0.44 | -0.56 | -0.15 | -0.31 | 0.22 | 0.32 | 0.23 | 0.23 | -0.09 | 0.65 | -0.94 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.30 | 0.94 | -7.55% | 10.39% | 82.4% |
| 2 | -0.69 | 1.01 | -2.51% | 5.94% | 47.1% |
| 5 | -0.21 | 0.95 | -0.80% | 4.12% | 32.7% |
| 10 | -0.00 | 0.86 | -0.02% | 3.03% | 24.1% |
| 20 | -0.00 | 0.62 | -0.01% | 2.22% | 17.6% |
| 40 | -0.11 | 0.33 | -0.48% | 1.65% | 13.1% |
| 60 | -0.20 | 0.17 | -0.88% | 1.41% | 11.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.08 | 0.03 | -0.15 | -0.06 | 0.05 | -0.11 | -0.15 | -0.17 | 0.03 | 0.22 | 0.11 | 0.00 | -0.12 | -0.04 | 0.03 | 0.03 | 0.06 | -0.12 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.76 | 2.34 | -1.14 | 3.59 | -3.05 | 2.02 | 1.10 |
| 2013 | 0.28 | 2.43 | -1.80 | 2.32 | -5.56 | 0.47 | -0.76 |
| 2014 | -0.18 | 0.07 | -2.42 | -0.67 | -5.69 | -0.55 | -1.33 |
| 2015 | 0.31 | 0.68 | -1.65 | 1.00 | -3.71 | -0.87 | -1.50 |
| 2016 | -0.39 | -0.05 | -2.65 | 0.44 | -4.24 | 1.10 | 0.18 |
| 2017 | 0.24 | 1.14 | -1.86 | 1.16 | -4.70 | 0.42 | -0.52 |
| 2018 | 0.34 | 1.31 | -1.66 | 1.71 | -3.59 | -0.14 | -1.03 |
| 2019 | -0.66 | -0.13 | -2.78 | -1.10 | -6.16 | 1.94 | 1.06 |
| 2020 | 0.84 | 2.19 | 1.45 | 2.22 | 0.82 | 1.09 | 0.79 |
| 2021 | -0.32 | 0.81 | -0.56 | -0.04 | -2.64 | 1.08 | 0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.01

- Top 1% of name-days: 70% of the gross P&L (13% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 3.68% against 3.67%).
- Against the market: long side 2.15% a year (Sharpe 1.09), short side 1.52% (Sharpe 0.86; positive = its names lagged the market); long share 59%. Raw: long 10.02%, short -6.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.85% | 0.62 | 0.33 |
| mid | 44% | 1.60% | 1.10 | 0.34 |
| high | 33% | 1.23% | 0.82 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.050% | -1.4% | 2328 |
| GME@2004-01-02 | GME | -0.040% | -1.1% | 2285 |
| INSM@2004-01-02 | INSM | 0.032% | 0.9% | 2055 |
| SPPI@2004-01-02 | SPPI | 0.028% | 0.8% | 1592 |
| CVI@2007-10-23 | CVI | -0.027% | -0.7% | 2517 |
| PCR@2004-01-02 | TPC | 0.026% | 0.7% | 2517 |
| MXWL@2004-01-02 | MXWL | -0.026% | -0.7% | 901 |
| PLCE@2004-01-02 | PLCE | -0.026% | -0.7% | 2517 |
| ECPG@2004-01-02 | ECPG | 0.026% | 0.7% | 2517 |
| INHX@2004-06-04 |  | 0.025% | 0.7% | 34 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00140 | 199.7% | -0.2806% | -0.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00171 | 140.1% | 0.2392% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00132 | 171.6% | 0.2258% | 0.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00079 | 281.1% | -0.2219% | -0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00162 | 134.8% | -0.2181% | -0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00173 | 95.2% | -0.1647% | -0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00138 | 112.4% | -0.1549% | -0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00051 | 295.4% | 0.1511% | 0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00092 | 145.0% | 0.1331% | 0.4% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00196 | 67.9% | -0.1327% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.94

- Top 1% of name-days: 53% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 3.09% against 3.09%).
- Against the market: long side 1.60% a year (Sharpe 0.91), short side 1.49% (Sharpe 0.92; positive = its names lagged the market); long share 52%. Raw: long 9.48%, short -6.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 1.09% | 0.87 | 0.34 |
| mid | 39% | 1.21% | 0.87 | 0.34 |
| high | 26% | 0.79% | 0.59 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.073% | -2.4% | 2285 |
| AVII@2004-01-02 | SRPT | -0.036% | -1.2% | 2327 |
| SLCA@2012-02-01 | SLCA | 0.030% | 1.0% | 1740 |
| INSM@2004-01-02 | INSM | 0.029% | 0.9% | 2054 |
| ICPT@2012-10-11 | ICPT | -0.029% | -0.9% | 2013 |
| MXWL@2004-01-02 | MXWL | -0.026% | -0.9% | 901 |
| QSII@2004-01-02 | NXGN | 0.026% | 0.8% | 2517 |
| BAS@2005-12-09 | BAS | 0.026% | 0.8% | 1383 |
| CAKE@2004-01-02 | CAKE | 0.025% | 0.8% | 2517 |
| CRZO@2004-01-02 |  | 0.025% | 0.8% | 2008 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00086 | 281.1% | -0.2422% | -0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00079 | 295.4% | 0.2332% | 0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00102 | 193.5% | 0.1980% | 0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00126 | 134.8% | -0.1698% | -0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00071 | 230.9% | -0.1644% | -0.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00080 | 199.7% | -0.1602% | -0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00091 | 171.6% | 0.1564% | 0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00103 | 140.1% | 0.1449% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00138 | 95.2% | -0.1318% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00089 | 145.0% | 0.1297% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.16 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **75,868**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
