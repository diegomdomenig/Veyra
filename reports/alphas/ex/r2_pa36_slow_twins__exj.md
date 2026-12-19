# r2_pa36_slow_twins__exj

PA36 leaving out pairs with a JUMP day on either leg in the last 5 sessions.

Family PX-A, catalogue idea PA36; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.18** |
| Sharpe, gross, unsmoothed | 1.09 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.02 / 0.84 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.23 / 1.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 12% / -4% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.68 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 1.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.54 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | 0.56% |
| daily turnover | 10.2% |
| cost-model cost a year | 3.34% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / 1.33% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 44% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.18 | 0.89 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 1.09 | 0.89 |
| residual Sharpe after momentum and reversal | 1.02 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 1.23 | 0.92 |
| rank IC x 100 | 0.22 | 0.24 |
| IC t-stat | 1.68 | 1.54 |
| P&L t-stat, gross, unsmoothed | 2.54 | 2.22 |
| Sharpe, gross, best-net half-life | 0.83 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.20 |
| best-net half-life | 40 | 40 |
| style R² | 0.55 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.18 | **1.02** | -0.10 | 0.49 | 0.56 |
| unsmoothed (h0) | 1.09 | 0.84 | 0.01 | 0.62 | 0.79 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.26 | -0.05 | -0.09 | 0.06 | 0.14 | -0.59 | -0.30 | -0.19 | -0.30 | 0.26 | 0.32 | 0.21 | 0.22 | -0.15 | 0.55 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.10 | 1.09 | -5.44% | 8.01% | 63.6% |
| 2 | -0.70 | 1.11 | -1.82% | 4.43% | 35.2% |
| 5 | -0.17 | 1.18 | -0.42% | 3.15% | 25.0% |
| 10 | -0.04 | 1.05 | -0.09% | 2.47% | 19.6% |
| 20 | 0.14 | 0.98 | 0.35% | 1.82% | 14.5% |
| 40 | 0.22 | 0.83 | 0.56% | 1.28% | 10.2% |
| 60 | 0.13 | 0.63 | 0.35% | 1.06% | 8.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.23 | 0.19 | 0.18 | 0.10 | 0.04 | 0.07 | 0.08 | 0.07 | 0.12 | 0.07 | 0.03 | -0.00 | -0.03 | -0.04 | -0.06 | -0.14 | -0.20 | -0.17 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.59 | 2.11 | -0.08 | 1.60 | -4.11 | 2.94 | 2.07 |
| 2013 | 0.43 | 0.81 | -1.45 | 1.72 | -4.83 | 0.30 | -0.60 |
| 2014 | -0.14 | -0.44 | -2.19 | -0.44 | -5.13 | 0.48 | -0.34 |
| 2015 | 0.17 | -0.03 | -1.49 | 0.21 | -3.67 | -0.99 | -1.56 |
| 2016 | -0.27 | 1.00 | -0.67 | -0.28 | -4.07 | 1.57 | 0.78 |
| 2017 | 0.48 | 2.70 | 0.38 | 2.80 | -3.15 | 1.24 | 0.39 |
| 2018 | 0.27 | 0.34 | -1.68 | 1.29 | -3.63 | -0.61 | -1.31 |
| 2019 | -0.23 | 2.69 | 0.61 | -0.46 | -5.69 | 2.02 | 1.26 |
| 2020 | 0.76 | 2.02 | 1.38 | 2.66 | 1.22 | 1.80 | 1.45 |
| 2021 | 0.16 | 1.50 | 0.35 | 1.24 | -1.59 | 0.03 | -0.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.18

- Top 1% of name-days: 50% of the gross P&L (12% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 1.23 (return a year 3.02% against 2.98%).
- Against the market: long side 1.02% a year (Sharpe 0.49), short side 1.97% (Sharpe 1.05; positive = its names lagged the market); long share 34%. Raw: long 8.89%, short -5.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.42% | 0.44 | 0.23 |
| mid | 45% | 1.33% | 1.17 | 0.32 |
| high | 41% | 1.23% | 0.80 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FSLR@2006-11-17 | FSLR | -0.060% | -2.0% | 2222 |
| UAUA@2006-02-02 | UAL | 0.054% | 1.8% | 2516 |
| BTE@2006-03-27 | BTE | -0.052% | -1.7% | 893 |
| HOC@2004-01-02 | HFC | -0.049% | -1.6% | 2506 |
| WLT@2004-01-02 | WLT | -0.047% | -1.6% | 667 |
| MOH@2004-01-02 | MOH | 0.043% | 1.4% | 2336 |
| PBF@2012-12-13 | PBF | 0.042% | 1.4% | 1633 |
| SPR@2006-11-21 | SPR | -0.042% | -1.4% | 1386 |
| LEAP@2005-06-29 | LEAP | -0.041% | -1.4% | 145 |
| BAS@2005-12-09 | BAS | 0.041% | 1.4% | 1223 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00414 | 112.4% | -0.4657% | -1.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00270 | 108.0% | -0.2915% | -1.0% |  |
| 2014-05-15 | GTIV@2004-01-02 | GTIV | -0.00468 | 61.9% | -0.2900% | -1.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00197 | 124.5% | 0.2457% | 0.8% |  |
| 2014-06-24 | VRTX@2004-01-02 | VRTX | 0.00592 | 40.4% | 0.2394% | 0.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00306 | 74.6% | 0.2280% | 0.8% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00268 | -84.5% | 0.2265% | 0.8% | yes |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00293 | 71.5% | 0.2090% | 0.7% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | -0.00350 | 55.9% | -0.1957% | -0.7% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00257 | -75.9% | 0.1950% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.09

- Top 1% of name-days: 50% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 2.82% against 2.82%).
- Against the market: long side 0.67% a year (Sharpe 0.32), short side 2.16% (Sharpe 1.05; positive = its names lagged the market); long share 24%. Raw: long 8.54%, short -5.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.62% | 0.62 | 0.22 |
| mid | 38% | 1.07% | 0.90 | 0.31 |
| high | 40% | 1.13% | 0.74 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.071% | -2.5% | 877 |
| BAS@2005-12-09 | BAS | 0.059% | 2.1% | 1175 |
| PDC@2004-01-05 | PES | 0.056% | 2.0% | 703 |
| CLF@2004-01-02 | CLF | -0.053% | -1.9% | 1875 |
| WLT@2004-01-02 | WLT | -0.053% | -1.9% | 662 |
| UAUA@2006-02-02 | UAL | 0.053% | 1.9% | 2455 |
| HOC@2004-01-02 | HFC | -0.046% | -1.6% | 2486 |
| TEX@2004-01-02 | TEX | 0.043% | 1.5% | 1910 |
| BZH@2004-01-02 | BZH | 0.042% | 1.5% | 2154 |
| FSLR@2006-11-17 | FSLR | -0.042% | -1.5% | 1998 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00265 | 146.0% | 0.3870% | 1.4% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00294 | 88.3% | 0.2599% | 0.9% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00306 | 71.5% | 0.2186% | 0.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00169 | 119.6% | 0.2022% | 0.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00179 | 108.0% | -0.1928% | -0.7% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00275 | 66.2% | -0.1822% | -0.6% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | 0.00337 | -52.4% | -0.1762% | -0.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00141 | 124.5% | 0.1755% | 0.6% |  |
| 2014-05-15 | GTIV@2004-01-02 | GTIV | -0.00282 | 61.9% | -0.1750% | -0.6% |  |
| 2013-04-09 | FSLR@2006-11-17 | FSLR | -0.00382 | 45.5% | -0.1740% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.13 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **77,919**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
