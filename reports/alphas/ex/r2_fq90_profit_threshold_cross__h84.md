# r2_fq90_profit_threshold_cross__h84

As the catalogue form, decay h = 84 sessions (held 252).

Family FU-Q, catalogue idea FQ90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.03** |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.16 / -0.21 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.01 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2433% / 27% / 217% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.18 |
| IC t-stat (Newey-West, 10 lags) | -0.59 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | -0.0033 / -1.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -0.48% |
| daily turnover | 2.5% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.28% / -0.20% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.03 | -0.17 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.01 | -0.17 |
| residual Sharpe after momentum and reversal | -0.16 | -0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.01 | -0.19 |
| rank IC x 100 | -0.09 | 0.09 |
| IC t-stat | -0.59 | 0.72 |
| P&L t-stat, gross, unsmoothed | 0.04 | -0.55 |
| Sharpe, gross, best-net half-life | 0.03 | -0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.35 |
| best-net half-life | 60 | 0 |
| style R² | 0.33 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.03 | **-0.16** | 0.25 | 0.00 | 0.21 |
| unsmoothed (h0) | 0.01 | -0.21 | 0.32 | -0.00 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.08 | 0.20 | -0.02 | 0.00 | 0.07 | 0.43 | -0.01 | 0.38 | -0.01 | -0.22 | -0.32 | -0.09 | -0.28 | 0.29 | 0.33 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 0.01 | -0.67% | 0.46% | 3.6% |
| 2 | -0.25 | -0.02 | -0.69% | 0.39% | 3.1% |
| 5 | -0.28 | -0.05 | -0.76% | 0.36% | 2.9% |
| 10 | -0.30 | -0.08 | -0.82% | 0.35% | 2.8% |
| 20 | -0.30 | -0.08 | -0.79% | 0.33% | 2.6% |
| 40 | -0.23 | -0.01 | -0.60% | 0.32% | 2.5% |
| 60 | -0.19 | 0.03 | -0.48% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.08 | -0.08 | -0.06 | -0.06 | -0.05 | -0.05 | -0.05 | -0.05 | -0.08 | -0.06 | -0.06 | -0.05 | -0.06 | -0.04 | -0.03 | -0.04 | -0.03 | -0.02 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.97 | 0.32 | 0.12 | 0.90 | 0.66 | 0.32 | 0.12 |
| 2013 | -0.40 | -0.68 | -0.96 | -1.13 | -1.50 | -0.68 | -0.96 |
| 2014 | -1.17 | 0.18 | -0.12 | -0.21 | -0.55 | 0.18 | -0.12 |
| 2015 | -0.05 | 0.39 | 0.19 | 0.72 | 0.51 | 0.39 | 0.19 |
| 2016 | 0.51 | -0.79 | -0.96 | -1.39 | -1.60 | -0.79 | -0.96 |
| 2017 | -0.59 | -0.30 | -0.53 | -0.44 | -0.74 | -0.30 | -0.53 |
| 2018 | 0.53 | -0.13 | -0.42 | -0.31 | -0.65 | -0.13 | -0.42 |
| 2019 | 0.10 | 0.48 | 0.23 | 0.75 | 0.48 | 0.48 | 0.23 |
| 2020 | -0.46 | 0.24 | 0.04 | 0.07 | -0.14 | 0.24 | 0.04 |
| 2021 | 1.56 | 0.57 | 0.32 | 0.61 | 0.33 | 0.57 | 0.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.03

