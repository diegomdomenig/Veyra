# r2_sh4_svr_trend__s42_xoffx

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (42, 168), T residual (cross-sectional OLS among members, inputs winsorised) on the same trend of the off-exchange share and of ln(TV / sh): new shorting net of a shift in venue mix and volume.

Family SH, catalogue idea SH4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.62 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.87 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -7% / 11% / -5% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 1.17 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 1.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.46 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.44 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | 0.20% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / 0.24% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.51 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.73 | 0.51 |
| residual Sharpe after momentum and reversal | 0.62 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.64 |
| rank IC x 100 | 0.07 | 0.06 |
| IC t-stat | 1.17 | 0.85 |
| P&L t-stat, gross, unsmoothed | 2.46 | 1.67 |
| Sharpe, gross, best-net half-life | 0.66 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.73 | **0.62** | 0.02 | 0.03 | 0.02 |
| unsmoothed (h0) | 0.73 | 0.62 | 0.02 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.09 | 0.12 | -0.03 | 0.01 | 0.12 | 0.13 | -0.13 | -0.04 | 0.04 | -0.10 | -0.06 | -0.10 | -0.07 | 0.09 | 0.10 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.44 | 0.73 | -0.51% | 1.11% | 8.8% |
| 2 | -0.18 | 0.66 | -0.21% | 0.72% | 5.7% |
| 5 | -0.13 | 0.61 | -0.15% | 0.60% | 4.8% |
| 10 | -0.11 | 0.56 | -0.13% | 0.53% | 4.2% |
| 20 | -0.03 | 0.58 | -0.03% | 0.46% | 3.7% |
| 40 | 0.09 | 0.63 | 0.11% | 0.41% | 3.3% |
| 60 | 0.16 | 0.66 | 0.20% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.06 | 0.06 | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 | 0.08 | 0.07 | 0.07 | 0.07 | 0.06 | 0.06 | 0.06 | 0.05 | 0.05 | 0.05 | 0.04 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 1.23 | -0.37 | 1.23 | -0.37 | 0.73 | 0.11 |
| 2013 | 0.22 | 0.92 | -0.79 | 0.92 | -0.79 | -0.95 | -1.59 |
| 2014 | 0.38 | 1.20 | -0.29 | 1.20 | -0.29 | 0.71 | 0.14 |
| 2015 | -0.12 | -1.01 | -2.36 | -1.01 | -2.36 | -1.36 | -1.96 |
| 2016 | 0.14 | 1.28 | 0.07 | 1.28 | 0.07 | 1.49 | 0.97 |
| 2017 | -0.12 | 1.19 | -0.16 | 1.19 | -0.16 | 1.51 | 0.95 |
| 2018 | 0.18 | 1.37 | 0.13 | 1.37 | 0.13 | 1.82 | 1.24 |
| 2019 | -0.01 | -0.27 | -1.34 | -0.27 | -1.34 | 0.75 | 0.22 |
| 2020 | 0.03 | 0.53 | -0.16 | 0.53 | -0.16 | 0.49 | 0.14 |
| 2021 | -0.02 | 1.38 | 0.33 | 1.38 | 0.33 | 1.22 | 0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.73

- Top 1% of name-days: -7% of the gross P&L (11% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 0.99% against 0.85%).
- Against the market: long side 0.72% a year (Sharpe 1.06), short side 0.13% (Sharpe 0.19; positive = its names lagged the market); long share 84%. Raw: long 8.59%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -23% | -0.19% | -0.25 | 0.32 |
| mid | 56% | 0.48% | 0.64 | 0.33 |
| high | 66% | 0.56% | 0.86 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.046% | -5.4% | 2517 |
| ZGNX@2010-11-23 | ZGNX | -0.039% | -4.6% | 1573 |
| IRBT@2005-11-09 | IRBT | -0.033% | -3.8% | 2491 |
| AVII@2004-01-02 | SRPT | -0.029% | -3.5% | 2327 |
| X@2004-01-02 | X | 0.028% | 3.3% | 2517 |
| CMTL@2004-01-02 | CMTL | 0.025% | 3.0% | 2517 |
| ESPR@2013-06-26 | ESPR | -0.025% | -3.0% | 1761 |
| HEES@2006-01-31 | HEES | 0.025% | 2.9% | 2411 |
| CYH@2004-01-02 | CYH | 0.024% | 2.8% | 1697 |
| IMMU@2004-01-02 |  | 0.024% | 2.8% | 925 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00114 | 193.5% | -0.2205% | -2.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00107 | 171.6% | -0.1830% | -2.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00124 | 121.7% | -0.1511% | -1.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00087 | 172.2% | -0.1492% | -1.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00105 | 114.4% | 0.1195% | 1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00079 | 145.0% | -0.1142% | -1.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00086 | 130.0% | 0.1115% | 1.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00092 | 120.1% | -0.1106% | -1.3% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00100 | 110.5% | -0.1101% | -1.3% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00115 | 92.4% | -0.1067% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | 0.11 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **61,112**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
