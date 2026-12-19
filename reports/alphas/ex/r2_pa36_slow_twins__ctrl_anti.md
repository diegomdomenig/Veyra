# r2_pa36_slow_twins__ctrl_anti

Control: the same candidates (weekly correlation >= 0.5) but the 5 with the smallest weekly minus daily correlation (fast twins).

Family PX-A, catalogue idea PA36; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.11** |
| Sharpe, gross, unsmoothed | 1.03 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.92 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.14 / 1.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 59% / 12% / -7% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.58 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 1.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.44 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.24 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.72 |
| annual return, net of 5 bps | 0.21% |
| daily turnover | 10.3% |
| cost-model cost a year | 3.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / 1.07% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 45% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.11 | 0.85 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 1.03 | 0.85 |
| residual Sharpe after momentum and reversal | 0.92 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 1.14 | 0.88 |
| rank IC x 100 | 0.21 | 0.22 |
| IC t-stat | 1.58 | 1.44 |
| P&L t-stat, gross, unsmoothed | 2.44 | 2.13 |
| Sharpe, gross, best-net half-life | 0.69 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.10 |
| best-net half-life | 40 | 40 |
| style R² | 0.57 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.11 | **0.92** | -0.10 | 0.50 | 0.58 |
| unsmoothed (h0) | 1.03 | 0.72 | 0.00 | 0.61 | 0.79 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.28 | -0.05 | -0.09 | 0.06 | 0.15 | -0.60 | -0.31 | -0.18 | -0.30 | 0.26 | 0.33 | 0.22 | 0.22 | -0.14 | 0.57 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.10 | 1.03 | -5.39% | 7.78% | 61.7% |
| 2 | -0.72 | 1.06 | -1.86% | 4.34% | 34.5% |
| 5 | -0.24 | 1.11 | -0.61% | 3.18% | 25.2% |
| 10 | -0.11 | 0.98 | -0.28% | 2.49% | 19.7% |
| 20 | 0.05 | 0.88 | 0.12% | 1.83% | 14.6% |
| 40 | 0.08 | 0.69 | 0.21% | 1.29% | 10.3% |
| 60 | 0.05 | 0.55 | 0.13% | 1.06% | 8.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.21 | 0.16 | 0.15 | 0.10 | 0.06 | 0.06 | 0.03 | 0.03 | 0.07 | 0.05 | 0.03 | 0.02 | 0.01 | -0.01 | -0.02 | -0.12 | -0.22 | -0.18 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.57 | 2.03 | -0.20 | 1.93 | -3.73 | 2.51 | 1.66 |
| 2013 | 0.44 | 0.77 | -1.59 | 1.89 | -4.71 | 0.27 | -0.69 |
| 2014 | -0.16 | -0.64 | -2.42 | -0.78 | -5.46 | -0.13 | -0.94 |
| 2015 | 0.15 | -0.29 | -1.78 | 0.25 | -3.56 | -1.11 | -1.67 |
| 2016 | -0.21 | 0.84 | -0.84 | -0.46 | -4.22 | 1.23 | 0.47 |
| 2017 | 0.45 | 2.55 | 0.20 | 2.25 | -3.57 | 1.02 | 0.19 |
| 2018 | 0.24 | 0.48 | -1.56 | 1.33 | -3.64 | -0.82 | -1.51 |
| 2019 | -0.17 | 2.80 | 0.77 | 0.12 | -4.99 | 2.02 | 1.27 |
| 2020 | 0.70 | 1.99 | 1.35 | 2.49 | 1.09 | 1.85 | 1.50 |
| 2021 | 0.07 | 1.36 | 0.18 | 1.07 | -1.75 | -0.01 | -0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.11