- Top 1% of name-days: -2433% of the gross P&L (27% of the absolute contributions); top 10 names: 217%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.03% against 0.08%).
- Against the market: long side 0.28% a year (Sharpe 0.16), short side -0.20% (Sharpe -0.07; positive = its names lagged the market); long share 327%. Raw: long 8.15%, short -8.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -205% | -0.16% | -0.11 | 0.36 |
| mid | 13% | 0.01% | 0.01 | 0.34 |
| high | 292% | 0.23% | 0.19 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CSC@2004-01-02 |  | -0.118% | -153.3% | 1340 |
| SPWRA@2008-09-30 | SPWR | 0.115% | 148.5% | 2331 |
| ENPH@2012-03-30 | ENPH | 0.111% | 144.0% | 989 |
| FSLR@2006-11-17 | FSLR | -0.104% | -134.8% | 2517 |
| VNCE@2013-11-22 | VNCE | -0.099% | -128.4% | 188 |
| ANAC@2010-11-24 |  | 0.095% | 123.2% | 568 |
| AMD@2004-01-02 | AMD | 0.085% | 110.4% | 1532 |
| MNK@2013-07-01 | MNK | 0.083% | 108.2% | 1302 |
| CWH@2016-10-07 | CWH | -0.083% | -107.8% | 1070 |
| VRTX@2004-01-02 | VRTX | 0.082% | 106.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.01001 | 55.4% | 0.5540% | 71.9% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00516 | 85.2% | -0.4392% | -57.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00474 | 91.1% | 0.4314% | 56.0% |  |
| 2012-07-18 | MVSN@2004-01-02 | ROVI | -0.00929 | -43.3% | 0.4020% | 52.2% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00450 | -87.3% | 0.3928% | 51.0% | yes |
| 2012-02-16 | ITRI@2004-01-02 | ITRI | -0.01868 | 20.2% | -0.3781% | -49.1% |  |
| 2012-02-08 | CSC@2004-01-02 | CSC | -0.01854 | 18.5% | -0.3439% | -44.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00385 | 87.7% | -0.3377% | -43.8% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00437 | 76.2% | -0.3332% | -43.2% |  |
| 2020-03-16 | GCA@2005-09-23 | EVRI | 0.00525 | -60.5% | -0.3176% | -41.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.01

- Top 1% of name-days: -5826% of the gross P&L (29% of the absolute contributions); top 10 names: 1102%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.04% against 0.04%).
- Against the market: long side 0.15% a year (Sharpe 0.07), short side -0.10% (Sharpe -0.03; positive = its names lagged the market); long share 325%. Raw: long 8.02%, short -7.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -466% | -0.17% | -0.11 | 0.36 |
| mid | -432% | -0.16% | -0.10 | 0.33 |
| high | 998% | 0.37% | 0.29 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMD@2004-01-02 | AMD | 0.109% | 292.8% | 1532 |
| SPWRA@2008-09-30 | SPWR | 0.107% | 286.9% | 2331 |
| MNK@2013-07-01 | MNK | 0.107% | 285.5% | 1302 |
| BCEI@2011-12-15 |  | 0.105% | 282.2% | 1590 |
| EDMC@2009-10-02 | EDMC | 0.103% | 275.3% | 147 |
| SM@2004-01-02 | SM | -0.096% | -256.4% | 2307 |
| ENTA@2013-03-21 | ENTA | -0.092% | -246.1% | 1953 |
| CENX@2004-01-02 | CENX | -0.090% | -240.3% | 1972 |
| ANR@2005-02-15 | ANR | 0.079% | 211.3% | 564 |
| APA@2004-01-02 | APA | 0.079% | 210.5% | 2496 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.01032 | 55.4% | 0.5714% | 153.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00540 | -87.3% | 0.4720% | 126.6% | yes |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00397 | 114.4% | -0.4536% | -121.7% |  |
| 2012-07-18 | MVSN@2004-01-02 | ROVI | -0.00970 | -43.3% | 0.4200% | 112.7% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00456 | 91.1% | 0.4151% | 111.4% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00484 | 85.2% | -0.4119% | -110.5% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00467 | 83.0% | -0.3870% | -103.8% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00494 | 76.2% | -0.3762% | -100.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00404 | 87.7% | -0.3540% | -95.0% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00530 | 65.2% | -0.3457% | -92.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.05 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **90,820**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
