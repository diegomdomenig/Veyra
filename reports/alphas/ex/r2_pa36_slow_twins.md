# r2_pa36_slow_twins

Minus the mean over the stock's 5 slow twins (other cik, weekly residual correlation >= 0.5, largest weekly minus daily correlation over 504 sessions, re-formed every 21) of the 5-session gap e_i - beta e_j over its 63-session sd x sqrt 5, beta from 5-session sums; bars to t-1.

Family PX-A, catalogue idea PA36; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.13** |
| Sharpe, gross, unsmoothed | 1.07 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.95 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.17 / 1.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.66 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 1.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.50 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | 0.31% |
| daily turnover | 10.3% |
| cost-model cost a year | 3.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.79% / 1.09% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 45% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.13 | 0.87 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 1.07 | 0.87 |
| residual Sharpe after momentum and reversal | 0.95 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 1.17 | 0.90 |
| rank IC x 100 | 0.22 | 0.23 |
| IC t-stat | 1.66 | 1.49 |
| P&L t-stat, gross, unsmoothed | 2.50 | 2.17 |
| Sharpe, gross, best-net half-life | 0.72 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.12 |
| best-net half-life | 40 | 40 |
| style R² | 0.56 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.13 | **0.95** | -0.10 | 0.51 | 0.58 |
| unsmoothed (h0) | 1.07 | 0.81 | 0.01 | 0.62 | 0.79 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.27 | -0.05 | -0.09 | 0.06 | 0.15 | -0.60 | -0.31 | -0.19 | -0.30 | 0.26 | 0.32 | 0.21 | 0.22 | -0.15 | 0.56 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.03 | 1.07 | -5.30% | 7.84% | 62.2% |
| 2 | -0.69 | 1.07 | -1.80% | 4.36% | 34.6% |
| 5 | -0.20 | 1.13 | -0.52% | 3.19% | 25.3% |
| 10 | -0.05 | 1.03 | -0.13% | 2.50% | 19.8% |
| 20 | 0.09 | 0.92 | 0.23% | 1.84% | 14.6% |
| 40 | 0.12 | 0.72 | 0.31% | 1.30% | 10.3% |
| 60 | 0.09 | 0.58 | 0.23% | 1.07% | 8.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.23 | 0.18 | 0.18 | 0.10 | 0.04 | 0.04 | 0.05 | 0.05 | 0.10 | 0.04 | 0.02 | -0.00 | -0.02 | -0.03 | -0.03 | -0.11 | -0.18 | -0.15 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.60 | 2.07 | -0.16 | 1.97 | -3.68 | 2.48 | 1.62 |
| 2013 | 0.42 | 0.62 | -1.65 | 1.62 | -4.81 | -0.01 | -0.92 |
| 2014 | -0.15 | -0.54 | -2.32 | -0.65 | -5.30 | 0.00 | -0.81 |
| 2015 | 0.17 | -0.16 | -1.64 | 0.29 | -3.53 | -0.98 | -1.56 |
| 2016 | -0.23 | 0.86 | -0.81 | -0.34 | -4.05 | 1.27 | 0.50 |
| 2017 | 0.45 | 2.82 | 0.50 | 2.63 | -3.13 | 1.18 | 0.35 |
| 2018 | 0.24 | 0.49 | -1.57 | 1.23 | -3.67 | -0.68 | -1.37 |
| 2019 | -0.21 | 2.71 | 0.70 | -0.05 | -5.15 | 2.05 | 1.29 |
| 2020 | 0.77 | 1.95 | 1.32 | 2.55 | 1.15 | 1.86 | 1.51 |
| 2021 | 0.11 | 1.40 | 0.25 | 1.16 | -1.61 | 0.03 | -0.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.13

