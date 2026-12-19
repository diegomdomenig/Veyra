# r2_sh79_flow_in_constrained_names__in_cilo_xflow

SH79: abnormal short flow says more where shorting is costly; raw = -M_w(a) * (xr(CI) + 1), a = Z_63(q*) the abnormal FINRA short ratio (SH12; files through t-1), CI = SH77's constraint index known at t (weight 0.5 in the least to 1.5 in the most constrained stock); w = 10 unless stated; -M_10(a) inside the bottom third of CI built without its flow component (SH77 components 1, 2, 3 and 6: fails day count, fails level, threshold flag, short interest from 2018; gated).

Family SH, catalogue idea SH79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.25** |
| Sharpe, gross, unsmoothed | 1.20 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.12 / 1.02 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.26 / 1.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 46% / 17% / 4% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.66 |
| IC t-stat (Newey-West, 10 lags) | 2.06 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.92 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.10 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | 0.24% |
| daily turnover | 6.0% |
| cost-model cost a year | 1.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.42% / -0.18% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.25 | 0.97 |
| best-gross half-life | 10 | 2 |
| Sharpe, gross, unsmoothed | 1.20 | 0.96 |
| residual Sharpe after momentum and reversal | 1.12 | 0.86 |
| Sharpe, gross, returns clipped at ±30% | 1.26 | 1.01 |
| rank IC x 100 | 0.08 | 0.07 |
| IC t-stat | 2.06 | 1.64 |
| P&L t-stat, gross, unsmoothed | 3.92 | 3.12 |
| Sharpe, gross, best-net half-life | 1.10 | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.03 |
| best-net half-life | 40 | 60 |
| style R² | 0.09 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.25 | **1.12** | 0.02 | 0.05 | 0.03 |
| unsmoothed (h0) | 1.20 | 1.02 | 0.03 | 0.07 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.11 | -0.08 | -0.04 | 0.04 | -0.02 | 0.00 | -0.18 | -0.02 | 0.12 | -0.02 | 0.03 | 0.06 | 0.02 | -0.01 | 0.09 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.64 | 1.20 | -2.00% | 3.21% | 25.5% |
| 2 | -0.69 | 1.24 | -0.80% | 1.98% | 15.7% |
| 5 | -0.30 | 1.25 | -0.34% | 1.51% | 12.0% |
| 10 | -0.02 | 1.25 | -0.02% | 1.20% | 9.5% |
| 20 | 0.16 | 1.22 | 0.19% | 0.95% | 7.5% |
| 40 | 0.21 | 1.10 | 0.24% | 0.76% | 6.0% |
| 60 | 0.21 | 1.02 | 0.24% | 0.67% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.09 | 0.06 | 0.08 | 0.09 | 0.12 | 0.15 | 0.13 | 0.12 | 0.10 | 0.08 | 0.10 | 0.07 | 0.08 | 0.07 | 0.05 | 0.02 | -0.00 | 0.02 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 1.60 | 0.22 | 0.71 | -2.44 | 1.58 | 0.60 |
| 2013 | 0.24 | 2.50 | 0.75 | 1.57 | -2.53 | 2.19 | 0.97 |
| 2014 | 0.25 | 1.67 | 0.23 | 1.81 | -1.72 | 1.44 | 0.41 |
| 2015 | 0.05 | 0.48 | -0.95 | 0.80 | -2.23 | 0.74 | -0.22 |
| 2016 | -0.03 | 0.86 | -0.42 | 2.31 | -0.71 | 1.13 | 0.18 |
| 2017 | 0.12 | 1.40 | 0.06 | 2.28 | -1.16 | 0.03 | -0.92 |
| 2018 | -0.03 | 1.65 | 0.21 | 0.15 | -3.21 | 1.03 | 0.06 |
| 2019 | 0.17 | 1.75 | 0.45 | 0.19 | -2.50 | 1.31 | 0.38 |
| 2020 | 0.06 | -0.10 | -0.93 | 1.52 | -0.17 | -0.26 | -0.82 |
| 2021 | -0.00 | 2.07 | 0.84 | 1.05 | -1.67 | 3.34 | 2.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.25

