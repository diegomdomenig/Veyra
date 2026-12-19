# r2_pa36_slow_twins__ctrl_match

Control (doubt test): the same gap score against ordinary correlation peers with the same daily correlation as each slow twin, chosen without the weekly-daily gap.

Family PX-A, catalogue idea PA36; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.90 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.66 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.98 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 13% / -4% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 1.28 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.16 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | 0.38% |
| daily turnover | 10.2% |
| cost-model cost a year | 3.34% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / 1.15% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 45% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 0.74 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.90 | 0.74 |
| residual Sharpe after momentum and reversal | 0.66 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.98 | 0.76 |
| rank IC x 100 | 0.19 | 0.21 |
| IC t-stat | 1.28 | 1.16 |
| P&L t-stat, gross, unsmoothed | 2.16 | 1.88 |
| Sharpe, gross, best-net half-life | 0.64 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.12 |
| best-net half-life | 40 | 40 |
| style R² | 0.60 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.94 | **0.66** | -0.12 | 0.59 | 0.59 |
| unsmoothed (h0) | 0.90 | 0.46 | -0.01 | 0.71 | 0.83 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.28 | -0.04 | -0.11 | 0.07 | 0.16 | -0.60 | -0.35 | -0.19 | -0.30 | 0.27 | 0.32 | 0.23 | 0.23 | -0.15 | 0.60 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.88 | 0.90 | -5.47% | 7.85% | 62.3% |
| 2 | -0.66 | 0.88 | -1.97% | 4.34% | 34.5% |
| 5 | -0.22 | 0.94 | -0.65% | 3.16% | 25.1% |
| 10 | -0.05 | 0.87 | -0.16% | 2.47% | 19.6% |
| 20 | 0.10 | 0.80 | 0.28% | 1.83% | 14.5% |
| 40 | 0.13 | 0.64 | 0.38% | 1.29% | 10.2% |
| 60 | 0.04 | 0.46 | 0.12% | 1.06% | 8.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.19 | 0.15 | 0.13 | 0.09 | 0.06 | 0.04 | 0.01 | 0.03 | 0.07 | 0.03 | 0.05 | 0.00 | -0.06 | -0.03 | -0.04 | -0.13 | -0.14 | -0.15 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 1.35 | -0.61 | 1.40 | -3.83 | 2.06 | 1.34 |
| 2013 | 0.44 | 0.84 | -1.19 | 1.51 | -4.20 | 0.60 | -0.25 |
| 2014 | -0.26 | -1.11 | -2.63 | -0.87 | -4.94 | -0.85 | -1.59 |
| 2015 | 0.13 | -0.06 | -1.36 | 0.34 | -3.06 | -1.17 | -1.66 |
| 2016 | -0.29 | 0.87 | -0.67 | -0.63 | -4.09 | 1.33 | 0.65 |
| 2017 | 0.36 | 2.44 | 0.43 | 2.24 | -2.92 | 1.41 | 0.71 |
| 2018 | 0.34 | 0.44 | -1.32 | 1.16 | -3.29 | -0.58 | -1.19 |
| 2019 | -0.21 | 2.33 | 0.53 | -0.29 | -4.75 | 2.45 | 1.78 |
| 2020 | 0.87 | 1.67 | 1.13 | 2.40 | 1.15 | 1.34 | 1.05 |
| 2021 | 0.13 | 1.25 | 0.25 | 0.95 | -1.52 | 0.28 | -0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.94

- Top 1% of name-days: 52% of the gross P&L (13% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 2.81% against 2.76%).
- Against the market: long side 0.93% a year (Sharpe 0.41), short side 1.85% (Sharpe 0.94; positive = its names lagged the market); long share 34%. Raw: long 8.79%, short -6.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.61% | 0.59 | 0.23 |
| mid | 33% | 0.92% | 0.74 | 0.32 |
| high | 45% | 1.23% | 0.69 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDSC@2004-01-02 | DDD | -0.064% | -2.3% | 2001 |
| BTE@2006-03-27 | BTE | -0.054% | -2.0% | 881 |
| LEAP@2005-06-29 | LEAP | -0.053% | -1.9% | 160 |
| BAS@2005-12-09 | BAS | 0.052% | 1.9% | 1223 |
| MOH@2004-01-02 | MOH | 0.051% | 1.8% | 2344 |
| UAUA@2006-02-02 | UAL | 0.048% | 1.7% | 2517 |
| FSLR@2006-11-17 | FSLR | -0.046% | -1.7% | 2212 |
| MTW@2004-01-02 | MTW | 0.045% | 1.6% | 2023 |
| CDE@2004-01-02 | CDE | -0.043% | -1.6% | 1949 |
| WLT@2004-01-02 | WLT | -0.043% | -1.6% | 667 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00514 | 112.4% | -0.5772% | -2.1% |  |
| 2014-05-15 | GTIV@2004-01-02 | GTIV | -0.00589 | 61.9% | -0.3649% | -1.3% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00382 | 74.6% | 0.2848% | 1.0% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00356 | 71.5% | 0.2541% | 0.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00190 | 124.5% | 0.2370% | 0.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00204 | 108.0% | -0.2204% | -0.8% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00259 | -75.9% | 0.1966% | 0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00160 | 119.6% | 0.1914% | 0.7% |  |
| 2014-08-04 | ESI@2004-01-02 | ESI | 0.00412 | -46.1% | -0.1896% | -0.7% |  |
| 2014-06-24 | VRTX@2004-01-02 | VRTX | 0.00463 | 40.4% | 0.1870% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.90

- Top 1% of name-days: 49% of the gross P&L (12% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 2.63% against 2.63%).
- Against the market: long side 0.68% a year (Sharpe 0.31), short side 1.96% (Sharpe 0.90; positive = its names lagged the market); long share 26%. Raw: long 8.55%, short -5.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.57% | 0.54 | 0.22 |
| mid | 30% | 0.78% | 0.64 | 0.31 |
| high | 49% | 1.28% | 0.75 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.068% | -2.6% | 897 |
| BAS@2005-12-09 | BAS | 0.061% | 2.3% | 1213 |
| CLF@2004-01-02 | CLF | -0.055% | -2.1% | 1941 |
| DB@2004-01-02 | DB | -0.054% | -2.1% | 1957 |
| PDC@2004-01-05 | PES | 0.053% | 2.0% | 709 |
| WLT@2004-01-02 | WLT | -0.052% | -2.0% | 667 |
| SLCA@2012-02-01 | SLCA | 0.050% | 1.9% | 1232 |
| ATI@2004-01-02 | ATI | -0.046% | -1.8% | 2058 |
| UAUA@2006-02-02 | UAL | 0.045% | 1.7% | 2510 |
| SSRI@2004-01-02 | SSRM | -0.044% | -1.7% | 2366 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00250 | 146.0% | 0.3644% | 1.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00242 | 119.6% | 0.2896% | 1.1% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00296 | 71.5% | 0.2116% | 0.8% |  |
| 2014-05-15 | GTIV@2004-01-02 | GTIV | -0.00324 | 61.9% | -0.2007% | -0.8% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00226 | 88.3% | 0.1994% | 0.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00181 | 108.0% | -0.1957% | -0.7% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | 0.00370 | -52.4% | -0.1936% | -0.7% |  |
| 2014-06-24 | VRTX@2004-01-02 | VRTX | 0.00435 | 40.4% | 0.1759% | 0.7% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | -0.00215 | -78.8% | 0.1697% | 0.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00223 | 74.6% | 0.1664% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | -0.00 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **77,975**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
