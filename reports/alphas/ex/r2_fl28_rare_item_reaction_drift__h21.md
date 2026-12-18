# r2_fl28_rare_item_reaction_drift__h21

FL28 rare-item reaction drift: sum over non-earnings 8-Ks of (u - 0.5) x z0, u the rank of the filing's item surprisal for the firm (rate = its sessions with the item over 756 sessions plus the universe's rate, over 4 years) among the prior 231 sessions' filings, z0 the industry-adjusted day-0 reaction over its 63-session sigma, clipped at 3; held sessions t0+1 .. t0+21.

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.18** |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.23 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.20 / 0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1% / 14% / -36% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.08 |
| IC t-stat (Newey-West, 10 lags) | -0.26 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 59% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.73 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.00 |
| Sharpe, net, traded one session later | -0.74 |
| Sharpe, net of the cost model ($100M) | -1.38 |
| annual return, net of 5 bps | -0.78% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.10% / 0.10% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.18 | 0.16 |
| best-gross half-life | 10 | 2 |
| Sharpe, gross, unsmoothed | 0.08 | 0.07 |
| residual Sharpe after momentum and reversal | 0.23 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | 0.26 |
| rank IC x 100 | -0.01 | -0.02 |
| IC t-stat | -0.26 | -0.39 |
| P&L t-stat, gross, unsmoothed | 0.26 | 0.24 |
| Sharpe, gross, best-net half-life | -0.01 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.73 | -0.79 |
| best-net half-life | 60 | 60 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.18 | **0.23** | -0.00 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.08 | 0.19 | -0.01 | -0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.02 | -0.01 | 0.02 | -0.05 | -0.03 | 0.01 | 0.06 | -0.02 | -0.01 | 0.03 | 0.02 | 0.02 | 0.02 | -0.02 | 0.01 | -0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.87 | 0.08 | -2.04% | 1.88% | 14.9% |
| 2 | -1.36 | 0.15 | -1.47% | 1.39% | 11.0% |
| 5 | -1.18 | 0.16 | -1.26% | 1.18% | 9.4% |
| 10 | -1.00 | 0.18 | -1.04% | 0.98% | 7.8% |
| 20 | -0.83 | 0.15 | -0.86% | 0.76% | 6.0% |
| 40 | -0.77 | 0.04 | -0.80% | 0.59% | 4.7% |
| 60 | -0.73 | -0.01 | -0.78% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.03 | -0.02 | -0.05 | -0.04 | -0.03 | 0.00 | 0.06 | 0.04 | 0.04 | 0.04 | 0.05 | 0.04 | 0.05 | 0.08 | 0.09 | 0.08 | 0.08 | 0.06 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.29 | -1.31 | -2.62 | -0.97 | -3.13 | -2.55 | -3.39 |
| 2013 | 0.18 | 2.21 | 0.66 | 0.98 | -1.36 | 0.92 | -0.00 |
| 2014 | 0.28 | 0.51 | -0.77 | 0.63 | -1.80 | 0.99 | 0.20 |
| 2015 | -0.29 | -1.18 | -2.44 | -1.70 | -3.71 | -1.18 | -1.98 |
| 2016 | 0.02 | 1.09 | -0.12 | 0.73 | -1.18 | -0.04 | -0.75 |
| 2017 | -0.05 | -0.39 | -1.68 | -0.84 | -3.05 | 0.63 | -0.10 |
| 2018 | -0.00 | 2.19 | 0.95 | 2.30 | 0.37 | 0.59 | -0.19 |
| 2019 | -0.02 | -0.30 | -1.43 | -0.10 | -1.92 | -0.92 | -1.62 |
| 2020 | 0.09 | -0.11 | -0.93 | -0.34 | -1.77 | 0.73 | 0.21 |
| 2021 | -0.08 | -0.38 | -1.59 | 0.29 | -1.72 | 0.17 | -0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.18

