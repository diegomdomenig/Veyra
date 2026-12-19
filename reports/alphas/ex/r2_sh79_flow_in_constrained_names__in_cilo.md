# r2_sh79_flow_in_constrained_names__in_cilo

SH79: abnormal short flow says more where shorting is costly; raw = -M_w(a) * (xr(CI) + 1), a = Z_63(q*) the abnormal FINRA short ratio (SH12; files through t-1), CI = SH77's constraint index known at t (weight 0.5 in the least to 1.5 in the most constrained stock); w = 10 unless stated; -M_10(a) inside CI's bottom third only (gated; doubt test).

Family SH, catalogue idea SH79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.26** |
| Sharpe, gross, unsmoothed | 1.19 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.13 / 1.01 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.28 / 1.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 17% / 9% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.66 |
| IC t-stat (Newey-West, 10 lags) | 2.08 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.88 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.05 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.29 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | 0.19% |
| daily turnover | 6.0% |
| cost-model cost a year | 1.47% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.40% / -0.22% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.26 | 0.98 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 1.19 | 0.97 |
| residual Sharpe after momentum and reversal | 1.13 | 0.88 |
| Sharpe, gross, returns clipped at ±30% | 1.28 | 1.02 |
| rank IC x 100 | 0.08 | 0.07 |
| IC t-stat | 2.08 | 1.72 |
| P&L t-stat, gross, unsmoothed | 3.88 | 3.13 |
| Sharpe, gross, best-net half-life | 1.05 | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | -0.03 |
| best-net half-life | 40 | 40 |
| style R² | 0.08 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.26 | **1.13** | 0.02 | 0.04 | 0.03 |
| unsmoothed (h0) | 1.19 | 1.01 | 0.03 | 0.07 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.11 | -0.07 | -0.05 | 0.04 | -0.01 | -0.00 | -0.18 | -0.03 | 0.12 | -0.02 | 0.03 | 0.07 | 0.02 | -0.02 | 0.08 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.66 | 1.19 | -2.02% | 3.21% | 25.5% |
| 2 | -0.70 | 1.24 | -0.80% | 1.98% | 15.7% |
| 5 | -0.29 | 1.26 | -0.33% | 1.52% | 12.0% |
| 10 | -0.02 | 1.26 | -0.03% | 1.20% | 9.5% |
| 20 | 0.14 | 1.20 | 0.16% | 0.95% | 7.5% |
| 40 | 0.16 | 1.05 | 0.19% | 0.76% | 6.0% |
| 60 | 0.14 | 0.94 | 0.16% | 0.67% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.09 | 0.07 | 0.08 | 0.09 | 0.12 | 0.14 | 0.13 | 0.11 | 0.09 | 0.08 | 0.08 | 0.07 | 0.07 | 0.05 | 0.05 | 0.01 | -0.00 | 0.03 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 1.52 | -0.15 | 0.70 | -2.45 | 1.59 | 0.60 |
| 2013 | 0.23 | 2.18 | 0.06 | 1.51 | -2.61 | 2.11 | 0.88 |
| 2014 | 0.23 | 1.55 | -0.19 | 1.68 | -1.85 | 1.45 | 0.42 |
| 2015 | 0.06 | 0.59 | -1.17 | 0.83 | -2.21 | 0.68 | -0.29 |
| 2016 | -0.04 | 1.03 | -0.48 | 2.28 | -0.75 | 0.97 | 0.02 |
| 2017 | 0.12 | 2.01 | 0.34 | 2.28 | -1.16 | 0.03 | -0.93 |
| 2018 | -0.03 | 1.20 | -0.54 | 0.09 | -3.26 | 1.06 | 0.08 |
| 2019 | 0.18 | 1.69 | 0.13 | 0.26 | -2.44 | 1.34 | 0.41 |
| 2020 | 0.08 | 0.29 | -0.75 | 1.54 | -0.15 | -0.36 | -0.92 |
| 2021 | 0.01 | 1.49 | 0.01 | 1.03 | -1.72 | 3.30 | 2.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.26