- Top 1% of name-days: 59% of the gross P&L (12% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 1.14 (return a year 2.84% against 2.82%).
- Against the market: long side 0.85% a year (Sharpe 0.40), short side 1.98% (Sharpe 1.06; positive = its names lagged the market); long share 30%. Raw: long 8.72%, short -5.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.47% | 0.51 | 0.23 |
| mid | 38% | 1.08% | 0.99 | 0.32 |
| high | 45% | 1.27% | 0.82 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FSLR@2006-11-17 | FSLR | -0.057% | -2.0% | 2232 |
| BTE@2006-03-27 | BTE | -0.055% | -2.0% | 883 |
| UAUA@2006-02-02 | UAL | 0.048% | 1.7% | 2517 |
| CXO@2007-08-03 |  | 0.046% | 1.6% | 2285 |
| WLT@2004-01-02 | WLT | -0.046% | -1.6% | 667 |
| HOC@2004-01-02 | HFC | -0.046% | -1.6% | 2506 |
| CDE@2004-01-02 | CDE | -0.042% | -1.5% | 1949 |
| SPR@2006-11-21 | SPR | -0.041% | -1.4% | 1388 |
| X@2004-01-02 | X | -0.040% | -1.4% | 2506 |
| SPN@2004-01-02 | SPN | 0.039% | 1.4% | 1750 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00385 | 112.4% | -0.4326% | -1.5% |  |
| 2014-05-15 | GTIV@2004-01-02 | GTIV | -0.00457 | 61.9% | -0.2832% | -1.0% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00376 | 74.6% | 0.2804% | 1.0% |  |
| 2014-06-24 | VRTX@2004-01-02 | VRTX | 0.00605 | 40.4% | 0.2447% | 0.9% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00254 | -84.5% | 0.2146% | 0.8% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00166 | 124.5% | 0.2067% | 0.7% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00282 | 71.5% | 0.2017% | 0.7% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00222 | 87.0% | 0.1929% | 0.7% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00252 | -75.9% | 0.1913% | 0.7% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | -0.00331 | 55.9% | -0.1853% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.03

- Top 1% of name-days: 51% of the gross P&L (11% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 2.65% against 2.64%).
- Against the market: long side 0.65% a year (Sharpe 0.32), short side 2.00% (Sharpe 0.96; positive = its names lagged the market); long share 25%. Raw: long 8.53%, short -5.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.61% | 0.64 | 0.22 |
| mid | 37% | 0.97% | 0.84 | 0.31 |
| high | 40% | 1.06% | 0.71 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PDC@2004-01-05 | PES | 0.066% | 2.5% | 709 |
| CWEI@2004-01-02 |  | -0.060% | -2.3% | 897 |
| BAS@2005-12-09 | BAS | 0.055% | 2.1% | 1213 |
| UAUA@2006-02-02 | UAL | 0.051% | 1.9% | 2510 |
| FSLR@2006-11-17 | FSLR | -0.051% | -1.9% | 2142 |
| WLT@2004-01-02 | WLT | -0.050% | -1.9% | 667 |
| CLF@2004-01-02 | CLF | -0.047% | -1.8% | 1941 |
| HOC@2004-01-02 | HFC | -0.044% | -1.7% | 2496 |
| FRO@2004-01-02 | FRO | 0.041% | 1.6% | 647 |
| BZH@2004-01-02 | BZH | 0.041% | 1.6% | 2204 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00241 | 146.0% | 0.3516% | 1.3% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00257 | 87.0% | 0.2236% | 0.8% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00274 | 71.5% | 0.1960% | 0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00160 | 119.6% | 0.1910% | 0.7% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00286 | 66.2% | -0.1895% | -0.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00159 | 108.0% | -0.1712% | -0.6% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00203 | -82.8% | -0.1684% | -0.6% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00134 | 124.5% | 0.1672% | 0.6% |  |
| 2014-05-15 | GTIV@2004-01-02 | GTIV | -0.00269 | 61.9% | -0.1669% | -0.6% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | 0.00317 | -52.4% | -0.1662% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.08 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **78,444**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
