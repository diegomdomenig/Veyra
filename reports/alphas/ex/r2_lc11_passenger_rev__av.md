# r2_lc11_passenger_rev__av

[D], only when ln(dv/63-session mean dv) of t-1 > ln 1.5.

Family LC, catalogue idea LC11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.19** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.17 / 0.10 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.25 / 0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -68% / 39% / -73% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.35 |
| IC t-stat (Newey-West, 10 lags) | 0.89 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0027 / 0.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.38 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.16 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -0.55% |
| daily turnover | 7.5% |
| cost-model cost a year | 3.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.34% / 0.91% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 59% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.19 | 0.24 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.13 | 0.08 |
| residual Sharpe after momentum and reversal | 0.17 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.30 |
| rank IC x 100 | 0.25 | 0.17 |
| IC t-stat | 0.89 | 0.86 |
| P&L t-stat, gross, unsmoothed | 0.38 | 0.24 |
| Sharpe, gross, best-net half-life | 0.19 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.04 |
| best-net half-life | 20 | 20 |
| style R² | 0.05 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.19 | **0.17** | -0.09 | 0.08 | 0.02 |
| unsmoothed (h0) | 0.13 | 0.10 | -0.03 | 0.11 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.10 | -0.04 | -0.05 | 0.04 | 0.00 | -0.12 | -0.09 | -0.01 | -0.10 | -0.01 | 0.04 | 0.10 | 0.04 | -0.02 | 0.05 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.13 | 0.13 | -12.31% | 13.55% | 107.6% |
| 2 | -0.56 | 0.14 | -4.15% | 4.94% | 39.2% |
| 5 | -0.38 | 0.12 | -2.07% | 2.47% | 19.6% |
| 10 | -0.26 | 0.13 | -1.14% | 1.47% | 11.6% |
| 20 | -0.16 | 0.19 | -0.55% | 0.95% | 7.5% |
| 40 | -0.19 | 0.12 | -0.57% | 0.68% | 5.4% |
| 60 | -0.25 | 0.03 | -0.75% | 0.60% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | -0.33 | -0.28 | 0.26 | -0.49 | -0.39 | -0.27 | -0.41 | 0.60 | 0.17 | -0.16 | 0.28 | -0.24 | -0.00 | -0.12 | 0.20 | 0.01 | -0.73 | 0.16 | -0.57 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | 0.35 | -0.02 | -1.08 | -1.73 | 0.35 | -0.02 |
| 2013 | -0.92 | 0.30 | -0.15 | -1.44 | -3.24 | 0.30 | -0.15 |
| 2014 | 0.26 | -0.18 | -0.75 | 1.29 | -0.77 | -0.18 | -0.75 |
| 2015 | 0.35 | 0.27 | -0.16 | 1.61 | -0.07 | 0.27 | -0.16 |
| 2016 | -0.46 | 0.10 | -0.35 | -0.19 | -2.45 | 0.10 | -0.35 |
| 2017 | 1.68 | 2.92 | 2.44 | 2.14 | 0.17 | 2.92 | 2.44 |
| 2018 | -0.33 | 2.63 | 2.24 | -0.03 | -2.01 | 2.63 | 2.24 |
| 2019 | -0.41 | -0.66 | -1.03 | -1.29 | -2.28 | -0.66 | -1.03 |
| 2020 | 1.95 | -0.91 | -1.19 | 0.50 | -0.49 | -0.91 | -1.19 |
| 2021 | 0.92 | -0.84 | -1.03 | 0.85 | 0.10 | -0.84 | -1.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.19

