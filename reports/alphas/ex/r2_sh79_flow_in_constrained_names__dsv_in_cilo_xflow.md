# r2_sh79_flow_in_constrained_names__dsv_in_cilo_xflow

SH79: abnormal short flow says more where shorting is costly; raw = -M_w(a) * (xr(CI) + 1), a = Z_63(q*) the abnormal FINRA short ratio (SH12; files through t-1), CI = SH77's constraint index known at t (weight 0.5 in the least to 1.5 in the most constrained stock); w = 10 unless stated; -M_10(Z_63(dsv)) inside the bottom third of CI without its flow component (gated).

Family SH, catalogue idea SH79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.33** |
| Sharpe, gross, unsmoothed | 1.24 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.22 / 1.09 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.35 / 1.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 40% / 16% / 4% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.54 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 2.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.07 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | 0.16% |
| daily turnover | 7.4% |
| cost-model cost a year | 1.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.44% / -0.11% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.33 | 1.17 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 1.24 | 1.12 |
| residual Sharpe after momentum and reversal | 1.22 | 1.12 |
| Sharpe, gross, returns clipped at ±30% | 1.35 | 1.20 |
| rank IC x 100 | 0.10 | 0.10 |
| IC t-stat | 2.54 | 2.38 |
| P&L t-stat, gross, unsmoothed | 4.07 | 3.51 |
| Sharpe, gross, best-net half-life | 1.20 | 0.96 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | -0.03 |
| best-net half-life | 20 | 20 |
| style R² | 0.07 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.33 | **1.22** | 0.02 | 0.04 | 0.02 |
| unsmoothed (h0) | 1.24 | 1.09 | 0.03 | 0.06 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.12 | -0.06 | -0.03 | 0.06 | -0.04 | 0.04 | -0.16 | 0.01 | 0.09 | -0.05 | -0.00 | 0.01 | -0.00 | 0.00 | 0.07 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.63 | 1.24 | -1.96% | 3.20% | 25.4% |
| 2 | -0.62 | 1.32 | -0.71% | 1.97% | 15.6% |
| 5 | -0.22 | 1.33 | -0.25% | 1.50% | 11.9% |
| 10 | 0.01 | 1.29 | 0.01% | 1.19% | 9.5% |
| 20 | 0.14 | 1.20 | 0.16% | 0.94% | 7.4% |
| 40 | 0.13 | 1.02 | 0.14% | 0.74% | 5.9% |
| 60 | 0.08 | 0.91 | 0.09% | 0.65% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.10 | 0.12 | 0.10 | 0.11 | 0.14 | 0.16 | 0.12 | 0.10 | 0.11 | 0.07 | 0.08 | 0.09 | 0.08 | 0.05 | 0.04 | 0.04 | 0.02 | 0.00 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 1.46 | -0.20 | 0.74 | -2.46 | 0.98 | -0.19 |
| 2013 | 0.23 | 2.60 | 0.58 | 1.96 | -2.10 | 2.87 | 1.50 |
| 2014 | 0.26 | 1.41 | -0.42 | 1.49 | -2.20 | 1.68 | 0.46 |
| 2015 | 0.05 | 0.84 | -0.91 | 0.83 | -2.18 | 0.95 | -0.23 |
| 2016 | -0.06 | 0.82 | -0.69 | 2.07 | -0.92 | 0.56 | -0.54 |
| 2017 | 0.07 | 1.92 | 0.19 | 2.30 | -1.25 | 0.50 | -0.66 |
| 2018 | -0.01 | 1.88 | 0.13 | 0.47 | -2.84 | 2.51 | 1.30 |
| 2019 | 0.23 | 1.36 | -0.17 | 0.01 | -2.80 | 1.28 | 0.19 |
| 2020 | 0.13 | 0.58 | -0.44 | 1.80 | 0.13 | -0.22 | -0.90 |
| 2021 | 0.00 | 1.45 | -0.03 | 1.00 | -1.77 | 2.51 | 1.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.33