- Top 1% of name-days: -1% of the gross P&L (14% of the absolute contributions); top 10 names: -36%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.20% against 0.19%).
- Against the market: long side -0.15% a year (Sharpe -0.18), short side 0.34% (Sharpe 0.40; positive = its names lagged the market); long share -81%. Raw: long 7.71%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -192% | -0.36% | -0.53 | 0.31 |
| mid | 291% | 0.55% | 0.79 | 0.32 |
| high | 1% | 0.00% | 0.00 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NNBR@2004-02-06 | NNBR | -0.035% | -18.8% | 1153 |
| SEAS@2013-04-19 | SEAS | 0.035% | 18.3% | 1932 |
| WFR@2004-01-02 | SUNE | -0.034% | -18.1% | 671 |
| NVAX@2004-01-02 | NVAX | 0.032% | 16.9% | 985 |
| AXK@2004-01-02 | AXDX | -0.032% | -16.8% | 1302 |
| VIA.B@2004-01-02 | VIAC | -0.032% | -16.8% | 2517 |
| AXSM@2015-11-19 | AXSM | -0.031% | -16.6% | 695 |
| HOC@2004-01-02 | HFC | -0.031% | -16.5% | 2517 |
| MUR@2004-01-02 | MUR | 0.031% | 16.4% | 2517 |
| NAV@2004-01-02 |  | 0.031% | 16.3% | 2411 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00090 | 295.4% | 0.2673% | 14.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00169 | 98.0% | -0.1651% | -8.8% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00147 | 92.6% | -0.1360% | -7.2% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00179 | -72.0% | 0.1287% | 6.8% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00148 | 86.9% | 0.1286% | 6.8% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00118 | 108.3% | -0.1273% | -6.8% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00175 | 72.5% | -0.1272% | -6.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00093 | 130.4% | -0.1217% | -6.5% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00139 | 85.2% | 0.1185% | 6.3% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | 0.00159 | -68.8% | -0.1095% | -5.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.08

- Top 1% of name-days: 61% of the gross P&L (15% of the absolute contributions); top 10 names: 63%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.21% against 0.09%).
- Against the market: long side -0.31% a year (Sharpe -0.33), short side 0.39% (Sharpe 0.41; positive = its names lagged the market); long share -384%. Raw: long 7.54%, short -7.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -209% | -0.18% | -0.25 | 0.31 |
| mid | 497% | 0.44% | 0.61 | 0.32 |
| high | -188% | -0.17% | -0.25 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HOC@2004-01-02 | HFC | -0.046% | -52.0% | 2517 |
| TDW@2004-01-02 | TDW | 0.041% | 47.1% | 1465 |
| LXU@2004-01-02 | LXU | -0.041% | -46.8% | 1592 |
| WFR@2004-01-02 | SUNE | -0.039% | -43.9% | 671 |
| NAV@2004-01-02 |  | 0.038% | 43.2% | 2411 |
| BCEI@2011-12-15 |  | 0.037% | 41.8% | 1590 |
| FSLR@2006-11-17 | FSLR | -0.035% | -39.8% | 2517 |
| MGG@2004-01-02 | MGM | 0.035% | 39.3% | 2517 |
| CADE@2017-04-13 | CADE | 0.034% | 38.4% | 775 |
| BBG@2004-12-10 | HPR | 0.032% | 36.2% | 1364 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00135 | 172.2% | -0.2325% | -26.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00084 | 230.9% | 0.1937% | 22.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00112 | 130.4% | -0.1459% | -16.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00143 | 98.0% | -0.1402% | -16.0% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00151 | 92.6% | -0.1394% | -15.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00149 | 87.7% | -0.1305% | -14.9% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00155 | -81.2% | 0.1260% | 14.3% | yes |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00119 | 103.9% | -0.1239% | -14.1% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00144 | -85.4% | -0.1232% | -14.0% | yes |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00128 | 96.0% | -0.1230% | -14.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.06 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **21,940**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
