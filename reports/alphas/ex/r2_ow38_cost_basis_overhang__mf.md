# r2_ow38_cost_basis_overhang__mf

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; mutual-fund advisers (ADV) only (variant d).

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.74** |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.75 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.78 / -0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -89% / 15% / 13% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.07 |
| IC t-stat (Newey-West, 10 lags) | 3.03 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 3.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.49 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.51 |
| Sharpe, net, traded one session later | 0.52 |
| Sharpe, net of the cost model ($100M) | 0.25 |
| annual return, net of 5 bps | 1.27% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.09% / 0.75% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.32 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.18 | -0.18 |
| residual Sharpe after momentum and reversal | 0.75 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.41 |
| rank IC x 100 | 0.35 | 0.60 |
| IC t-stat | 3.03 | 3.58 |
| P&L t-stat, gross, unsmoothed | -0.49 | -0.56 |
| Sharpe, gross, best-net half-life | 0.74 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 | 0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.67 | 0.85 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.74 | **0.75** | 0.34 | -0.06 | 0.39 |
| unsmoothed (h0) | -0.18 | 0.08 | 0.25 | -0.39 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.22 | -0.05 | 0.12 | -0.03 | -0.23 | 0.56 | 0.07 | 0.57 | 0.26 | -0.41 | -0.36 | -0.18 | -0.27 | 0.23 | 0.67 | 0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.76 | -0.18 | -2.29% | 1.50% | 11.9% |
| 2 | -0.36 | -0.01 | -1.03% | 0.74% | 5.8% |
| 5 | -0.15 | 0.14 | -0.41% | 0.54% | 4.3% |
| 10 | 0.06 | 0.31 | 0.15% | 0.44% | 3.5% |
| 20 | 0.28 | 0.51 | 0.72% | 0.37% | 3.0% |
| 40 | 0.43 | 0.66 | 1.10% | 0.34% | 2.7% |
| 60 | 0.51 | 0.74 | 1.27% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.38 | 0.40 | 0.42 | 0.44 | 0.45 | 0.47 | 0.47 | 0.48 | 0.48 | 0.48 | 0.50 | 0.52 | 0.55 | 0.54 | 0.55 | 0.55 | 0.57 | 0.59 | 0.60 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 0.44 | 0.10 | -1.29 | -2.38 | 0.44 | 0.10 |
| 2013 | 0.26 | 0.08 | -0.25 | 0.30 | -0.57 | 0.08 | -0.25 |
| 2014 | -0.04 | 0.95 | 0.67 | 0.81 | 0.12 | 0.95 | 0.67 |
| 2015 | 0.22 | 1.91 | 1.63 | 0.53 | -0.24 | 1.91 | 1.63 |
| 2016 | -0.16 | -1.24 | -1.51 | -0.88 | -1.57 | -1.24 | -1.51 |
| 2017 | 0.52 | 2.04 | 1.81 | 0.50 | -0.25 | 2.04 | 1.81 |
| 2018 | 0.76 | 0.58 | 0.34 | 0.32 | -0.46 | 0.58 | 0.34 |
| 2019 | 0.69 | 1.28 | 1.00 | 0.41 | -0.42 | 1.28 | 1.00 |
| 2020 | 0.59 | 0.48 | 0.30 | -0.82 | -1.17 | 0.48 | 0.30 |
| 2021 | 0.74 | 1.13 | 0.97 | -0.64 | -1.09 | 1.13 | 0.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.74

- Top 1% of name-days: -89% of the gross P&L (15% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 1.92% against 1.84%).
- Against the market: long side 1.09% a year (Sharpe 0.86), short side 0.75% (Sharpe 0.39; positive = its names lagged the market); long share 59%. Raw: long 8.95%, short -7.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.34% | 0.32 | 0.35 |
| mid | 63% | 1.15% | 0.97 | 0.34 |
| high | 19% | 0.35% | 0.28 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.078% | 4.2% | 435 |
| GME@2004-01-02 | GME | 0.077% | 4.2% | 2285 |
| NVAX@2004-01-02 | NVAX | -0.061% | -3.3% | 985 |
| BLUE@2013-06-19 | BLUE | 0.056% | 3.0% | 1868 |
| X@2004-01-02 | X | -0.055% | -3.0% | 2517 |
| STMP@2004-01-02 |  | 0.054% | 2.9% | 2475 |
| CLVS@2011-11-16 | CLVS | 0.052% | 2.8% | 1908 |
| ABMD@2004-01-02 | ABMD | 0.048% | 2.6% | 2516 |
| ITMN@2004-01-02 |  | -0.048% | -2.6% | 691 |
| RH@2012-11-02 | RH | 0.047% | 2.5% | 2053 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00184 | 170.8% | -0.3142% | -1.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00214 | 145.0% | -0.3107% | -1.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00186 | 151.2% | 0.2812% | 1.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00194 | 140.1% | -0.2718% | -1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00128 | 193.5% | -0.2484% | -1.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00074 | 281.1% | 0.2080% | 1.1% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00203 | 95.1% | -0.1927% | -1.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00064 | 295.4% | 0.1895% | 1.0% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00241 | 70.5% | -0.1700% | -0.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00124 | 134.8% | 0.1670% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.18

- Top 1% of name-days: 556% of the gross P&L (16% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe -0.17 (return a year -0.50% against -0.54%).
- Against the market: long side -0.04% a year (Sharpe -0.03), short side -0.51% (Sharpe -0.21; positive = its names lagged the market); long share 7%. Raw: long 7.84%, short -8.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | -0.04% | -0.03 | 0.35 |
| mid | -8% | 0.04% | 0.03 | 0.34 |
| high | 100% | -0.54% | -0.38 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.077% | 14.2% | 985 |
| STRP@2013-08-01 |  | 0.068% | -12.5% | 249 |
| LL@2007-11-09 | LL | -0.058% | 10.7% | 2075 |
| FOSL@2004-01-02 | FOSL | 0.055% | -10.1% | 1942 |
| BOOT@2014-10-30 | BOOT | 0.054% | -9.9% | 1471 |
| AMC@2013-12-18 | AMC | 0.048% | -8.9% | 1331 |
| PBYI@2012-10-19 | PBYI | 0.046% | -8.4% | 1951 |
| MGNX@2013-10-10 | MGNX | -0.044% | 8.0% | 1742 |
| X@2004-01-02 | X | -0.043% | 8.0% | 2517 |
| AXSM@2015-11-19 | AXSM | -0.041% | 7.6% | 665 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00146 | 295.4% | 0.4303% | -7.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00224 | 146.0% | 0.3268% | -6.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00185 | 170.8% | -0.3162% | 5.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00180 | 151.2% | 0.2721% | -5.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00177 | 145.0% | -0.2559% | 4.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00179 | 140.1% | -0.2513% | 4.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00140 | 171.6% | -0.2395% | 4.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00198 | 95.2% | 0.1890% | -3.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00139 | 130.4% | -0.1817% | 3.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00157 | 112.2% | 0.1761% | -3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.33 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **33,784**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
