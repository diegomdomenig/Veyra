# r2_ps3_rev_open_to_open__k3

Minus the 3-day open-to-open residual move over sigma*sqrt(3).

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.98** |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.86 / 0.57 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.01 / 1.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 13% / -2% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.53 |
| IC t-stat (Newey-West, 10 lags) | 1.45 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 1.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.45 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.64 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.82 |
| annual return, net of 5 bps | 0.01% |
| daily turnover | 17.4% |
| cost-model cost a year | 5.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.56% / 0.90% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.98 | 0.80 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.96 | 0.66 |
| residual Sharpe after momentum and reversal | 0.86 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 0.83 |
| rank IC x 100 | 0.21 | 0.32 |
| IC t-stat | 1.45 | 1.70 |
| P&L t-stat, gross, unsmoothed | 2.45 | 2.04 |
| Sharpe, gross, best-net half-life | 0.59 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 | 0.03 |
| best-net half-life | 20 | 20 |
| style R² | 0.65 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.98 | **0.86** | -0.04 | 0.95 | 0.91 |
| unsmoothed (h0) | 0.96 | 0.57 | -0.01 | 0.75 | 0.70 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.37 | 0.01 | -0.11 | 0.07 | 0.24 | -0.45 | -0.55 | -0.14 | -0.32 | 0.22 | 0.32 | 0.23 | 0.23 | -0.09 | 0.65 | -0.93 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.05 | 0.96 | -6.86% | 9.82% | 77.9% |
| 2 | -0.64 | 0.98 | -2.38% | 5.77% | 45.8% |
| 5 | -0.21 | 0.90 | -0.81% | 4.04% | 32.0% |
| 10 | -0.00 | 0.81 | -0.02% | 2.99% | 23.7% |
| 20 | 0.00 | 0.59 | 0.01% | 2.19% | 17.4% |
| 40 | -0.12 | 0.30 | -0.53% | 1.63% | 12.9% |
| 60 | -0.21 | 0.14 | -0.99% | 1.39% | 11.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.12 | 0.02 | -0.06 | -0.05 | 0.03 | -0.19 | -0.16 | -0.09 | 0.06 | 0.16 | 0.11 | -0.05 | -0.08 | -0.11 | 0.03 | -0.01 | 0.05 | -0.14 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.63 | 2.01 | -1.39 | 3.13 | -3.19 | 2.06 | 1.16 |
| 2013 | 0.26 | 1.90 | -2.24 | 1.60 | -6.25 | 0.08 | -1.07 |
| 2014 | 0.12 | 0.17 | -2.26 | -0.10 | -4.81 | -0.64 | -1.38 |
| 2015 | 0.44 | 0.52 | -1.70 | 1.09 | -3.30 | -1.01 | -1.61 |
| 2016 | -0.28 | -0.17 | -2.66 | 0.20 | -4.34 | 1.18 | 0.33 |
| 2017 | 0.38 | 1.19 | -1.70 | 1.31 | -4.05 | 0.68 | -0.23 |
| 2018 | 0.29 | 1.50 | -1.32 | 1.54 | -3.34 | -0.00 | -0.85 |
| 2019 | -0.50 | -0.01 | -2.42 | -0.62 | -5.18 | 1.89 | 1.04 |
| 2020 | 1.00 | 2.19 | 1.48 | 2.32 | 1.00 | 1.03 | 0.75 |
| 2021 | -0.20 | 0.82 | -0.47 | -0.00 | -2.40 | 1.06 | 0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.98

- Top 1% of name-days: 64% of the gross P&L (13% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 3.65% against 3.64%).
- Against the market: long side 2.09% a year (Sharpe 1.05), short side 1.55% (Sharpe 0.85; positive = its names lagged the market); long share 57%. Raw: long 9.96%, short -6.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.78% | 0.57 | 0.34 |
| mid | 44% | 1.60% | 1.08 | 0.34 |
| high | 34% | 1.25% | 0.82 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.033% | -0.9% | 2285 |
| CWEI@2004-01-02 |  | -0.030% | -0.8% | 1340 |
| INSM@2004-01-02 | INSM | 0.028% | 0.8% | 2055 |
| SPPI@2004-01-02 | SPPI | 0.028% | 0.8% | 1592 |
| GCO@2004-01-02 | GCO | 0.028% | 0.8% | 2517 |
| IPOA@2017-09-29 | SPCE | -0.028% | -0.8% | 545 |
| CVI@2007-10-23 | CVI | -0.027% | -0.8% | 2517 |
| AMC@2013-12-18 | AMC | -0.027% | -0.7% | 1491 |
| AVII@2004-01-02 | SRPT | -0.026% | -0.7% | 2328 |
| PLNT@2015-08-06 | PLNT | 0.026% | 0.7% | 1342 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00082 | 281.1% | -0.2292% | -0.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00106 | 172.2% | 0.1826% | 0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00131 | 134.8% | -0.1771% | -0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00123 | 140.1% | 0.1723% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00181 | 95.2% | -0.1723% | -0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00058 | 295.4% | 0.1718% | 0.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00084 | 199.7% | -0.1678% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00111 | 145.0% | 0.1614% | 0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00092 | 171.6% | 0.1577% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00115 | 112.4% | -0.1293% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.96

- Top 1% of name-days: 47% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 3.20% against 3.21%).
- Against the market: long side 1.70% a year (Sharpe 0.95), short side 1.51% (Sharpe 0.92; positive = its names lagged the market); long share 53%. Raw: long 9.58%, short -6.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 1.06% | 0.84 | 0.34 |
| mid | 42% | 1.35% | 0.96 | 0.34 |
| high | 25% | 0.80% | 0.58 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.056% | -1.8% | 2285 |
| PBYI@2012-10-19 | PBYI | 0.034% | 1.1% | 1951 |
| SLCA@2012-02-01 | SLCA | 0.032% | 1.0% | 1740 |
| CWEI@2004-01-02 |  | -0.028% | -0.9% | 1337 |
| GCO@2004-01-02 | GCO | 0.028% | 0.9% | 2517 |
| AVII@2004-01-02 | SRPT | -0.027% | -0.9% | 2324 |
| SPPI@2004-01-02 | SPPI | 0.025% | 0.8% | 1592 |
| QSII@2004-01-02 | NXGN | 0.025% | 0.8% | 2517 |
| WYNw@2006-07-19 | TNL | 0.025% | 0.8% | 2513 |
| CRZO@2004-01-02 |  | 0.025% | 0.8% | 2008 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00096 | 295.4% | 0.2843% | 0.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00112 | 172.2% | 0.1929% | 0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00127 | 134.8% | -0.1713% | -0.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00061 | 281.1% | -0.1713% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00177 | 95.2% | -0.1683% | -0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00086 | 193.5% | 0.1671% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00105 | 145.0% | 0.1521% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00065 | 230.9% | -0.1506% | -0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00078 | 168.1% | 0.1319% | 0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00072 | 171.6% | 0.1232% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.26 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **6,960**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
