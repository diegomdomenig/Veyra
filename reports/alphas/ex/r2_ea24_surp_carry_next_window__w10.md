# r2_ea24_surp_carry_next_window__w10

EA24: the latest release's surprise held only in the expected window of the next release, from X - k to X + 10 sessions until a release is known (X: the next fiscal quarter's release date a year earlier + 364 days); own-history scales only; EA1's SZ in W(10), ranked.

Family EA, catalogue idea EA24; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.34 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.33 / 0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -121% / 15% / -85% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.55 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0026 / 1.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -0.03% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.24% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / -0.25% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.40 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.07 | 0.21 |
| residual Sharpe after momentum and reversal | 0.34 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.43 |
| rank IC x 100 | 0.08 | 0.16 |
| IC t-stat | 1.55 | 2.67 |
| P&L t-stat, gross, unsmoothed | 0.23 | 0.70 |
| Sharpe, gross, best-net half-life | 0.35 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | 0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.35 | **0.34** | 0.12 | -0.05 | 0.12 |
| unsmoothed (h0) | 0.07 | 0.12 | 0.01 | -0.15 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.13 | -0.14 | 0.07 | -0.01 | -0.09 | 0.27 | 0.11 | 0.10 | 0.11 | -0.16 | -0.14 | 0.02 | -0.08 | 0.09 | 0.15 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | 0.07 | -4.19% | 4.51% | 35.8% |
| 2 | -0.47 | -0.01 | -2.72% | 2.47% | 19.6% |
| 5 | -0.63 | -0.10 | -1.86% | 1.36% | 10.8% |
| 10 | -0.49 | 0.08 | -0.90% | 0.84% | 6.6% |
| 20 | -0.28 | 0.21 | -0.45% | 0.59% | 4.7% |
| 40 | -0.09 | 0.32 | -0.15% | 0.45% | 3.6% |
| 60 | -0.02 | 0.35 | -0.03% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.10 | 0.07 | 0.07 | 0.04 | 0.03 | 0.01 | 0.01 | -0.03 | 0.02 | 0.05 | 0.08 | 0.09 | 0.10 | 0.09 | 0.17 | 0.17 | 0.21 | 0.17 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.03 | -1.60 | -1.78 | -1.33 | -1.83 | -1.60 | -1.78 |
| 2014 | 0.15 | 1.68 | 1.09 | 0.60 | -0.25 | 1.68 | 1.09 |
| 2015 | 0.11 | 1.36 | 0.89 | -0.64 | -1.29 | 1.36 | 0.89 |
| 2016 | -0.10 | -1.57 | -2.00 | -1.43 | -2.15 | -1.57 | -2.00 |
| 2017 | 0.20 | 0.67 | 0.23 | -0.17 | -0.94 | 0.67 | 0.23 |
| 2018 | -0.10 | 1.16 | 0.66 | -1.12 | -1.76 | 1.16 | 0.66 |
| 2019 | -0.12 | -0.50 | -1.01 | 2.34 | 1.71 | -0.50 | -1.01 |
| 2020 | 0.14 | 1.00 | 0.60 | 0.28 | -0.27 | 1.00 | 0.60 |
| 2021 | 0.40 | 2.41 | 2.06 | 1.18 | 0.49 | 2.41 | 2.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.35

