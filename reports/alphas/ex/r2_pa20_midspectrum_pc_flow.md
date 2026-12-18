# r2_pa20_midspectrum_pc_flow

Continuation of mid-spectrum eigenportfolios: sum over PCs 16-60 (252-session PCA of xw, rebuilt every 21 sessions) of loading x the factor's 2-session return over its sd x sqrt 2; bars to t-1.

Family PX-A, catalogue idea PA20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.06** |
| Sharpe, gross, unsmoothed | -0.44 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.11 / -0.18 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.15 / -0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -891% / 17% / 114% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.08 |
| IC t-stat (Newey-West, 10 lags) | -0.26 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.46 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.93 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.93 |
| Sharpe, net, traded one session later | -0.84 |
| Sharpe, net of the cost model ($100M) | -2.89 |
| annual return, net of 5 bps | -1.82% |
| daily turnover | 13.4% |
| cost-model cost a year | 5.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.10% / 0.23% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.06 | 0.04 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.44 | -0.44 |
| residual Sharpe after momentum and reversal | 0.11 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.15 | 0.11 |
| rank IC x 100 | -0.02 | -0.04 |
| IC t-stat | -0.26 | -0.61 |
| P&L t-stat, gross, unsmoothed | -1.46 | -1.54 |
| Sharpe, gross, best-net half-life | 0.06 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.93 | -0.78 |
| best-net half-life | 60 | 60 |
| style R² | 0.26 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.06 | **0.11** | 0.18 | -0.13 | 0.24 |
| unsmoothed (h0) | -0.44 | -0.18 | -0.02 | -0.13 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.17 | 0.02 | 0.02 | -0.05 | -0.06 | 0.40 | 0.22 | 0.07 | 0.23 | -0.12 | -0.21 | -0.09 | -0.11 | 0.08 | 0.26 | -1.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.14 | -0.44 | -12.64% | 11.71% | 92.9% |
| 2 | -4.78 | -0.54 | -8.35% | 7.17% | 56.9% |
| 5 | -3.42 | -0.49 | -6.08% | 4.96% | 39.4% |
| 10 | -2.65 | -0.44 | -4.65% | 3.64% | 28.9% |
| 20 | -1.90 | -0.27 | -3.39% | 2.65% | 21.1% |
| 40 | -1.26 | -0.08 | -2.37% | 1.97% | 15.6% |
| 60 | -0.93 | 0.06 | -1.82% | 1.69% | 13.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.06 | -0.01 | -0.06 | -0.05 | 0.03 | 0.01 | -0.07 | -0.00 | 0.06 | 0.05 | -0.01 | 0.00 | 0.09 | 0.11 | 0.07 | 0.06 | 0.07 | -0.06 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | 0.14 | -1.10 | -0.96 | -12.25 | 0.14 | -1.10 |
| 2013 | -0.08 | 0.88 | -0.37 | -0.74 | -12.34 | 0.88 | -0.37 |
| 2014 | 0.21 | 0.68 | -0.51 | 0.92 | -9.05 | 0.68 | -0.51 |
| 2015 | 0.15 | 0.69 | -0.41 | 0.52 | -7.99 | 0.69 | -0.41 |
| 2016 | -0.01 | -1.28 | -2.55 | -0.92 | -9.18 | -1.28 | -2.55 |
| 2017 | -0.01 | 0.30 | -1.01 | -0.34 | -10.11 | 0.30 | -1.01 |
| 2018 | -0.21 | 1.98 | 0.92 | -1.38 | -10.46 | 1.98 | 0.92 |
| 2019 | 0.18 | -0.43 | -1.42 | 1.35 | -7.49 | -0.43 | -1.42 |
| 2020 | -0.34 | -1.17 | -1.81 | -1.73 | -6.16 | -1.17 | -1.81 |
| 2021 | 0.05 | -0.04 | -0.83 | -0.19 | -6.32 | -0.04 | -0.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.06

