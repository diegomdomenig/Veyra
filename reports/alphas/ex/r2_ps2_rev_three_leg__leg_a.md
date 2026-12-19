# r2_ps2_rev_three_leg__leg_a

Diagnostic: minus the overnight leg alone, 2^(-j/2) over the 3 newest days (close panel, d = t-1).

Family PS, catalogue idea PS2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.27** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.04 / -0.04 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.28 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -10% / 12% / -16% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.44 |
| IC t-stat (Newey-West, 10 lags) | 1.34 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.82 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.58 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.73 |
| Sharpe, net, traded one session later | -0.57 |
| Sharpe, net of the cost model ($100M) | -1.22 |
| annual return, net of 5 bps | -1.63% |
| daily turnover | 8.5% |
| cost-model cost a year | 2.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.19% / -0.11% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.27 | 0.47 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.27 | 0.47 |
| residual Sharpe after momentum and reversal | -0.04 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.48 |
| rank IC x 100 | 0.13 | 0.34 |
| IC t-stat | 1.34 | 2.20 |
| P&L t-stat, gross, unsmoothed | 0.82 | 1.53 |
| Sharpe, gross, best-net half-life | -0.11 | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.58 | -0.45 |
| best-net half-life | 60 | 60 |
| style R² | 0.59 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.27 | **-0.04** | -0.05 | 0.24 | 0.22 |
| unsmoothed (h0) | 0.27 | -0.04 | -0.05 | 0.24 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.17 | -0.13 | -0.01 | 0.02 | -0.02 | -0.70 | -0.09 | -0.31 | -0.23 | 0.30 | 0.33 | 0.26 | 0.25 | -0.26 | 0.59 | -0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.73 | 0.27 | -9.43% | 9.71% | 77.1% |
| 2 | -2.86 | 0.02 | -5.74% | 5.53% | 43.9% |
| 5 | -1.97 | -0.10 | -4.19% | 3.73% | 29.6% |
| 10 | -1.34 | -0.06 | -3.05% | 2.66% | 21.1% |
| 20 | -0.90 | -0.05 | -2.24% | 1.86% | 14.7% |
| 40 | -0.66 | -0.09 | -1.79% | 1.30% | 10.3% |
| 60 | -0.58 | -0.11 | -1.63% | 1.07% | 8.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.06 | -0.03 | -0.22 | -0.19 | -0.16 | -0.04 | -0.04 | -0.05 | -0.07 | 0.02 | -0.01 | -0.13 | -0.31 | -0.12 | -0.06 | 0.09 | 0.11 | 0.14 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 0.96 | -8.68 | 0.96 | -8.68 | 1.42 | 0.57 |
| 2013 | 0.26 | -0.66 | -9.60 | -0.66 | -9.60 | -0.55 | -1.36 |
| 2014 | 0.14 | 0.09 | -7.70 | 0.09 | -7.70 | 0.30 | -0.36 |
| 2015 | -0.21 | -1.16 | -6.92 | -1.16 | -6.92 | -1.32 | -1.67 |
| 2016 | 0.01 | 0.26 | -5.43 | 0.26 | -5.43 | 1.69 | 1.16 |
| 2017 | 0.01 | -0.71 | -7.84 | -0.71 | -7.84 | -0.75 | -1.40 |
| 2018 | 0.25 | 1.19 | -6.67 | 1.19 | -6.67 | 2.20 | 1.45 |
| 2019 | -0.36 | -1.00 | -7.25 | -1.00 | -7.25 | 1.67 | 1.02 |
| 2020 | 1.14 | 2.53 | -0.12 | 2.53 | -0.12 | -0.78 | -1.06 |
| 2021 | -0.14 | -0.78 | -4.34 | -0.78 | -4.34 | -1.93 | -2.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.27

- Top 1% of name-days: -10% of the gross P&L (12% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.55% against 0.53%).
- Against the market: long side 0.19% a year (Sharpe 0.18), short side 0.34% (Sharpe 0.32; positive = its names lagged the market); long share 36%. Raw: long 8.07%, short -7.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.15% | 0.16 | 0.34 |
| mid | 17% | 0.09% | 0.09 | 0.33 |
| high | 54% | 0.29% | 0.27 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.045% | -8.4% | 2285 |
| BLUE@2013-06-19 | BLUE | -0.037% | -7.0% | 1868 |
| IPOA@2017-09-29 | SPCE | -0.030% | -5.6% | 545 |
| CRZO@2004-01-02 |  | 0.029% | 5.4% | 2009 |
| MUR@2004-01-02 | MUR | 0.026% | 4.9% | 2517 |
| ADXS@2013-10-17 | ADXS | -0.026% | -4.9% | 653 |
| OSTK@2004-01-02 | OSTK | -0.026% | -4.8% | 2180 |
| MYGN@2004-01-02 | MYGN | 0.025% | 4.7% | 2517 |
| NX@2008-04-24 | NX | 0.024% | 4.5% | 2517 |
| HTI@2004-11-01 | HALO | -0.024% | -4.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00128 | 172.2% | 0.2196% | 4.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00094 | 230.9% | -0.2167% | -4.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00211 | 95.2% | -0.2012% | -3.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00062 | 281.1% | 0.1751% | 3.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00159 | 103.9% | -0.1652% | -3.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00115 | 134.8% | -0.1554% | -2.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00116 | 130.4% | 0.1508% | 2.8% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00177 | -84.5% | 0.1493% | 2.8% | yes |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00158 | 87.0% | 0.1379% | 2.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00072 | 171.6% | 0.1242% | 2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.06 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **76,008**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
