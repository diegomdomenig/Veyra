# r2_fl31_voluntary_disclosure_abnormal__quiet

FL31 abnormal voluntary disclosure: min(V - base, 0) / sqrt(base + 1) (the going-quiet side only), V the firm's count of voluntary 8-Ks (items within 7.01, 8.01, 9.01; no earnings 2.02 within a session, no M&A event within 5 sessions before) known on rows t-W .. t-1, base its count over the 504 sessions before scaled to W; W = 63.

Family FL, catalogue idea FL31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.35 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.45 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -38% / 13% / -20% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.89 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 48% |
| event IC (scored names only), mean / t-stat | 0.0030 / 3.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.51 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.00 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | 0.00% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.24% / 0.34% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.21 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.16 | -0.04 |
| residual Sharpe after momentum and reversal | 0.35 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.14 |
| rank IC x 100 | 0.08 | -0.00 |
| IC t-stat | 1.89 | -0.11 |
| P&L t-stat, gross, unsmoothed | 0.51 | -0.14 |
| Sharpe, gross, best-net half-life | 0.48 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 | -0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.48 | **0.35** | 0.10 | 0.01 | 0.13 |
| unsmoothed (h0) | 0.16 | 0.09 | 0.05 | -0.01 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.07 | 0.22 | 0.03 | -0.05 | -0.02 | 0.34 | -0.05 | 0.26 | -0.00 | -0.20 | -0.26 | -0.20 | -0.32 | 0.21 | 0.24 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.82 | 0.16 | -0.78% | 0.68% | 5.4% |
| 2 | -0.64 | 0.17 | -0.61% | 0.52% | 4.1% |
| 5 | -0.56 | 0.18 | -0.54% | 0.46% | 3.6% |
| 10 | -0.44 | 0.24 | -0.43% | 0.42% | 3.3% |
| 20 | -0.27 | 0.33 | -0.29% | 0.38% | 3.0% |
| 40 | -0.11 | 0.41 | -0.12% | 0.35% | 2.7% |
| 60 | 0.00 | 0.48 | 0.00% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.09 | 0.08 | 0.08 | 0.07 | 0.07 | 0.06 | 0.05 | 0.06 | 0.06 | 0.06 | 0.07 | 0.07 | 0.07 | 0.05 | 0.06 | 0.08 | 0.09 | 0.10 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | -0.09 | -0.68 | -0.02 | -1.15 | -0.09 | -0.68 |
| 2013 | -0.21 | -0.07 | -0.68 | -1.75 | -2.97 | -0.07 | -0.68 |
| 2014 | 0.27 | 0.66 | 0.12 | 0.90 | -0.18 | 0.66 | 0.12 |
| 2015 | 0.03 | -0.05 | -0.58 | -0.64 | -1.74 | -0.05 | -0.58 |
| 2016 | -0.07 | -0.64 | -1.16 | -0.95 | -1.91 | -0.64 | -1.16 |
| 2017 | 0.23 | 0.87 | 0.30 | 0.76 | -0.32 | 0.87 | 0.30 |
| 2018 | 0.08 | 1.82 | 1.33 | 1.13 | 0.14 | 1.82 | 1.33 |
| 2019 | -0.03 | 1.28 | 0.77 | 0.04 | -0.93 | 1.28 | 0.77 |
| 2020 | 0.21 | 1.47 | 1.09 | 2.23 | 1.36 | 1.47 | 1.09 |
| 2021 | 0.01 | -0.67 | -1.05 | -0.68 | -1.46 | -0.67 | -1.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.48

- Top 1% of name-days: -38% of the gross P&L (13% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 0.51% against 0.57%).
- Against the market: long side 0.24% a year (Sharpe 0.33), short side 0.34% (Sharpe 0.46; positive = its names lagged the market); long share 41%. Raw: long 8.10%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.32% | 0.46 | 0.34 |
| mid | 48% | 0.28% | 0.35 | 0.34 |
| high | -3% | -0.02% | -0.02 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.086% | -15.0% | 2285 |
| AMD@2004-01-02 | AMD | 0.035% | 6.0% | 1532 |
| AMC@2013-12-18 | AMC | -0.033% | -5.7% | 1491 |
| BWS@2004-01-02 | CAL | -0.031% | -5.4% | 2517 |
| PCYC@2004-01-02 |  | -0.030% | -5.3% | 857 |
| RCII@2004-01-02 | RCII | -0.029% | -5.1% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.029% | 5.1% | 2014 |
| RUN@2015-08-05 | RUN | 0.029% | 5.0% | 1300 |
| TDW@2004-01-02 | TDW | 0.029% | 5.0% | 1465 |
| OSTK@2004-01-02 | OSTK | -0.028% | -4.8% | 2181 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00109 | 295.4% | 0.3216% | 5.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00100 | 281.1% | 0.2817% | 4.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00094 | 199.7% | 0.1882% | 3.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00131 | 134.8% | -0.1765% | -3.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00102 | 171.6% | -0.1750% | -3.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00181 | 95.2% | -0.1721% | -3.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00110 | 145.0% | -0.1590% | -2.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00068 | 230.9% | -0.1567% | -2.7% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00162 | 92.5% | -0.1494% | -2.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00138 | 103.9% | -0.1435% | -2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.16

- Top 1% of name-days: -331% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.12% against 0.15%).
- Against the market: long side 0.04% a year (Sharpe 0.08), short side 0.13% (Sharpe 0.20; positive = its names lagged the market); long share 23%. Raw: long 7.89%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 82% | 0.12% | 0.20 | 0.32 |
| mid | 49% | 0.07% | 0.12 | 0.33 |
| high | -30% | -0.05% | -0.08 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.053% | -35.3% | 2285 |
| CRC@2014-12-01 | CRC | -0.029% | -19.5% | 943 |
| RCII@2004-01-02 | RCII | -0.028% | -18.7% | 2517 |
| ZGNX@2010-11-23 | ZGNX | -0.026% | -17.1% | 1574 |
| ZONA@2004-01-02 | RPRX | 0.026% | 16.9% | 674 |
| BLUE@2013-06-19 | BLUE | 0.025% | 16.4% | 1868 |
| TDW@2004-01-02 | TDW | 0.024% | 16.2% | 1465 |
| AXSM@2015-11-19 | AXSM | 0.024% | 15.9% | 695 |
| ONCE@2015-01-30 |  | 0.024% | 15.8% | 987 |
| MNTA@2004-06-22 |  | 0.024% | 15.7% | 2224 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00067 | 295.4% | 0.1988% | 13.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00098 | 193.5% | -0.1895% | -12.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00103 | 172.2% | -0.1768% | -11.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00060 | 281.1% | 0.1683% | 11.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00066 | 230.9% | 0.1529% | 10.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00079 | 171.6% | -0.1351% | -9.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00064 | 199.7% | 0.1283% | 8.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00092 | 124.5% | -0.1143% | -7.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00080 | 134.8% | -0.1078% | -7.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00113 | 95.2% | -0.1078% | -7.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.15 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **32,132**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