- Top 1% of name-days: 46% of the gross P&L (17% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.26 (return a year 1.42% against 1.43%).
- Against the market: long side 1.49% a year (Sharpe 0.65), short side -0.07% (Sharpe -0.03; positive = its names lagged the market); long share 105%. Raw: long 9.37%, short -7.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 0.68% | 0.81 | 0.33 |
| mid | 26% | 0.37% | 0.52 | 0.27 |
| high | 26% | 0.37% | 0.50 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| COP@2004-01-02 | COP | -0.051% | -3.6% | 2517 |
| GCA@2005-09-23 | EVRI | 0.040% | 2.8% | 892 |
| AMTD@2004-01-02 |  | 0.039% | 2.8% | 2224 |
| LNC@2004-01-02 | LNC | -0.037% | -2.6% | 2517 |
| FLS@2004-01-02 | FLS | 0.036% | 2.5% | 2517 |
| IMO@2004-01-02 | IMO | 0.035% | 2.5% | 2517 |
| PMTC@2004-01-02 | PTC | 0.034% | 2.4% | 2517 |
| USM@2004-01-02 | USM | 0.034% | 2.4% | 2517 |
| VVI@2004-01-02 | VVI | -0.034% | -2.4% | 2490 |
| MLI@2004-01-02 | MLI | -0.033% | -2.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00250 | 83.0% | -0.2072% | -1.5% |  |
| 2015-03-25 | KRFT@2012-10-02 | KRFT | 0.00439 | 35.6% | 0.1564% | 1.1% |  |
| 2017-09-21 | CCC@2004-01-02 | CCC | 0.00225 | 62.1% | 0.1399% | 1.0% |  |
| 2020-10-08 | EV@2004-01-02 | EV | -0.00274 | 48.1% | -0.1319% | -0.9% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | 0.00295 | -44.4% | -0.1311% | -0.9% |  |
| 2020-03-18 | VVI@2004-01-02 | VVI | 0.00388 | -33.4% | -0.1299% | -0.9% |  |
| 2012-04-09 | MOH@2004-01-02 | MOH | 0.00473 | -26.7% | -0.1265% | -0.9% |  |
| 2021-01-05 | BPFH@2004-01-02 | BPFH | -0.00351 | 35.9% | -0.1260% | -0.9% |  |
| 2020-03-16 | GCA@2005-09-23 | EVRI | -0.00207 | -60.5% | 0.1256% | 0.9% |  |
| 2014-06-03 | ENSG@2007-11-09 | ENSG | -0.00325 | -37.9% | 0.1231% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.20

- Top 1% of name-days: 44% of the gross P&L (11% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 1.27 (return a year 1.49% against 1.46%).
- Against the market: long side 1.47% a year (Sharpe 0.63), short side -0.01% (Sharpe -0.01; positive = its names lagged the market); long share 101%. Raw: long 9.35%, short -7.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 75% | 1.10% | 1.27 | 0.34 |
| mid | 13% | 0.19% | 0.25 | 0.26 |
| high | 12% | 0.17% | 0.23 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| COP@2004-01-02 | COP | -0.049% | -3.4% | 1829 |
| VRTU@2007-08-03 |  | 0.047% | 3.2% | 973 |
| MSA@2004-01-02 | MSA | 0.041% | 2.8% | 1835 |
| NXTM@2005-10-27 | NXTM | 0.039% | 2.7% | 919 |
| AMTD@2004-01-02 | AMTD | 0.039% | 2.7% | 1504 |
| VVI@2004-01-02 | VVI | -0.039% | -2.7% | 1250 |
| LNC@2004-01-02 | LNC | -0.038% | -2.6% | 1063 |
| MMS@2004-01-02 | MMS | -0.038% | -2.6% | 2348 |
| MLI@2004-01-02 | MLI | -0.038% | -2.6% | 2280 |
| ENSG@2007-11-09 | ENSG | 0.037% | 2.5% | 1743 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00312 | 84.2% | -0.2626% | -1.8% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | 0.00370 | 66.0% | 0.2443% | 1.7% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00253 | 92.6% | -0.2339% | -1.6% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | -0.00318 | 69.6% | -0.2216% | -1.5% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | 0.00363 | -54.7% | -0.1987% | -1.4% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | -0.00285 | 68.7% | -0.1958% | -1.3% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00280 | 62.9% | 0.1762% | 1.2% |  |
| 2017-09-21 | CCC@2004-01-02 | CCC | 0.00278 | 62.1% | 0.1725% | 1.2% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | -0.00317 | -52.5% | 0.1664% | 1.1% |  |
| 2020-03-18 | NMRK@2017-12-15 | NMRK | 0.00318 | -45.4% | -0.1446% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.02 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **82,462**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
