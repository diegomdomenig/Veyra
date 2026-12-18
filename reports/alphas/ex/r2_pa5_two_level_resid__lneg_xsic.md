# r2_pa5_two_level_resid__lneg_xsic

__lneg with the local factor from cluster members outside the stock's sic2.

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.07** |
| Sharpe, gross, unsmoothed | 1.03 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.98 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.10 / 1.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 79% / 13% / 2% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.46 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.33 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | 0.67% |
| daily turnover | 13.2% |
| cost-model cost a year | 4.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.44% / 1.15% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.07 | 0.97 |
| best-gross half-life | 10 | 0 |
| Sharpe, gross, unsmoothed | 1.03 | 0.97 |
| residual Sharpe after momentum and reversal | 0.98 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 1.10 | 0.99 |
| rank IC x 100 | 0.05 | 0.09 |
| IC t-stat | 0.46 | 0.64 |
| P&L t-stat, gross, unsmoothed | 2.33 | 2.11 |
| Sharpe, gross, best-net half-life | 0.90 | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.26 |
| best-net half-life | 20 | 20 |
| style R² | 0.58 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.07 | **0.98** | -0.19 | 0.48 | 0.52 |
| unsmoothed (h0) | 1.03 | 0.72 | 0.00 | 0.61 | 0.78 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.35 | -0.03 | -0.09 | 0.07 | 0.26 | -0.45 | -0.47 | -0.11 | -0.32 | 0.21 | 0.31 | 0.21 | 0.22 | -0.09 | 0.58 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.94 | 1.03 | -5.05% | 7.48% | 59.4% |
| 2 | -0.65 | 1.05 | -1.71% | 4.20% | 33.3% |
| 5 | -0.16 | 1.06 | -0.42% | 3.02% | 24.0% |
| 10 | 0.14 | 1.07 | 0.40% | 2.29% | 18.2% |
| 20 | 0.23 | 0.90 | 0.67% | 1.66% | 13.2% |
| 40 | 0.14 | 0.64 | 0.42% | 1.27% | 10.0% |
| 60 | 0.04 | 0.46 | 0.13% | 1.08% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.05 | 0.07 | -0.00 | -0.03 | -0.05 | 0.03 | 0.07 | 0.09 | 0.08 | 0.03 | -0.00 | -0.00 | -0.07 | -0.06 | 0.00 | -0.08 | -0.14 | -0.10 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 2.14 | 0.74 | 2.72 | -3.05 | 2.24 | 1.33 |
| 2013 | 0.12 | 0.39 | -1.26 | 2.14 | -4.76 | 0.03 | -1.07 |
| 2014 | -0.18 | 1.07 | -0.45 | 0.05 | -5.03 | 0.79 | -0.32 |
| 2015 | 0.05 | -0.20 | -1.39 | 0.63 | -4.45 | -0.59 | -1.35 |
| 2016 | -0.21 | 2.25 | 0.89 | 0.31 | -4.15 | 2.06 | 1.12 |
| 2017 | 0.48 | 1.00 | -0.69 | 2.14 | -4.54 | 0.81 | -0.25 |
| 2018 | 0.15 | -0.23 | -1.56 | 1.45 | -3.76 | -0.67 | -1.52 |
| 2019 | -0.58 | 1.16 | -0.16 | -0.95 | -6.13 | 1.35 | 0.52 |
| 2020 | 0.31 | 1.54 | 1.13 | 1.83 | 0.60 | 1.42 | 1.11 |
| 2021 | 0.14 | 2.13 | 1.21 | 1.43 | -1.35 | 1.66 | 0.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.07

- Top 1% of name-days: 79% of the gross P&L (13% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.10 (return a year 2.99% against 2.94%).
- Against the market: long side 1.62% a year (Sharpe 1.10), short side 1.32% (Sharpe 0.90; positive = its names lagged the market); long share 55%. Raw: long 9.49%, short -6.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.58% | 0.57 | 0.33 |
| mid | 42% | 1.24% | 1.13 | 0.33 |
| high | 38% | 1.11% | 0.83 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.039% | 1.3% | 1927 |
| TGI@2004-01-02 | TGI | 0.039% | 1.3% | 2517 |
| INGN@2014-02-14 | INGN | -0.037% | -1.3% | 1497 |
| CLVS@2011-11-16 | CLVS | -0.034% | -1.2% | 1658 |
| PPC@2009-12-29 | PPC | -0.030% | -1.0% | 2262 |
| PTCT@2013-06-20 | PTCT | 0.029% | 1.0% | 1712 |
| MTW@2004-01-02 | MTW | 0.029% | 1.0% | 2261 |
| BTE@2006-03-27 | BTE | -0.029% | -1.0% | 938 |
| AGIO@2013-07-24 | AGIO | 0.025% | 0.9% | 1744 |
| SIG@2004-11-16 | SIG | 0.025% | 0.8% | 2512 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00171 | 168.1% | -0.2870% | -1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00159 | 171.6% | 0.2737% | 0.9% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00256 | -75.9% | 0.1940% | 0.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00135 | 112.4% | -0.1523% | -0.5% |  |
| 2020-08-31 | AKCA@2017-07-14 | AKCA | 0.00243 | 60.6% | 0.1472% | 0.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00121 | 120.1% | -0.1449% | -0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00049 | 295.4% | -0.1438% | -0.5% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00205 | 68.1% | -0.1392% | -0.5% |  |
| 2016-04-04 | VA@2014-11-14 | VA | -0.00331 | 41.7% | -0.1381% | -0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00071 | 193.5% | -0.1377% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.03

- Top 1% of name-days: 60% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 2.65% against 2.68%).
- Against the market: long side 1.49% a year (Sharpe 1.05), short side 1.19% (Sharpe 0.89; positive = its names lagged the market); long share 56%. Raw: long 9.37%, short -6.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.60% | 0.58 | 0.33 |
| mid | 43% | 1.15% | 0.98 | 0.33 |
| high | 35% | 0.93% | 0.85 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FOLD@2007-05-31 | FOLD | 0.034% | 1.3% | 1379 |
| MXWL@2004-01-02 | MXWL | -0.031% | -1.1% | 876 |
| SGMS@2004-01-02 | SGMS | -0.030% | -1.1% | 2517 |
| PTLA@2013-05-22 | PTLA | 0.030% | 1.1% | 1228 |
| TEX@2004-01-02 | TEX | 0.029% | 1.1% | 2492 |
| CWEI@2004-01-02 |  | -0.028% | -1.1% | 1338 |
| MOH@2004-01-02 | MOH | 0.026% | 1.0% | 2467 |
| VECO@2004-01-02 | VECO | 0.026% | 1.0% | 2517 |
| BAS@2005-12-09 | BAS | 0.025% | 0.9% | 1254 |
| GCO@2004-01-02 | GCO | 0.024% | 0.9% | 2453 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00101 | 119.6% | 0.1206% | 0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00059 | 193.5% | 0.1140% | 0.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00091 | 121.7% | 0.1103% | 0.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00072 | 146.0% | 0.1057% | 0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00046 | 230.9% | 0.1052% | 0.4% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00128 | 81.1% | -0.1039% | -0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00102 | 99.8% | 0.1018% | 0.4% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | 0.00179 | -52.4% | -0.0937% | -0.3% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00108 | 87.0% | 0.0937% | 0.3% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00108 | -84.5% | 0.0915% | 0.3% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | 0.04 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **11,034**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
