# r2_sh79_flow_in_constrained_names__in_cilo_w5

SH79: abnormal short flow says more where shorting is costly; raw = -M_w(a) * (xr(CI) + 1), a = Z_63(q*) the abnormal FINRA short ratio (SH12; files through t-1), CI = SH77's constraint index known at t (weight 0.5 in the least to 1.5 in the most constrained stock); w = 10 unless stated; -M_5(a) inside CI's bottom third only (gated; window plateau).

Family SH, catalogue idea SH79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **1.25** |
| Sharpe, gross, unsmoothed | 0.92 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 1.13 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 1.25 / 0.95 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 17% / 4% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.55 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.92 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.03 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.04 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | 0.14% |
| daily turnover | 6.3% |
| cost-model cost a year | 1.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.48% / -0.32% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.25 | 0.97 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.92 | 0.71 |
| residual Sharpe after momentum and reversal | 1.13 | 0.89 |
| Sharpe, gross, returns clipped at ±30% | 1.25 | 0.97 |
| rank IC x 100 | 0.06 | 0.05 |
| IC t-stat | 1.55 | 1.19 |
| P&L t-stat, gross, unsmoothed | 2.92 | 2.25 |
| Sharpe, gross, best-net half-life | 1.03 | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | -0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 1.25 | **1.13** | 0.02 | 0.05 | 0.03 |
| unsmoothed (h0) | 0.92 | 0.73 | 0.02 | 0.07 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.10 | -0.07 | -0.06 | 0.05 | -0.02 | 0.00 | -0.20 | -0.03 | 0.11 | -0.00 | 0.04 | 0.07 | 0.03 | -0.02 | 0.09 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.19 | 0.92 | -3.98% | 4.87% | 38.7% |
| 2 | -1.56 | 0.97 | -1.90% | 2.84% | 22.6% |
| 5 | -0.74 | 1.15 | -0.88% | 2.00% | 15.9% |
| 10 | -0.25 | 1.25 | -0.29% | 1.51% | 12.0% |
| 20 | 0.04 | 1.25 | 0.05% | 1.15% | 9.1% |
| 40 | 0.12 | 1.12 | 0.14% | 0.90% | 7.1% |
| 60 | 0.12 | 1.03 | 0.14% | 0.79% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.07 | 0.04 | 0.05 | 0.04 | 0.07 | 0.05 | 0.05 | 0.09 | 0.12 | 0.16 | 0.13 | 0.13 | 0.08 | 0.07 | 0.02 | 0.02 | -0.00 | 0.02 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | 1.53 | 0.18 | 0.43 | -4.21 | 1.87 | 0.84 |
| 2013 | 0.18 | 2.44 | 0.74 | 1.50 | -4.25 | 1.86 | 0.62 |
| 2014 | 0.21 | 1.90 | 0.51 | 1.98 | -2.75 | 1.58 | 0.52 |
| 2015 | 0.19 | 0.58 | -0.78 | 1.13 | -3.37 | 0.90 | -0.09 |
| 2016 | -0.04 | 0.70 | -0.59 | 1.48 | -3.03 | 0.78 | -0.21 |
| 2017 | 0.24 | 0.86 | -0.44 | 2.28 | -2.78 | 0.02 | -1.00 |
| 2018 | -0.03 | 1.66 | 0.26 | 0.23 | -4.84 | 0.62 | -0.36 |
| 2019 | 0.04 | 1.54 | 0.27 | -0.67 | -4.58 | 1.39 | 0.39 |
| 2020 | -0.05 | -0.10 | -0.84 | 0.76 | -1.60 | -0.45 | -1.01 |
| 2021 | -0.01 | 3.04 | 1.84 | 0.90 | -3.19 | 3.51 | 2.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 1.25

