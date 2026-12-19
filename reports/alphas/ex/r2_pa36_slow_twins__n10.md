# r2_pa36_slow_twins__n10

PA36 with the gap summed over 10 sessions.

Family PX-A, catalogue idea PA36; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.06** |
| Sharpe, gross, unsmoothed | 1.05 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.91 / 0.77 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.10 / 1.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.65 |
| IC t-stat (Newey-West, 10 lags) | 1.86 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 1.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.55 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.08 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | 0.51% |
| daily turnover | 10.5% |
| cost-model cost a year | 3.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.59% / 1.51% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 46% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.06 | 0.81 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 1.05 | 0.81 |
| residual Sharpe after momentum and reversal | 0.91 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 1.10 | 0.83 |
| rank IC x 100 | 0.24 | 0.22 |
| IC t-stat | 1.86 | 1.46 |
| P&L t-stat, gross, unsmoothed | 2.55 | 2.21 |
| Sharpe, gross, best-net half-life | 0.82 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.17 |
| best-net half-life | 20 | 40 |
| style R² | 0.51 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.06 | **0.91** | -0.14 | 0.40 | 0.43 |
| unsmoothed (h0) | 1.05 | 0.77 | -0.06 | 0.59 | 0.66 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.31 | -0.02 | -0.09 | 0.05 | 0.21 | -0.49 | -0.37 | -0.13 | -0.29 | 0.23 | 0.31 | 0.22 | 0.22 | -0.10 | 0.51 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.10 | 1.05 | -3.02% | 5.64% | 44.8% |
| 2 | -0.18 | 1.06 | -0.45% | 2.90% | 23.0% |
| 5 | 0.08 | 1.06 | 0.20% | 2.19% | 17.3% |
| 10 | 0.17 | 0.98 | 0.42% | 1.77% | 14.0% |
| 20 | 0.20 | 0.82 | 0.51% | 1.32% | 10.5% |
| 40 | 0.18 | 0.64 | 0.47% | 0.94% | 7.5% |
| 60 | 0.15 | 0.54 | 0.40% | 0.78% | 6.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.23 | 0.16 | 0.09 | 0.08 | 0.05 | 0.05 | 0.06 | 0.08 | 0.11 | 0.06 | -0.05 | -0.09 | -0.10 | -0.05 | -0.04 | -0.11 | -0.09 | -0.10 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 1.57 | 0.01 | 1.25 | -2.54 | 2.29 | 1.40 |
| 2013 | 0.54 | 1.08 | -0.49 | 1.22 | -2.99 | 0.43 | -0.47 |
| 2014 | -0.11 | -0.27 | -1.54 | -0.81 | -3.83 | -0.29 | -1.04 |
| 2015 | 0.15 | -0.48 | -1.57 | 0.53 | -2.28 | -1.37 | -1.99 |
| 2016 | 0.29 | 1.41 | 0.19 | 0.54 | -2.49 | 1.46 | 0.71 |
| 2017 | 0.62 | 1.94 | 0.38 | 2.56 | -1.30 | 0.80 | -0.01 |
| 2018 | 0.31 | -0.11 | -1.53 | 1.62 | -2.18 | -0.33 | -1.13 |
| 2019 | 0.07 | 2.88 | 1.45 | 1.12 | -2.46 | 2.48 | 1.65 |
| 2020 | 0.41 | 1.89 | 1.41 | 2.09 | 1.13 | 1.92 | 1.58 |
| 2021 | -0.10 | 1.21 | 0.34 | 0.88 | -1.11 | 0.64 | 0.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.06

- Top 1% of name-days: 61% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.10 (return a year 2.67% against 2.64%).
- Against the market: long side 0.78% a year (Sharpe 0.38), short side 1.87% (Sharpe 1.04; positive = its names lagged the market); long share 29%. Raw: long 8.65%, short -6.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.57% | 0.65 | 0.23 |
| mid | 42% | 1.10% | 1.01 | 0.31 |
| high | 37% | 0.97% | 0.63 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FSLR@2006-11-17 | FSLR | -0.061% | -2.3% | 2240 |
| BTE@2006-03-27 | BTE | -0.048% | -1.8% | 889 |
| ALNY@2004-05-28 | ALNY | 0.048% | 1.8% | 1600 |
| LCC@2005-09-27 | AAL | 0.047% | 1.8% | 2496 |
| MUR@2004-01-02 | MUR | 0.046% | 1.7% | 2116 |
| CEMP@2012-02-03 | CEMP | 0.045% | 1.7% | 461 |
| GBX@2004-01-02 | GBX | 0.043% | 1.6% | 1796 |
| SPR@2006-11-21 | SPR | -0.040% | -1.5% | 1400 |
| ANAC@2010-11-24 | ANAC | -0.038% | -1.5% | 292 |
| SPN@2004-01-02 | SPN | 0.037% | 1.4% | 1750 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00324 | 112.4% | -0.3639% | -1.4% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00366 | 74.6% | 0.2729% | 1.0% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00302 | 71.5% | 0.2159% | 0.8% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00276 | -75.9% | 0.2091% | 0.8% |  |
| 2014-06-24 | VRTX@2004-01-02 | VRTX | 0.00492 | 40.4% | 0.1988% | 0.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00172 | 108.0% | -0.1857% | -0.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00141 | 124.5% | 0.1754% | 0.7% |  |
| 2014-05-15 | GTIV@2004-01-02 | GTIV | -0.00279 | 61.9% | -0.1725% | -0.7% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00205 | -82.8% | 0.1700% | 0.6% | yes |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | -0.00302 | 55.9% | -0.1691% | -0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.05

- Top 1% of name-days: 47% of the gross P&L (11% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 2.89% against 2.87%).
- Against the market: long side 0.91% a year (Sharpe 0.42), short side 1.97% (Sharpe 0.95; positive = its names lagged the market); long share 32%. Raw: long 8.79%, short -5.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.68% | 0.73 | 0.22 |
| mid | 42% | 1.20% | 1.01 | 0.31 |
| high | 34% | 0.99% | 0.61 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PDC@2004-01-05 | PES | 0.057% | 2.0% | 710 |
| FSLR@2006-11-17 | FSLR | -0.057% | -2.0% | 2160 |
| BTE@2006-03-27 | BTE | -0.052% | -1.8% | 839 |
| NBL@2004-01-02 |  | 0.050% | 1.7% | 1975 |
| HOC@2004-01-02 | HFC | -0.049% | -1.7% | 2496 |
| TDSC@2004-01-02 | DDD | -0.048% | -1.7% | 1992 |
| RGR@2004-01-02 | RGR | -0.046% | -1.6% | 2059 |
| CDE@2004-01-02 | CDE | -0.044% | -1.5% | 1949 |
| SPWRA@2008-09-30 | SPWR | 0.044% | 1.5% | 2129 |
| NVR@2004-01-02 | NVR | 0.044% | 1.5% | 2265 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00240 | 108.0% | -0.2595% | -0.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00230 | 112.4% | -0.2588% | -0.9% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00296 | 87.0% | 0.2579% | 0.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00111 | 172.2% | 0.1906% | 0.7% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00303 | -62.2% | -0.1883% | -0.7% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00252 | 71.5% | 0.1799% | 0.6% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | -0.00225 | -78.8% | 0.1774% | 0.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00237 | 74.6% | 0.1771% | 0.6% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00215 | -81.4% | -0.1752% | -0.6% | yes |
| 2014-06-24 | VRTX@2004-01-02 | VRTX | 0.00426 | 40.4% | 0.1720% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.18 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **77,590**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
