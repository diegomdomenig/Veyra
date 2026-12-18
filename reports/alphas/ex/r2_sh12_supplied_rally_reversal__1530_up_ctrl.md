# r2_sh12_supplied_rally_reversal__1530_up_ctrl

SH12: a rise that short sellers leaned against reverses; raw = -up * A, up = max(RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (q* = logit SV/TV minus its daily median, against the stock's previous 63 sessions); 0 where RR_w <= 0; FINRA files and bars through t-1; Control: -max(z1530, 0) alone, z1530 = industry-relative return from the close of t-1 to 15:30 of t over sigma; same names as __1530 (0 for the fallers), z transform.

Family SH, catalogue idea SH12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.98** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.63 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.07 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 2% / 14% / -10% |
| rank IC (1 session ahead), mean | 0.0066 |
| IC information ratio, annualised | 1.77 |
| IC t-stat (Newey-West, 10 lags) | 4.29 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 50% |
| event IC (scored names only), mean / t-stat | 0.0079 / 6.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.26 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.68 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -1.07 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 14.1% |
| cost-model cost a year | 4.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.95% / 0.81% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.70.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.98 | 0.56 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.83 | 0.38 |
| residual Sharpe after momentum and reversal | 0.63 | 0.07 |
| Sharpe, gross, returns clipped at ±30% | 1.07 | 0.60 |
| rank IC x 100 | 0.66 | 0.59 |
| IC t-stat | 4.29 | 2.94 |
| P&L t-stat, gross, unsmoothed | 2.26 | 1.24 |
| Sharpe, gross, best-net half-life | 0.58 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | 0.03 |
| best-net half-life | 40 | 60 |
| style R² | 0.63 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.98 | **0.63** | -0.05 | 0.73 | 0.60 |
| unsmoothed (h0) | 0.83 | 0.62 | 0.03 | 0.24 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.21 | -0.30 | -0.02 | 0.09 | -0.08 | -0.51 | -0.42 | -0.09 | -0.25 | 0.26 | 0.27 | 0.28 | 0.21 | -0.19 | 0.63 | -0.90 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.36 | 0.83 | -14.12% | 16.55% | 131.3% |
| 2 | -1.52 | 0.98 | -5.41% | 8.65% | 68.6% |
| 5 | -0.68 | 0.98 | -2.37% | 5.55% | 44.0% |
| 10 | -0.29 | 0.95 | -0.95% | 3.85% | 30.5% |
| 20 | -0.12 | 0.80 | -0.37% | 2.62% | 20.8% |
| 40 | -0.08 | 0.58 | -0.25% | 1.78% | 14.1% |
| 60 | -0.09 | 0.46 | -0.28% | 1.44% | 11.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.66 | 0.13 | 0.05 | 0.19 | -0.16 | 0.00 | 0.05 | 0.08 | 0.03 | -0.13 | -0.04 | 0.15 | -0.01 | 0.15 | -0.03 | -0.11 | 0.08 | 0.15 | -0.02 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | 2.66 | -0.99 | 0.91 | -8.94 | 2.39 | 1.37 |
| 2013 | 0.49 | 1.65 | -2.19 | 0.86 | -9.42 | 0.64 | -0.53 |
| 2014 | 0.86 | 1.43 | -1.28 | 2.13 | -5.54 | 1.16 | 0.13 |
| 2015 | 1.28 | 1.76 | -0.52 | 1.89 | -4.72 | 1.84 | 0.87 |
| 2016 | 1.44 | 1.50 | -0.82 | 2.74 | -3.14 | 1.02 | 0.24 |
| 2017 | 1.32 | 1.71 | -1.40 | 3.00 | -5.56 | 0.15 | -0.73 |
| 2018 | 0.30 | 1.80 | -1.26 | 1.20 | -7.16 | -0.05 | -0.89 |
| 2019 | -0.12 | -0.14 | -2.64 | -1.22 | -8.57 | 0.93 | 0.11 |
| 2020 | 0.94 | 1.16 | 0.44 | 0.24 | -2.28 | -0.10 | -0.41 |
| 2021 | 0.17 | 0.13 | -1.02 | -0.14 | -3.72 | 0.31 | -0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.98

- Top 1% of name-days: 2% of the gross P&L (14% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 3.63% against 3.43%).
- Against the market: long side 1.67% a year (Sharpe 1.17), short side 1.75% (Sharpe 0.77; positive = its names lagged the market); long share 49%. Raw: long 9.54%, short -6.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 1.35% | 1.00 | 0.32 |
| mid | 38% | 1.30% | 0.94 | 0.34 |
| high | 23% | 0.77% | 0.53 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.059% | -1.7% | 2285 |
| AMC@2013-12-18 | AMC | -0.048% | -1.4% | 1491 |
| TSLA@2010-06-29 | TSLA | -0.045% | -1.3% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.044% | -1.3% | 2517 |
| CODX@2017-07-12 | CODX | 0.037% | 1.1% | 442 |
| IPOA@2017-09-29 | SPCE | -0.036% | -1.1% | 545 |
| KRA@2009-12-17 | KRA | -0.035% | -1.0% | 2517 |
| CWEI@2004-01-02 |  | -0.034% | -1.0% | 1340 |
| OSTK@2004-01-02 | OSTK | -0.033% | -1.0% | 2181 |
| CD@2004-01-02 | CAR | -0.032% | -0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00274 | 134.8% | -0.3698% | -1.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00325 | 95.2% | -0.3093% | -0.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00310 | 85.8% | -0.2657% | -0.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00189 | 112.4% | -0.2128% | -0.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00223 | 92.7% | -0.2063% | -0.6% |  |
| 2021-09-13 | MWK@2019-06-12 | ATER | -0.00369 | 52.4% | -0.1931% | -0.6% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00200 | 96.0% | -0.1922% | -0.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00163 | 110.5% | 0.1806% | 0.5% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00213 | -81.2% | 0.1730% | 0.5% | yes |
| 2019-12-03 | CLVS@2011-11-16 | CLVS | -0.00592 | -29.0% | 0.1716% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.83

- Top 1% of name-days: -85% of the gross P&L (15% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 2.94% against 2.68%).
- Against the market: long side 0.88% a year (Sharpe 0.81), short side 1.80% (Sharpe 0.70; positive = its names lagged the market); long share 33%. Raw: long 8.76%, short -6.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 79% | 2.12% | 1.57 | 0.32 |
| mid | 22% | 0.59% | 0.42 | 0.34 |
| high | -1% | -0.03% | -0.02 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRTA@2012-12-21 | PRTA | 0.045% | 1.7% | 1911 |
| ASPS@2009-08-10 | ASPS | -0.043% | -1.6% | 2153 |
| NVAX@2004-01-02 | NVAX | -0.041% | -1.5% | 984 |
| SCHN@2004-01-02 | SCHN | 0.038% | 1.4% | 2517 |
| Z@2011-07-20 | Z | -0.038% | -1.4% | 2391 |
| AMC@2013-12-18 | AMC | -0.037% | -1.4% | 1491 |
| HIIQ@2013-02-08 |  | -0.036% | -1.4% | 747 |
| IMGN@2004-01-02 | IMGN | 0.036% | 1.3% | 1508 |
| ZYNE@2015-08-05 | ZYNE | 0.035% | 1.3% | 632 |
| PETS@2004-01-23 | PETS | 0.034% | 1.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00246 | 171.6% | -0.4221% | -1.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00238 | 134.8% | -0.3209% | -1.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00276 | 95.2% | -0.2630% | -1.0% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00259 | -86.4% | 0.2241% | 0.8% | yes |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | -0.00271 | 72.4% | -0.1963% | -0.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00150 | 130.0% | -0.1956% | -0.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00211 | 92.7% | -0.1954% | -0.7% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00294 | 65.2% | -0.1917% | -0.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00210 | 87.7% | -0.1844% | -0.7% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | -0.00297 | 61.6% | -0.1832% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.85 | 0.42 | 0.75 |

## Trials

Trials in this window, every evaluation counted: **35,086**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
