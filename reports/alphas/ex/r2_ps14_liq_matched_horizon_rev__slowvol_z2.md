# r2_ps14_liq_matched_horizon_rev__slowvol_z2

-Z_2 to t-1 only in the third with the lowest volatility.

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.15** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.91 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.15 / 0.89 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 72% / 17% / 4% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.24 |
| IC t-stat (Newey-West, 10 lags) | 0.69 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 0.87 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.53 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.05 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | -0.58% |
| daily turnover | 10.4% |
| cost-model cost a year | 2.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / 0.10% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.15 | 0.90 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.88 | 0.59 |
| residual Sharpe after momentum and reversal | 0.91 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 1.15 | 0.90 |
| rank IC x 100 | 0.04 | 0.09 |
| IC t-stat | 0.69 | 1.07 |
| P&L t-stat, gross, unsmoothed | 2.53 | 1.82 |
| Sharpe, gross, best-net half-life | 0.42 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.64 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.15 | **0.91** | -0.03 | 0.49 | 0.65 |
| unsmoothed (h0) | 0.88 | 0.50 | -0.01 | 0.39 | 0.45 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.24 | -0.13 | -0.11 | 0.09 | 0.15 | -0.65 | -0.33 | -0.28 | -0.22 | 0.31 | 0.35 | 0.29 | 0.26 | -0.21 | 0.64 | -0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.92 | 0.88 | -10.66% | 12.32% | 97.8% |
| 2 | -2.05 | 1.15 | -4.73% | 7.12% | 56.5% |
| 5 | -1.13 | 1.02 | -2.64% | 4.77% | 37.9% |
| 10 | -0.64 | 0.92 | -1.48% | 3.38% | 26.8% |
| 20 | -0.36 | 0.76 | -0.83% | 2.34% | 18.5% |
| 40 | -0.26 | 0.55 | -0.60% | 1.61% | 12.8% |
| 60 | -0.25 | 0.42 | -0.58% | 1.31% | 10.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.13 | 0.07 | -0.04 | 0.01 | -0.00 | 0.02 | -0.08 | -0.05 | 0.04 | 0.09 | 0.07 | -0.02 | -0.07 | 0.03 | 0.06 | 0.06 | -0.02 | -0.08 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 2.41 | -3.64 | 3.18 | -8.04 | 2.45 | 1.38 |
| 2013 | 0.09 | 2.80 | -4.51 | 2.32 | -11.43 | 1.01 | -0.20 |
| 2014 | 0.24 | 0.05 | -4.93 | 0.40 | -8.57 | 0.72 | -0.53 |
| 2015 | 0.11 | 1.44 | -3.63 | 1.51 | -8.13 | -1.54 | -2.25 |
| 2016 | -0.05 | 0.17 | -4.57 | 0.36 | -8.19 | 1.22 | 0.30 |
| 2017 | 0.07 | 0.81 | -4.57 | 1.02 | -9.24 | -0.38 | -1.29 |
| 2018 | -0.08 | 1.22 | -3.29 | -0.04 | -8.06 | -0.56 | -1.27 |
| 2019 | -0.21 | 0.74 | -4.32 | -0.80 | -9.88 | 1.56 | 0.78 |
| 2020 | 0.29 | 2.29 | 0.96 | 2.06 | -0.30 | 0.52 | 0.20 |
| 2021 | -0.32 | 0.51 | -2.65 | -0.41 | -6.88 | 0.51 | -0.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.15