- Top 1% of name-days: 53% of the gross P&L (17% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.25 (return a year 1.44% against 1.45%).
- Against the market: long side 1.60% a year (Sharpe 0.71), short side -0.16% (Sharpe -0.07; positive = its names lagged the market); long share 111%. Raw: long 9.47%, short -8.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.67% | 0.80 | 0.33 |
| mid | 21% | 0.30% | 0.42 | 0.27 |
| high | 33% | 0.48% | 0.64 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| COP@2004-01-02 | COP | -0.049% | -3.4% | 2517 |
| VVI@2004-01-02 | VVI | -0.041% | -2.8% | 2490 |
| CMTL@2004-01-02 | CMTL | 0.039% | 2.7% | 1787 |
| RJF@2004-01-02 | RJF | 0.037% | 2.6% | 2517 |
| LNC@2004-01-02 | LNC | -0.036% | -2.5% | 2517 |
| SATS@2008-01-02 | SATS | -0.036% | -2.5% | 2517 |
| IMO@2004-01-02 | IMO | 0.036% | 2.5% | 2517 |
| AMTD@2004-01-02 |  | 0.036% | 2.5% | 2224 |
| AMKR@2004-01-02 | AMKR | 0.035% | 2.4% | 1605 |
| GCA@2005-09-23 | EVRI | 0.034% | 2.4% | 892 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-03-25 | KRFT@2012-10-02 | KRFT | 0.00491 | 35.6% | 0.1750% | 1.2% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | 0.00355 | -44.4% | -0.1578% | -1.1% |  |
| 2020-03-18 | VVI@2004-01-02 | VVI | 0.00463 | -33.4% | -0.1549% | -1.1% |  |
| 2014-06-03 | ENSG@2007-11-09 | ENSG | -0.00387 | -37.9% | 0.1466% | 1.0% |  |
| 2017-09-21 | CCC@2004-01-02 | CCC | 0.00235 | 62.1% | 0.1460% | 1.0% |  |
| 2012-04-09 | MOH@2004-01-02 | MOH | 0.00491 | -26.7% | -0.1312% | -0.9% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00156 | 83.0% | -0.1292% | -0.9% |  |
| 2013-08-08 | OWW@2007-07-20 | OWW | -0.00340 | 36.7% | -0.1247% | -0.9% |  |
| 2018-08-09 | TTGT@2007-05-17 | TTGT | 0.00720 | -16.9% | -0.1220% | -0.8% |  |
| 2020-10-08 | EV@2004-01-02 | EV | -0.00253 | 48.1% | -0.1217% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.92

- Top 1% of name-days: 29% of the gross P&L (11% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 1.15% against 1.14%).
- Against the market: long side 1.45% a year (Sharpe 0.62), short side -0.31% (Sharpe -0.14; positive = its names lagged the market); long share 127%. Raw: long 9.33%, short -8.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 0.73% | 0.82 | 0.34 |
| mid | 11% | 0.13% | 0.17 | 0.27 |
| high | 25% | 0.29% | 0.39 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DXPE@2004-01-02 | DXPE | -0.061% | -5.3% | 829 |
| VRTU@2007-08-03 |  | 0.052% | 4.5% | 971 |
| TNET@2014-03-27 | TNET | 0.048% | 4.2% | 931 |
| BRCD@2004-01-02 | BRCD | 0.046% | 4.0% | 876 |
| LXU@2004-01-02 | LXU | -0.045% | -4.0% | 641 |
| IPHS@2006-11-02 |  | -0.040% | -3.5% | 1194 |
| NXTM@2005-10-27 | NXTM | 0.040% | 3.5% | 919 |
| CW@2004-01-02 | CW | -0.040% | -3.5% | 2217 |
| MMS@2004-01-02 | MMS | -0.039% | -3.4% | 2337 |
| LECO@2004-01-02 | LECO | -0.039% | -3.4% | 2034 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | NMRK@2017-12-15 | NMRK | 0.00457 | 66.0% | 0.3018% | 2.6% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00267 | 84.2% | -0.2252% | -2.0% |  |
| 2017-09-21 | CCC@2004-01-02 | CCC | 0.00320 | 62.1% | 0.1990% | 1.7% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00297 | 62.9% | 0.1871% | 1.6% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | -0.00265 | 68.7% | -0.1818% | -1.6% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | -0.00260 | 69.6% | -0.1811% | -1.6% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | -0.00336 | -52.5% | 0.1767% | 1.5% |  |
| 2020-03-18 | NMRK@2017-12-15 | NMRK | 0.00378 | -45.4% | -0.1719% | -1.5% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | 0.00290 | 55.5% | 0.1606% | 1.4% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | 0.00285 | -54.7% | -0.1560% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.10 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **82,252**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