- Top 1% of name-days: 40% of the gross P&L (16% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.35 (return a year 1.51% against 1.51%).
- Against the market: long side 1.48% a year (Sharpe 0.64), short side 0.01% (Sharpe 0.00; positive = its names lagged the market); long share 99%. Raw: long 9.37%, short -7.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 0.88% | 1.03 | 0.33 |
| mid | 18% | 0.27% | 0.39 | 0.26 |
| high | 24% | 0.36% | 0.48 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| COP@2004-01-02 | COP | -0.059% | -3.9% | 2517 |
| VRTU@2007-08-03 |  | 0.046% | 3.1% | 1322 |
| CAP@2007-05-16 |  | 0.042% | 2.8% | 988 |
| AMTD@2004-01-02 |  | 0.042% | 2.8% | 2224 |
| LNC@2004-01-02 | LNC | -0.041% | -2.7% | 2517 |
| MA@2006-05-25 | MA | 0.038% | 2.5% | 2517 |
| MLI@2004-01-02 | MLI | -0.037% | -2.4% | 2517 |
| AMKR@2004-01-02 | AMKR | 0.037% | 2.4% | 1602 |
| TRMB@2004-01-02 | TRMB | -0.035% | -2.3% | 2517 |
| FLS@2004-01-02 | FLS | 0.035% | 2.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00288 | 83.0% | -0.2392% | -1.6% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | 0.00272 | 66.0% | 0.1797% | 1.2% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | -0.00235 | 69.6% | -0.1635% | -1.1% |  |
| 2015-03-25 | KRFT@2012-10-02 | KRFT | 0.00422 | 35.6% | 0.1504% | 1.0% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00217 | 66.2% | -0.1434% | -1.0% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00144 | 92.6% | -0.1335% | -0.9% |  |
| 2013-01-31 | HHS@2004-01-02 | HHS | -0.00447 | 28.0% | -0.1251% | -0.8% |  |
| 2015-08-11 | ENV@2010-07-29 | ENV | -0.00350 | -35.0% | 0.1225% | 0.8% |  |
| 2020-03-24 | LACO@2004-01-02 | GDEN | -0.00236 | 51.8% | -0.1220% | -0.8% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00189 | 62.9% | 0.1192% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.24

- Top 1% of name-days: 34% of the gross P&L (11% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 1.30 (return a year 1.52% against 1.49%).
- Against the market: long side 1.43% a year (Sharpe 0.61), short side 0.04% (Sharpe 0.02; positive = its names lagged the market); long share 97%. Raw: long 9.32%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 70% | 1.05% | 1.20 | 0.34 |
| mid | 11% | 0.16% | 0.22 | 0.26 |
| high | 19% | 0.28% | 0.37 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRTU@2007-08-03 |  | 0.051% | 3.4% | 934 |
| COP@2004-01-02 | COP | -0.050% | -3.4% | 1829 |
| LNC@2004-01-02 | LNC | -0.042% | -2.8% | 1063 |
| NXTM@2005-10-27 | NXTM | 0.041% | 2.8% | 919 |
| AMTD@2004-01-02 | AMTD | 0.039% | 2.6% | 1504 |
| MMS@2004-01-02 | MMS | -0.039% | -2.6% | 2348 |
| SEM@2009-09-25 | SEM | 0.038% | 2.5% | 808 |
| LXU@2004-01-02 | LXU | -0.037% | -2.5% | 641 |
| TRMB@2004-01-02 | TRMB | -0.037% | -2.5% | 2191 |
| PEGA@2004-01-02 | PEGA | 0.037% | 2.4% | 1955 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | NMRK@2017-12-15 | NMRK | 0.00385 | 66.0% | 0.2543% | 1.7% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | -0.00331 | 69.6% | -0.2305% | -1.5% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00360 | 62.9% | 0.2265% | 1.5% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00256 | 84.2% | -0.2157% | -1.4% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | 0.00384 | -54.7% | -0.2099% | -1.4% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00189 | 92.6% | -0.1754% | -1.2% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | -0.00253 | 68.7% | -0.1740% | -1.2% |  |
| 2020-03-18 | NMRK@2017-12-15 | NMRK | 0.00325 | -45.4% | -0.1478% | -1.0% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | -0.00281 | -52.5% | 0.1477% | 1.0% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00220 | 66.2% | -0.1457% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.09 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **82,588**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