- Top 1% of name-days: 72% of the gross P&L (17% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.15 (return a year 2.65% against 2.65%).
- Against the market: long side 1.75% a year (Sharpe 0.63), short side 0.91% (Sharpe 0.28; positive = its names lagged the market); long share 66%. Raw: long 9.62%, short -6.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.42% | 0.42 | 0.27 |
| mid | 36% | 0.95% | 0.85 | 0.33 |
| high | 48% | 1.27% | 1.04 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMG@2004-01-02 | AMG | 0.054% | 2.1% | 2517 |
| ASBC@2004-01-02 | ASB | 0.053% | 2.0% | 2517 |
| WYNw@2006-07-19 | TNL | 0.046% | 1.7% | 2517 |
| GBCI@2004-01-02 | GBCI | -0.040% | -1.5% | 2517 |
| MORN@2005-05-03 | MORN | -0.040% | -1.5% | 2517 |
| PBCT@2007-05-14 | PBCT | 0.040% | 1.5% | 2517 |
| SFBS@2014-05-14 | SFBS | -0.036% | -1.4% | 1482 |
| CAI@2004-01-02 | CACI | -0.036% | -1.4% | 2517 |
| CMI@2004-01-02 | CMI | 0.035% | 1.3% | 2517 |
| FULT@2004-01-02 | FULT | 0.035% | 1.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-05-25 | CSC@2004-01-02 | CSC | -0.00375 | 42.1% | -0.1579% | -0.6% |  |
| 2020-05-14 | ALLO@2018-10-11 | ALLO | -0.00380 | 36.0% | -0.1367% | -0.5% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00273 | 47.2% | -0.1290% | -0.5% |  |
| 2017-12-01 | EGBN@2004-01-02 | EGBN | 0.00515 | -24.5% | -0.1260% | -0.5% |  |
| 2019-10-01 | AMTD@2004-01-02 | AMTD | 0.00476 | -25.8% | -0.1225% | -0.5% |  |
| 2020-03-18 | IBOC@2004-01-02 | IBOC | -0.00351 | -32.8% | 0.1154% | 0.4% |  |
| 2016-02-12 | LPLA@2010-11-18 | LPLA | 0.00329 | -34.7% | -0.1142% | -0.4% |  |
| 2013-12-30 | PZZA@2004-01-02 | PZZA | -0.00234 | -48.9% | 0.1142% | 0.4% |  |
| 2020-03-19 | CASH@2005-01-12 | CASH | 0.00351 | 32.4% | 0.1139% | 0.4% |  |
| 2020-05-07 | TWLO@2016-06-23 | TWLO | -0.00284 | 39.6% | -0.1123% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.88

- Top 1% of name-days: 51% of the gross P&L (11% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 1.91% against 1.91%).
- Against the market: long side 1.31% a year (Sharpe 0.46), short side 0.61% (Sharpe 0.19; positive = its names lagged the market); long share 68%. Raw: long 9.18%, short -7.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.74% | 0.72 | 0.27 |
| mid | 23% | 0.45% | 0.40 | 0.33 |
| high | 38% | 0.73% | 0.64 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBCT@2007-05-14 | PBCT | 0.052% | 2.7% | 2411 |
| WERN@2004-01-02 | WERN | 0.049% | 2.5% | 2395 |
| MORN@2005-05-03 | MORN | -0.044% | -2.3% | 1605 |
| KAMNA@2004-01-02 | KAMN | 0.043% | 2.2% | 1859 |
| NSC@2004-01-02 | NSC | 0.042% | 2.2% | 2427 |
| RF@2004-01-02 | RF | -0.039% | -2.0% | 2247 |
| AMG@2004-01-02 | AMG | 0.038% | 2.0% | 2022 |
| CFG@2014-09-24 | CFG | -0.036% | -1.9% | 1456 |
| MFC@2004-01-02 | MFC | 0.036% | 1.9% | 1836 |
| HMN@2004-01-02 | HMN | 0.034% | 1.8% | 2172 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-10 | ECPG@2004-01-02 | ECPG | 0.00529 | 34.6% | 0.1831% | 1.0% |  |
| 2020-03-09 | FANG@2012-10-12 | FANG | 0.00364 | -44.6% | -0.1626% | -0.9% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00273 | 47.2% | -0.1289% | -0.7% |  |
| 2012-09-04 | MRX@2004-01-02 | MRX | 0.00334 | 38.3% | 0.1279% | 0.7% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | 0.00181 | 69.6% | 0.1261% | 0.7% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00186 | 65.8% | 0.1226% | 0.6% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | -0.00327 | -37.4% | 0.1224% | 0.6% |  |
| 2020-03-09 | HBHC@2004-01-02 | HWC | -0.00508 | -23.9% | 0.1213% | 0.6% |  |
| 2013-12-30 | PZZA@2004-01-02 | PZZA | -0.00245 | -48.9% | 0.1200% | 0.6% |  |
| 2015-11-17 | ARG@2004-01-02 | ARG | -0.00408 | 29.4% | -0.1197% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.00 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **11,006**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