- Top 1% of name-days: -891% of the gross P&L (17% of the absolute contributions); top 10 names: 114%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.28% against 0.12%).
- Against the market: long side -0.10% a year (Sharpe -0.07), short side 0.23% (Sharpe 0.16; positive = its names lagged the market); long share -79%. Raw: long 7.76%, short -7.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 201% | 0.24% | 0.23 | 0.36 |
| mid | 123% | 0.15% | 0.14 | 0.34 |
| high | -223% | -0.27% | -0.27 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.067% | 54.6% | 2283 |
| SDRL@2010-04-15 | SDRL | 0.063% | 51.3% | 1150 |
| DVAX@2004-02-19 | DVAX | 0.062% | 50.6% | 996 |
| MRTX@2013-07-15 | MRTX | 0.058% | 47.6% | 1107 |
| CLN@2004-01-02 | CLSN | -0.053% | -43.9% | 20 |
| SRNE@2013-10-25 | SRNE | -0.051% | -42.1% | 875 |
| ATOS@2012-11-08 | ATOS | -0.049% | -40.4% | 17 |
| CWEI@2004-01-02 |  | 0.043% | 35.7% | 1340 |
| MVIS@2004-01-02 | MVIS | 0.043% | 35.2% | 228 |
| SNTA@2007-02-06 | MDGL | -0.042% | -34.2% | 1296 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00523 | -81.2% | -0.4244% | -34.8% | yes |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00136 | 295.4% | -0.4010% | -32.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00574 | 68.6% | 0.3940% | 32.3% |  |
| 2019-08-13 | BE@2018-07-25 | BE | -0.00768 | -42.5% | 0.3263% | 26.8% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | -0.00756 | 43.1% | -0.3255% | -26.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00212 | 145.0% | -0.3077% | -25.3% |  |
| 2021-01-07 | MARA@2014-07-28 | MARA | 0.00940 | 31.8% | 0.2993% | 24.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00098 | 281.1% | 0.2756% | 22.6% |  |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | 0.00717 | 37.8% | 0.2709% | 22.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00193 | 134.8% | 0.2597% | 21.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.44

- Top 1% of name-days: 79% of the gross P&L (12% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe -0.39 (return a year -0.58% against -0.68%).
- Against the market: long side -0.57% a year (Sharpe -0.52), short side -0.11% (Sharpe -0.09; positive = its names lagged the market); long share 84%. Raw: long 7.31%, short -7.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -38% | 0.26% | 0.29 | 0.35 |
| mid | 74% | -0.51% | -0.56 | 0.34 |
| high | 64% | -0.43% | -0.55 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.053% | 7.7% | 1501 |
| OSTK@2004-01-02 | OSTK | 0.042% | -6.2% | 2171 |
| PBYI@2012-10-19 | PBYI | -0.040% | 5.9% | 1950 |
| ICPT@2012-10-11 | ICPT | -0.039% | 5.8% | 2008 |
| CVNA@2017-04-28 | CVNA | -0.037% | 5.5% | 900 |
| RVNC@2014-02-06 | RVNC | -0.032% | 4.7% | 1509 |
| AERI@2013-10-25 | AERI | -0.031% | 4.6% | 1719 |
| SNCR@2006-06-15 | SNCR | 0.031% | -4.5% | 1602 |
| NVAX@2004-01-02 | NVAX | 0.030% | -4.4% | 955 |
| CUTR@2004-03-31 | CUTR | -0.030% | 4.3% | 1005 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00083 | 281.1% | -0.2333% | 3.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00068 | 295.4% | -0.2000% | 2.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00082 | 230.9% | -0.1896% | 2.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00110 | 170.8% | -0.1873% | 2.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00095 | 168.1% | -0.1598% | 2.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00103 | 151.2% | -0.1557% | 2.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00110 | 130.4% | -0.1435% | 2.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00080 | 145.0% | -0.1154% | 1.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00086 | 124.5% | -0.1072% | 1.6% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00127 | -82.8% | 0.1053% | -1.5% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | -0.00 | -0.22 |

## Trials

Trials in this window, every evaluation counted: **36,346**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