- Top 1% of name-days: -68% of the gross P&L (39% of the absolute contributions); top 10 names: -73%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.81% against 0.65%).
- Against the market: long side -0.34% a year (Sharpe -0.14), short side 0.91% (Sharpe 0.29; positive = its names lagged the market); long share -59%. Raw: long 7.52%, short -6.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 0.30% | 0.19 | 0.21 |
| mid | 2% | 0.01% | 0.01 | 0.28 |
| high | 51% | 0.33% | 0.12 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APHA@2018-11-02 |  | -0.411% | -63.0% | 142 |
| MRNA@2018-12-07 | MRNA | -0.207% | -31.7% | 523 |
| RCL@2004-01-02 | RCL | 0.205% | 31.4% | 2517 |
| CGC@2018-05-24 | CGC | 0.200% | 30.7% | 652 |
| WFR@2004-01-02 | SUNE | 0.200% | 30.6% | 670 |
| TLRY@2018-07-19 | TLRY | 0.181% | 27.8% | 588 |
| FDX@2004-01-02 | FDX | -0.172% | -26.3% | 2517 |
| VRX@2004-01-02 | BHC | -0.171% | -26.1% | 2517 |
| GPRO@2014-06-26 | GPRO | -0.170% | -26.0% | 1241 |
| MLNX@2007-02-08 |  | -0.132% | -20.1% | 2096 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.01925 | 109.7% | -2.1112% | -32.4% |  |
| 2021-02-11 | APHA@2018-11-02 | APHA | -0.04522 | -35.8% | 1.6197% | 24.8% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.02022 | 68.6% | -1.3873% | -21.3% |  |
| 2015-09-03 | SCMP@2007-08-02 | SCMP | 0.11887 | -11.3% | -1.3398% | -20.5% |  |
| 2015-09-02 | SCMP@2007-08-02 | SCMP | 0.18117 | 7.0% | 1.2680% | 19.4% |  |
| 2021-02-16 | APHA@2018-11-02 | APHA | -0.04384 | 28.3% | -1.2397% | -19.0% |  |
| 2021-01-14 | APHA@2018-11-02 | APHA | -0.05201 | 21.1% | -1.0975% | -16.8% |  |
| 2021-04-26 | MVIS@2004-01-02 | MVIS | -0.02038 | 47.1% | -0.9605% | -14.7% |  |
| 2012-06-27 | ARNA@2004-01-02 | ARNA | -0.03264 | 28.7% | -0.9368% | -14.4% |  |
| 2016-05-31 | CLF@2004-01-02 | CLF | 0.02364 | 39.4% | 0.9318% | 14.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.13

- Top 1% of name-days: 55% of the gross P&L (57% of the absolute contributions); top 10 names: -125%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 1.93% against 1.39%).
- Against the market: long side 0.26% a year (Sharpe 0.04), short side 1.23% (Sharpe 0.13; positive = its names lagged the market); long share 17%. Raw: long 4.30%, short -2.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.70% | 0.16 | 0.16 |
| mid | -183% | -2.55% | -0.31 | 0.17 |
| high | 233% | 3.24% | 0.48 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MLNX@2007-02-08 |  | -1.914% | -137.3% | 1312 |
| CNC@2004-01-02 | CNC | -0.682% | -49.0% | 1483 |
| NCLH@2013-01-18 | NCLH | -0.488% | -35.0% | 1175 |
| ISIS@2004-01-02 | IONS | -0.471% | -33.8% | 1483 |
| GMCR@2004-01-02 |  | 0.467% | 33.5% | 755 |
| SCSS@2004-01-02 | SNBR | 0.447% | 32.1% | 1483 |
| HZNP@2011-07-28 | HZNP | 0.445% | 31.9% | 1176 |
| JUNO@2014-12-19 |  | 0.437% | 31.4% | 376 |
| FCEL@2004-01-02 | FCEL | 0.430% | 30.9% | 119 |
| QDEL@2004-01-02 | QDEL | -0.408% | -29.3% | 1483 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-19 | MLNX@2007-02-08 | MLNX | -0.33461 | 52.1% | -17.4369% | -125.3% |  |
| 2015-10-23 | HZNP@2011-07-28 | HZNP | 0.19313 | 30.0% | 5.7999% | 41.7% |  |
| 2019-02-27 | ISIS@2004-01-02 | IONS | -0.37585 | 15.1% | -5.6848% | -40.8% |  |
| 2021-11-09 | CRON@2018-02-27 | CRON | 0.36605 | -15.1% | -5.5099% | -39.6% |  |
| 2012-07-19 | SCSS@2004-01-02 | SCSS | 0.17117 | 26.8% | 4.5838% | 32.9% |  |
| 2021-10-18 | FCEL@2004-01-02 | FCEL | 0.23219 | 18.3% | 4.2417% | 30.5% |  |
| 2019-08-20 | AVYA@2018-01-17 | AVYA | -0.33145 | 12.2% | -4.0531% | -29.1% |  |
| 2021-12-23 | QDEL@2004-01-02 | QDEL | 0.22963 | -17.4% | -3.9852% | -28.6% |  |
| 2013-01-31 | FIO@2011-06-09 | FIO | 0.30145 | -13.0% | -3.9163% | -28.1% |  |
| 2021-02-02 | CACC@2004-01-02 | CACC | -0.37104 | -10.5% | 3.9007% | 28.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.49 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **14,170**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
