# r2_ma26_aday_beta_spread__w1000_daily

Announcement-day beta spread: on the eve of an A-day (FOMC statement, payrolls, CPI), the stock's market beta on past A-days minus its beta on the other sessions, shrunk to the SIC2 median, held over the A-day: 1,000-session window, every session (standing characteristic).

Family MA, catalogue idea MA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.84 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.78 / 0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -35% / 12% / -12% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 1.24 |
| IC t-stat (Newey-West, 10 lags) | 4.07 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 4.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.81 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.44 |
| Sharpe, net, traded one session later | 0.44 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 0.67% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.93% / 0.24% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.58 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.55 | 0.44 |
| residual Sharpe after momentum and reversal | 0.84 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.60 |
| rank IC x 100 | 0.33 | 0.35 |
| IC t-stat | 4.07 | 3.28 |
| P&L t-stat, gross, unsmoothed | 1.81 | 1.46 |
| Sharpe, gross, best-net half-life | 0.76 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.76 | **0.84** | 0.01 | -0.04 | 0.01 |
| unsmoothed (h0) | 0.55 | 0.60 | -0.02 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.01 | -0.10 | -0.07 | 0.10 | -0.25 | 0.03 | 0.09 | 0.03 | 0.02 | -0.03 | -0.04 | -0.06 | -0.05 | -0.14 | 0.11 | 0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.09 | 0.55 | 0.14% | 0.51% | 4.1% |
| 2 | 0.20 | 0.56 | 0.34% | 0.34% | 2.7% |
| 5 | 0.26 | 0.59 | 0.43% | 0.29% | 2.3% |
| 10 | 0.30 | 0.61 | 0.48% | 0.27% | 2.1% |
| 20 | 0.34 | 0.66 | 0.55% | 0.25% | 2.0% |
| 40 | 0.41 | 0.73 | 0.63% | 0.24% | 1.9% |
| 60 | 0.44 | 0.76 | 0.67% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.33 | 0.33 | 0.33 | 0.35 | 0.34 | 0.33 | 0.34 | 0.34 | 0.34 | 0.33 | 0.34 | 0.33 | 0.35 | 0.35 | 0.36 | 0.36 | 0.36 | 0.35 | 0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.57 | 1.37 | 1.03 | 1.14 | 0.61 | 1.37 | 1.03 |
| 2013 | 0.33 | -0.38 | -0.83 | -0.55 | -1.29 | -0.38 | -0.83 |
| 2014 | 0.21 | 0.76 | 0.29 | 0.23 | -0.46 | 0.76 | 0.29 |
| 2015 | 0.26 | 0.64 | 0.13 | 0.61 | -0.45 | 0.64 | 0.13 |
| 2016 | -0.31 | -0.86 | -1.21 | -0.69 | -1.13 | -0.86 | -1.21 |
| 2017 | 0.07 | -0.13 | -0.52 | -0.07 | -0.60 | -0.13 | -0.52 |
| 2018 | 1.06 | 3.13 | 2.80 | 2.95 | 2.45 | 3.13 | 2.80 |
| 2019 | 0.48 | 0.04 | -0.30 | 0.45 | -0.14 | 0.04 | -0.30 |
| 2020 | 0.30 | 1.94 | 1.69 | 0.95 | 0.61 | 1.94 | 1.69 |
| 2021 | 0.36 | 0.23 | -0.02 | 0.39 | 0.13 | 0.23 | -0.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.76

- Top 1% of name-days: -35% of the gross P&L (12% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 1.17% against 1.16%).
- Against the market: long side 0.93% a year (Sharpe 0.89), short side 0.24% (Sharpe 0.28; positive = its names lagged the market); long share 80%. Raw: long 8.79%, short -7.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | 0.83% | 0.81 | 0.34 |
| mid | 20% | 0.23% | 0.21 | 0.33 |
| high | 9% | 0.10% | 0.14 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.040% | -3.4% | 2325 |
| MPWR@2004-11-19 | MPWR | -0.035% | -3.1% | 2517 |
| CD@2004-01-02 | CAR | -0.033% | -2.9% | 2517 |
| GME@2004-01-02 | GME | -0.032% | -2.7% | 2285 |
| ALGN@2004-01-02 | ALGN | -0.032% | -2.7% | 2517 |
| LYV@2005-12-22 | LYV | 0.030% | 2.6% | 2517 |
| TDG@2006-03-15 | TDG | 0.030% | 2.6% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.030% | -2.6% | 985 |
| MNK@2013-07-01 | MNK | 0.029% | 2.5% | 983 |
| APPF@2015-06-26 | APPF | -0.029% | -2.5% | 1048 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00140 | 114.4% | -0.1602% | -1.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00121 | 112.2% | 0.1354% | 1.2% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00169 | 65.8% | 0.1115% | 1.0% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00091 | 108.3% | -0.0989% | -0.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00079 | 120.1% | -0.0945% | -0.8% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00108 | 87.3% | -0.0939% | -0.8% |  |
| 2020-06-23 | GEB@2004-01-02 | INO | -0.00229 | 41.0% | -0.0937% | -0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00040 | 230.9% | 0.0929% | 0.8% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00111 | 82.2% | 0.0915% | 0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00070 | 130.0% | 0.0912% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.55

- Top 1% of name-days: -66% of the gross P&L (12% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 0.95% against 0.91%).
- Against the market: long side 0.84% a year (Sharpe 0.74), short side 0.07% (Sharpe 0.08; positive = its names lagged the market); long share 92%. Raw: long 8.70%, short -7.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 84% | 0.76% | 0.77 | 0.33 |
| mid | 20% | 0.18% | 0.18 | 0.34 |
| high | -4% | -0.03% | -0.04 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.040% | -4.4% | 2325 |
| GME@2004-01-02 | GME | -0.034% | -3.8% | 2285 |
| PENN@2004-01-02 | PENN | -0.034% | -3.8% | 2517 |
| LYV@2005-12-22 | LYV | 0.032% | 3.5% | 2517 |
| TDG@2006-03-15 | TDG | 0.032% | 3.5% | 2517 |
| MPWR@2004-11-19 | MPWR | -0.031% | -3.4% | 2517 |
| CD@2004-01-02 | CAR | -0.030% | -3.4% | 2517 |
| ALGN@2004-01-02 | ALGN | -0.030% | -3.3% | 2517 |
| MNK@2013-07-01 | MNK | 0.030% | 3.3% | 983 |
| NVAX@2004-01-02 | NVAX | -0.030% | -3.3% | 985 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00150 | 114.4% | -0.1711% | -1.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00115 | 112.2% | 0.1289% | 1.4% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00110 | 108.3% | -0.1194% | -1.3% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00167 | 65.2% | -0.1090% | -1.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00070 | 151.2% | -0.1051% | -1.2% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00148 | 65.8% | 0.0977% | 1.1% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00115 | 82.2% | 0.0947% | 1.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00093 | 99.8% | 0.0926% | 1.0% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00103 | 87.3% | -0.0901% | -1.0% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.00144 | 60.8% | -0.0876% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.55 | 0.19 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **64,045**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