- Top 1% of name-days: -121% of the gross P&L (15% of the absolute contributions); top 10 names: -85%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.53% against 0.57%).
- Against the market: long side 0.81% a year (Sharpe 0.69), short side -0.25% (Sharpe -0.22; positive = its names lagged the market); long share 144%. Raw: long 6.68%, short -6.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 126% | 0.72% | 0.79 | 0.27 |
| mid | 9% | 0.05% | 0.05 | 0.28 |
| high | -35% | -0.20% | -0.26 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MW@2004-01-02 | TLRD | -0.205% | -35.8% | 1524 |
| GPN@2004-01-02 | GPN | -0.144% | -25.1% | 2091 |
| RHAT@2004-01-02 |  | -0.113% | -19.6% | 1483 |
| STMP@2004-01-02 |  | 0.065% | 11.4% | 2029 |
| DBRN@2004-01-02 | ASNA | -0.050% | -8.7% | 834 |
| CPE@2004-01-02 | CPE | 0.044% | 7.7% | 1405 |
| LNN@2004-01-02 | LNN | -0.043% | -7.6% | 2082 |
| CMTL@2004-01-02 | CMTL | 0.043% | 7.5% | 2092 |
| LPSN@2004-01-02 | LPSN | -0.042% | -7.3% | 2063 |
| THO@2004-01-02 | THO | -0.042% | -7.2% | 2092 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-09-12 | MW@2004-01-02 | MW | 0.17711 | -12.1% | -2.1425% | -37.4% |  |
| 2013-10-02 | GPN@2004-01-02 | GPN | -0.10454 | 11.4% | -1.1939% | -20.8% |  |
| 2013-09-24 | RHAT@2004-01-02 | RHT | 0.08231 | -11.7% | -0.9641% | -16.8% |  |
| 2013-09-18 | PKE@2004-01-02 | PKE | -0.14261 | 5.2% | -0.7439% | -13.0% |  |
| 2013-09-25 | DBRN@2004-01-02 | ASNA | -0.02730 | 15.8% | -0.4318% | -7.5% |  |
| 2013-09-25 | AIR@2004-01-02 | AIR | 0.04554 | -9.3% | -0.4215% | -7.3% |  |
| 2013-10-04 | CMTL@2004-01-02 | CMTL | 0.05285 | 7.0% | 0.3686% | 6.4% |  |
| 2013-09-18 | ADBE@2004-01-02 | ADBE | 0.03863 | 9.2% | 0.3563% | 6.2% |  |
| 2013-09-12 | PKE@2004-01-02 | PKE | -0.14471 | -2.1% | 0.3053% | 5.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00152 | 193.5% | 0.2932% | 5.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.07

- Top 1% of name-days: -70% of the gross P&L (33% of the absolute contributions); top 10 names: 134%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.38% against 0.52%).
- Against the market: long side 1.16% a year (Sharpe 0.19), short side -0.67% (Sharpe -0.11; positive = its names lagged the market); long share 240%. Raw: long 6.38%, short -5.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 245% | 1.27% | 0.24 | 0.26 |
| mid | 241% | 1.25% | 0.26 | 0.25 |
| high | -386% | -2.00% | -0.50 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MLHR@2004-01-02 | MLKN | 0.688% | 132.6% | 274 |
| SCS@2004-01-02 | SCS | -0.652% | -125.7% | 297 |
| RAD@2004-01-02 | RAD | 0.563% | 108.6% | 187 |
| SFIX@2017-11-17 | SFIX | -0.540% | -104.1% | 96 |
| VNCE@2013-11-22 | VNCE | -0.493% | -95.1% | 23 |
| CLDR@2017-04-28 | CLDR | 0.453% | 87.3% | 116 |
| METH@2004-01-09 | MEI | -0.414% | -79.7% | 361 |
| ZQK@2004-01-02 | ZQK | 0.387% | 74.6% | 25 |
| GIII@2004-01-02 | GIII | 0.358% | 69.0% | 331 |
| PLCE@2004-01-02 | PLCE | 0.344% | 66.4% | 334 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-09-04 | VNCE@2013-11-22 | VNCE | 0.09530 | -43.5% | -4.1429% | -80.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.03090 | 124.5% | -3.8468% | -74.3% |  |
| 2014-06-03 | ZQK@2004-01-02 | ZQK | -0.08040 | -41.1% | 3.3049% | 63.8% |  |
| 2018-09-07 | KFY@2004-01-02 | KFY | 0.11685 | -23.4% | -2.7400% | -52.9% |  |
| 2020-09-17 | MLHR@2004-01-02 | MLHR | 0.08138 | 33.5% | 2.7243% | 52.6% |  |
| 2019-06-06 | CLDR@2017-04-28 | CLDR | -0.06455 | -40.8% | 2.6335% | 50.8% |  |
| 2019-03-27 | SCVL@2004-01-02 | SCVL | 0.10967 | 22.4% | 2.4539% | 47.4% |  |
| 2021-09-24 | PRGS@2004-01-02 | PRGS | 0.15812 | 14.9% | 2.3575% | 45.5% |  |
| 2019-12-19 | CAG@2004-01-02 | CAG | 0.14845 | 15.9% | 2.3557% | 45.5% |  |
| 2017-06-08 | CMTL@2004-01-02 | CMTL | 0.11837 | 18.6% | 2.2016% | 42.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.05 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **61,588**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
