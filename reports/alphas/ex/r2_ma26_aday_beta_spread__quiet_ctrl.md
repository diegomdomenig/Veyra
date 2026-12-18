# r2_ma26_aday_beta_spread__quiet_ctrl

Announcement-day beta spread: on the eve of an A-day (FOMC statement, payrolls, CPI), the stock's market beta on past A-days minus its beta on the other sessions, shrunk to the SIC2 median, held over the A-day: control (placebo): the main's spread on the eves of sessions with no macro calendar event of any kind.

Family MA, catalogue idea MA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.71 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.64 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -66% / 12% / -18% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.41 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 2.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.91 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 0.45% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.92% / 0.03% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.50 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.29 | 0.29 |
| residual Sharpe after momentum and reversal | 0.71 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.53 |
| rank IC x 100 | 0.22 | 0.27 |
| IC t-stat | 2.41 | 2.45 |
| P&L t-stat, gross, unsmoothed | 0.91 | 0.93 |
| Sharpe, gross, best-net half-life | 0.62 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.26 |
| best-net half-life | 60 | 40 |
| style R² | 0.10 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.62 | **0.71** | -0.02 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.29 | 0.35 | -0.05 | 0.00 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.04 | -0.12 | -0.04 | 0.09 | -0.21 | -0.04 | 0.07 | -0.02 | 0.02 | 0.04 | 0.03 | -0.01 | -0.00 | -0.19 | 0.10 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.02 | 0.29 | -4.51% | 4.73% | 37.6% |
| 2 | 0.04 | 0.41 | 0.07% | 0.35% | 2.8% |
| 5 | 0.12 | 0.45 | 0.20% | 0.30% | 2.4% |
| 10 | 0.17 | 0.50 | 0.28% | 0.27% | 2.2% |
| 20 | 0.23 | 0.55 | 0.36% | 0.26% | 2.0% |
| 40 | 0.28 | 0.60 | 0.43% | 0.24% | 1.9% |
| 60 | 0.30 | 0.62 | 0.45% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.19 | 0.28 | 0.26 | 0.31 | 0.23 | 0.28 | 0.28 | 0.30 | 0.31 | 0.33 | 0.32 | 0.12 | 0.26 | 0.33 | 0.27 | 0.21 | 0.26 | 0.38 | 0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.52 | 0.86 | 0.49 | 1.32 | -2.89 | 0.86 | 0.49 |
| 2013 | 0.12 | -0.88 | -1.41 | -0.20 | -5.85 | -0.88 | -1.41 |
| 2014 | 0.50 | 1.17 | 0.72 | 1.29 | -3.57 | 1.17 | 0.72 |
| 2015 | 0.11 | 0.61 | 0.18 | 0.48 | -4.45 | 0.61 | 0.18 |
| 2016 | -0.34 | -0.35 | -0.65 | -0.54 | -3.38 | -0.35 | -0.65 |
| 2017 | 0.05 | -0.11 | -0.50 | -0.11 | -4.21 | -0.11 | -0.50 |
| 2018 | 0.75 | 3.04 | 2.70 | 1.50 | -2.83 | 3.04 | 2.70 |
| 2019 | 0.01 | 0.26 | -0.15 | -0.35 | -4.45 | 0.26 | -0.15 |
| 2020 | 0.12 | 1.08 | 0.84 | 0.54 | -1.37 | 1.08 | 0.84 |
| 2021 | 0.35 | 0.19 | -0.07 | -0.24 | -2.86 | 0.19 | -0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.62

- Top 1% of name-days: -66% of the gross P&L (12% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 0.95% against 0.94%).
- Against the market: long side 0.92% a year (Sharpe 0.89), short side 0.03% (Sharpe 0.03; positive = its names lagged the market); long share 97%. Raw: long 8.78%, short -7.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 0.71% | 0.79 | 0.33 |
| mid | 3% | 0.03% | 0.04 | 0.33 |
| high | 20% | 0.19% | 0.26 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.051% | -5.4% | 2430 |
| NVAX@2004-01-02 | NVAX | -0.050% | -5.3% | 985 |
| ALGN@2004-01-02 | ALGN | -0.039% | -4.1% | 2517 |
| PLUG@2004-01-02 | PLUG | -0.033% | -3.6% | 441 |
| FLGT@2016-09-29 | FLGT | 0.032% | 3.4% | 442 |
| MPWR@2004-11-19 | MPWR | -0.031% | -3.3% | 2517 |
| GME@2004-01-02 | GME | -0.030% | -3.2% | 2285 |
| LYV@2005-12-22 | LYV | 0.030% | 3.2% | 2517 |
| TDG@2006-03-15 | TDG | 0.030% | 3.2% | 2517 |
| ROP@2004-01-02 | ROP | -0.029% | -3.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00144 | 112.2% | 0.1611% | 1.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00110 | 114.4% | -0.1257% | -1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00052 | 193.5% | -0.1014% | -1.1% |  |
| 2020-04-17 | SGRY@2015-10-01 | SGRY | 0.00208 | 47.5% | 0.0985% | 1.1% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00111 | 87.3% | -0.0965% | -1.0% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00142 | 65.8% | 0.0935% | 1.0% |  |
| 2019-06-17 | BID@2004-01-02 | BID | -0.00158 | 58.6% | -0.0923% | -1.0% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00134 | 68.6% | 0.0919% | 1.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00076 | 120.1% | -0.0915% | -1.0% |  |
| 2019-08-08 | GTT@2013-06-17 | GTT | 0.00195 | -46.3% | -0.0905% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.29

- Top 1% of name-days: -90% of the gross P&L (12% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.44% against 0.42%).
- Against the market: long side 0.66% a year (Sharpe 0.68), short side -0.23% (Sharpe -0.29; positive = its names lagged the market); long share 155%. Raw: long 6.00%, short -5.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 95% | 0.40% | 0.47 | 0.25 |
| mid | -18% | -0.07% | -0.09 | 0.25 |
| high | 23% | 0.10% | 0.15 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.036% | -8.7% | 1853 |
| NVAX@2004-01-02 | NVAX | -0.033% | -7.8% | 750 |
| PENN@2004-01-02 | PENN | -0.031% | -7.5% | 1916 |
| SNCR@2006-06-15 | SNCR | 0.031% | 7.5% | 1237 |
| PLUG@2004-01-02 | PLUG | -0.031% | -7.4% | 335 |
| SEDG@2015-03-26 | SEDG | 0.025% | 6.0% | 930 |
| AQUA@2017-11-02 | AQUA | -0.025% | -5.9% | 438 |
| AVAN@2008-04-07 | CLDX | -0.024% | -5.7% | 705 |
| RUN@2015-08-05 | RUN | 0.024% | 5.7% | 848 |
| TDG@2006-03-15 | TDG | 0.023% | 5.6% | 1916 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00128 | 114.4% | -0.1462% | -3.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00101 | 112.2% | 0.1128% | 2.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00050 | 193.5% | -0.0964% | -2.3% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00147 | 65.2% | -0.0960% | -2.3% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00140 | 65.8% | 0.0919% | 2.2% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00105 | 87.3% | -0.0914% | -2.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00050 | 170.8% | 0.0859% | 2.1% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00079 | 108.3% | -0.0857% | -2.1% |  |
| 2017-04-27 | SNCR@2006-06-15 | SNCR | -0.00186 | -46.0% | 0.0856% | 2.1% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.00140 | 60.8% | -0.0850% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | -0.01 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **63,366**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