- Top 1% of name-days: 50% of the gross P&L (17% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.28 (return a year 1.44% against 1.43%).
- Against the market: long side 1.45% a year (Sharpe 0.63), short side -0.03% (Sharpe -0.01; positive = its names lagged the market); long share 102%. Raw: long 9.34%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 0.87% | 1.03 | 0.33 |
| mid | 22% | 0.32% | 0.43 | 0.26 |
| high | 17% | 0.25% | 0.33 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| COP@2004-01-02 | COP | -0.057% | -4.0% | 2517 |
| AMTD@2004-01-02 |  | 0.045% | 3.1% | 2224 |
| VRTU@2007-08-03 |  | 0.040% | 2.8% | 1361 |
| MLI@2004-01-02 | MLI | -0.039% | -2.7% | 2517 |
| LNC@2004-01-02 | LNC | -0.039% | -2.7% | 2517 |
| GCA@2005-09-23 | EVRI | 0.038% | 2.7% | 892 |
| CAP@2007-05-16 |  | 0.037% | 2.6% | 1027 |
| ENSG@2007-11-09 | ENSG | 0.037% | 2.6% | 2512 |
| MSA@2004-01-02 | MSA | 0.035% | 2.5% | 2517 |
| MORN@2005-05-03 | MORN | 0.035% | 2.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00289 | 83.0% | -0.2394% | -1.7% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00203 | 92.6% | -0.1878% | -1.3% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | 0.00260 | 66.0% | 0.1718% | 1.2% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | -0.00235 | 69.6% | -0.1634% | -1.1% |  |
| 2015-03-25 | KRFT@2012-10-02 | KRFT | 0.00399 | 35.6% | 0.1421% | 1.0% |  |
| 2020-10-08 | EV@2004-01-02 | EV | -0.00279 | 48.1% | -0.1342% | -0.9% |  |
| 2017-09-21 | CCC@2004-01-02 | CCC | 0.00215 | 62.1% | 0.1336% | 0.9% |  |
| 2013-01-31 | HHS@2004-01-02 | HHS | -0.00449 | 28.0% | -0.1256% | -0.9% |  |
| 2012-02-10 | CIE@2009-12-16 | CIE | 0.00366 | 32.6% | 0.1191% | 0.8% |  |
| 2015-08-11 | ENV@2010-07-29 | ENV | -0.00334 | -35.0% | 0.1168% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.19

- Top 1% of name-days: 43% of the gross P&L (11% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 1.25 (return a year 1.48% against 1.45%).
- Against the market: long side 1.46% a year (Sharpe 0.62), short side -0.02% (Sharpe -0.01; positive = its names lagged the market); long share 102%. Raw: long 9.34%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 77% | 1.11% | 1.28 | 0.34 |
| mid | 14% | 0.20% | 0.27 | 0.26 |
| high | 9% | 0.14% | 0.18 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| COP@2004-01-02 | COP | -0.049% | -3.4% | 1829 |
| VRTU@2007-08-03 |  | 0.048% | 3.3% | 973 |
| MSA@2004-01-02 | MSA | 0.041% | 2.8% | 1848 |
| ENSG@2007-11-09 | ENSG | 0.040% | 2.8% | 1754 |
| NXTM@2005-10-27 | NXTM | 0.039% | 2.7% | 919 |
| LNC@2004-01-02 | LNC | -0.039% | -2.7% | 1068 |
| AMTD@2004-01-02 | AMTD | 0.039% | 2.7% | 1501 |
| MLI@2004-01-02 | MLI | -0.038% | -2.6% | 2280 |
| VVI@2004-01-02 | VVI | -0.037% | -2.6% | 1257 |
| MMS@2004-01-02 | MMS | -0.037% | -2.6% | 2337 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00311 | 84.2% | -0.2615% | -1.8% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | 0.00369 | 66.0% | 0.2439% | 1.7% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00257 | 92.6% | -0.2379% | -1.6% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | -0.00303 | 69.6% | -0.2109% | -1.5% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | 0.00367 | -54.7% | -0.2006% | -1.4% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | -0.00286 | 68.7% | -0.1964% | -1.4% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00280 | 62.9% | 0.1764% | 1.2% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | -0.00335 | -52.5% | 0.1759% | 1.2% |  |
| 2017-09-21 | CCC@2004-01-02 | CCC | 0.00278 | 62.1% | 0.1725% | 1.2% |  |
| 2020-03-18 | NMRK@2017-12-15 | NMRK | 0.00318 | -45.4% | -0.1442% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.02 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **81,853**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
