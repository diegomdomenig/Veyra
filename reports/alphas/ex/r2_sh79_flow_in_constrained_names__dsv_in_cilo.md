# r2_sh79_flow_in_constrained_names__dsv_in_cilo

SH79: abnormal short flow says more where shorting is costly; raw = -M_w(a) * (xr(CI) + 1), a = Z_63(q*) the abnormal FINRA short ratio (SH12; files through t-1), CI = SH77's constraint index known at t (weight 0.5 in the least to 1.5 in the most constrained stock); w = 10 unless stated; -M_10(Z_63(dsv)) (retail facilitation removed) inside CI's bottom third only (gated; the market-maker clause).

Family SH, catalogue idea SH79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.34** |
| Sharpe, gross, unsmoothed | 1.21 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.23 / 1.06 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.36 / 1.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 42% / 16% / 5% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.88 |
| IC t-stat (Newey-West, 10 lags) | 2.72 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 2.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.99 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | 0.15% |
| daily turnover | 7.5% |
| cost-model cost a year | 1.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.43% / -0.11% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.34 | 1.17 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 1.21 | 1.11 |
| residual Sharpe after momentum and reversal | 1.23 | 1.13 |
| Sharpe, gross, returns clipped at ±30% | 1.36 | 1.20 |
| rank IC x 100 | 0.11 | 0.11 |
| IC t-stat | 2.72 | 2.55 |
| P&L t-stat, gross, unsmoothed | 3.99 | 3.46 |
| Sharpe, gross, best-net half-life | 1.19 | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | -0.04 |
| best-net half-life | 20 | 20 |
| style R² | 0.07 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.34 | **1.23** | 0.02 | 0.03 | 0.02 |
| unsmoothed (h0) | 1.21 | 1.06 | 0.02 | 0.05 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.12 | -0.06 | -0.03 | 0.06 | -0.04 | 0.04 | -0.16 | 0.01 | 0.09 | -0.04 | -0.00 | 0.02 | -0.01 | -0.00 | 0.07 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.66 | 1.21 | -1.99% | 3.20% | 25.4% |
| 2 | -0.63 | 1.32 | -0.72% | 1.97% | 15.6% |
| 5 | -0.22 | 1.34 | -0.25% | 1.51% | 11.9% |
| 10 | 0.01 | 1.29 | 0.01% | 1.19% | 9.5% |
| 20 | 0.13 | 1.19 | 0.15% | 0.94% | 7.5% |
| 40 | 0.10 | 0.99 | 0.11% | 0.74% | 5.9% |
| 60 | 0.04 | 0.86 | 0.05% | 0.65% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.10 | 0.12 | 0.10 | 0.12 | 0.14 | 0.16 | 0.12 | 0.10 | 0.11 | 0.07 | 0.08 | 0.09 | 0.08 | 0.04 | 0.04 | 0.04 | 0.01 | 0.01 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 1.49 | -0.17 | 0.70 | -2.50 | 1.00 | -0.17 |
| 2013 | 0.24 | 2.62 | 0.60 | 1.91 | -2.16 | 2.87 | 1.50 |
| 2014 | 0.26 | 1.37 | -0.47 | 1.41 | -2.27 | 1.65 | 0.43 |
| 2015 | 0.05 | 0.85 | -0.90 | 0.81 | -2.21 | 0.96 | -0.22 |
| 2016 | -0.06 | 0.83 | -0.68 | 2.09 | -0.91 | 0.56 | -0.54 |
| 2017 | 0.07 | 1.93 | 0.20 | 2.30 | -1.25 | 0.51 | -0.66 |
| 2018 | 0.01 | 1.91 | 0.15 | 0.36 | -2.93 | 2.51 | 1.29 |
| 2019 | 0.25 | 1.37 | -0.16 | 0.06 | -2.75 | 1.29 | 0.21 |
| 2020 | 0.15 | 0.61 | -0.43 | 1.77 | 0.10 | -0.25 | -0.92 |
| 2021 | 0.01 | 1.43 | -0.07 | 0.96 | -1.85 | 2.50 | 1.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.34