- Top 1% of name-days: 54% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.17 (return a year 2.94% against 2.92%).
- Against the market: long side 1.07% a year (Sharpe 0.51), short side 1.86% (Sharpe 1.00; positive = its names lagged the market); long share 36%. Raw: long 8.94%, short -6.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.49% | 0.52 | 0.23 |
| mid | 43% | 1.25% | 1.10 | 0.32 |
| high | 40% | 1.17% | 0.75 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FSLR@2006-11-17 | FSLR | -0.059% | -2.0% | 2232 |
| BTE@2006-03-27 | BTE | -0.055% | -1.9% | 893 |
| UAUA@2006-02-02 | UAL | 0.048% | 1.7% | 2517 |
| PBF@2012-12-13 | PBF | 0.046% | 1.6% | 1633 |
| WLT@2004-01-02 | WLT | -0.044% | -1.5% | 667 |
| X@2004-01-02 | X | -0.044% | -1.5% | 2506 |
| BAS@2005-12-09 | BAS | 0.043% | 1.5% | 1223 |
| HOC@2004-01-02 | HFC | -0.041% | -1.4% | 2506 |
| MLHR@2004-01-02 | MLKN | 0.040% | 1.4% | 2261 |
| SPN@2004-01-02 | SPN | 0.039% | 1.3% | 1750 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00406 | 112.4% | -0.4563% | -1.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00266 | 108.0% | -0.2874% | -1.0% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00380 | 74.6% | 0.2836% | 1.0% |  |
| 2014-05-15 | GTIV@2004-01-02 | GTIV | -0.00458 | 61.9% | -0.2835% | -1.0% |  |
| 2014-06-24 | VRTX@2004-01-02 | VRTX | 0.00607 | 40.4% | 0.2455% | 0.8% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00265 | -84.5% | 0.2236% | 0.8% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00170 | 124.5% | 0.2122% | 0.7% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00287 | 71.5% | 0.2053% | 0.7% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00254 | -75.9% | 0.1930% | 0.7% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | -0.00342 | 55.9% | -0.1914% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.07

- Top 1% of name-days: 48% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.10 (return a year 2.80% against 2.79%).
- Against the market: long side 0.76% a year (Sharpe 0.37), short side 2.05% (Sharpe 1.00; positive = its names lagged the market); long share 27%. Raw: long 8.63%, short -5.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.67% | 0.68 | 0.22 |
| mid | 39% | 1.09% | 0.92 | 0.31 |
| high | 37% | 1.03% | 0.68 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAS@2005-12-09 | BAS | 0.066% | 2.4% | 1213 |
| CWEI@2004-01-02 |  | -0.063% | -2.2% | 897 |
| PDC@2004-01-05 | PES | 0.059% | 2.1% | 709 |
| FSLR@2006-11-17 | FSLR | -0.053% | -1.9% | 2142 |
| BZH@2004-01-02 | BZH | 0.048% | 1.7% | 2204 |
| WLT@2004-01-02 | WLT | -0.048% | -1.7% | 667 |
| CLF@2004-01-02 | CLF | -0.047% | -1.7% | 1941 |
| UAUA@2006-02-02 | UAL | 0.046% | 1.6% | 2510 |
| CAKE@2004-01-02 | CAKE | 0.042% | 1.5% | 2469 |
| FRO@2004-01-02 | FRO | 0.042% | 1.5% | 647 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00254 | 146.0% | 0.3703% | 1.3% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00256 | 87.0% | 0.2229% | 0.8% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00292 | 71.5% | 0.2087% | 0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00160 | 119.6% | 0.1909% | 0.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00166 | 108.0% | -0.1794% | -0.6% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00267 | 66.2% | -0.1769% | -0.6% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | 0.00335 | -52.4% | -0.1754% | -0.6% |  |
| 2013-04-09 | FSLR@2006-11-17 | FSLR | -0.00377 | 45.5% | -0.1717% | -0.6% |  |
| 2014-06-24 | VRTX@2004-01-02 | VRTX | 0.00415 | 40.4% | 0.1678% | 0.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00134 | 124.5% | 0.1672% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.16 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **77,296**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