- Top 1% of name-days: 42% of the gross P&L (16% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.36 (return a year 1.51% against 1.51%).
- Against the market: long side 1.46% a year (Sharpe 0.63), short side 0.03% (Sharpe 0.01; positive = its names lagged the market); long share 98%. Raw: long 9.35%, short -7.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 0.87% | 1.03 | 0.33 |
| mid | 19% | 0.28% | 0.40 | 0.26 |
| high | 23% | 0.35% | 0.47 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| COP@2004-01-02 | COP | -0.060% | -3.9% | 2517 |
| VRTU@2007-08-03 |  | 0.046% | 3.0% | 1322 |
| AMTD@2004-01-02 |  | 0.044% | 2.9% | 2224 |
| CAP@2007-05-16 |  | 0.042% | 2.8% | 988 |
| LNC@2004-01-02 | LNC | -0.041% | -2.7% | 2517 |
| MA@2006-05-25 | MA | 0.038% | 2.5% | 2517 |
| MLI@2004-01-02 | MLI | -0.037% | -2.5% | 2517 |
| AMKR@2004-01-02 | AMKR | 0.037% | 2.4% | 1602 |
| ENSG@2007-11-09 | ENSG | 0.036% | 2.4% | 2512 |
| TRMB@2004-01-02 | TRMB | -0.035% | -2.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00288 | 83.0% | -0.2391% | -1.6% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | 0.00273 | 66.0% | 0.1804% | 1.2% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | -0.00223 | 69.6% | -0.1551% | -1.0% |  |
| 2015-03-25 | KRFT@2012-10-02 | KRFT | 0.00422 | 35.6% | 0.1504% | 1.0% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00214 | 66.2% | -0.1414% | -0.9% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00146 | 92.6% | -0.1348% | -0.9% |  |
| 2013-01-31 | HHS@2004-01-02 | HHS | -0.00448 | 28.0% | -0.1252% | -0.8% |  |
| 2020-03-24 | LACO@2004-01-02 | GDEN | -0.00239 | 51.8% | -0.1235% | -0.8% |  |
| 2015-08-11 | ENV@2010-07-29 | ENV | -0.00350 | -35.0% | 0.1225% | 0.8% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00190 | 62.9% | 0.1194% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.21

- Top 1% of name-days: 36% of the gross P&L (11% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.27 (return a year 1.49% against 1.46%).
- Against the market: long side 1.40% a year (Sharpe 0.60), short side 0.03% (Sharpe 0.01; positive = its names lagged the market); long share 98%. Raw: long 9.29%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | 1.05% | 1.20 | 0.34 |
| mid | 11% | 0.16% | 0.22 | 0.26 |
| high | 17% | 0.25% | 0.33 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRTU@2007-08-03 |  | 0.051% | 3.5% | 934 |
| COP@2004-01-02 | COP | -0.050% | -3.5% | 1829 |
| LNC@2004-01-02 | LNC | -0.043% | -3.0% | 1068 |
| NXTM@2005-10-27 | NXTM | 0.041% | 2.8% | 919 |
| LRN@2007-12-13 | LRN | -0.039% | -2.6% | 953 |
| ENSG@2007-11-09 | ENSG | 0.038% | 2.6% | 1754 |
| AMTD@2004-01-02 | AMTD | 0.038% | 2.6% | 1501 |
| SEM@2009-09-25 | SEM | 0.038% | 2.6% | 788 |
| MMS@2004-01-02 | MMS | -0.038% | -2.6% | 2337 |
| TRMB@2004-01-02 | TRMB | -0.038% | -2.6% | 2191 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | NMRK@2017-12-15 | NMRK | 0.00384 | 66.0% | 0.2536% | 1.7% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00359 | 62.9% | 0.2263% | 1.6% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | -0.00315 | 69.6% | -0.2194% | -1.5% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00255 | 84.2% | -0.2143% | -1.5% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | 0.00384 | -54.7% | -0.2102% | -1.4% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00193 | 92.6% | -0.1792% | -1.2% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | -0.00246 | 68.7% | -0.1687% | -1.2% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | -0.00307 | -52.5% | 0.1614% | 1.1% |  |
| 2020-03-18 | NMRK@2017-12-15 | NMRK | 0.00325 | -45.4% | -0.1475% | -1.0% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00220 | 66.2% | -0.1454% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.09 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **82,336**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
