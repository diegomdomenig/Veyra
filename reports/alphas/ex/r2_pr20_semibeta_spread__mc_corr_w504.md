# r2_pr20_semibeta_spread__mc_corr_w504

As __mc_corr over 504 sessions.

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.14 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.44 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 15% / 12% / -5% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 1.96 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 1.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.46 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.16 |
| annual return, net of 5 bps | 0.35% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.49% / 0.51% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.62 |
| best-gross half-life | 0 | 5 |
| Sharpe, gross, unsmoothed | 0.47 | 0.62 |
| residual Sharpe after momentum and reversal | 0.14 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.62 |
| rank IC x 100 | 0.22 | 0.38 |
| IC t-stat | 1.96 | 2.89 |
| P&L t-stat, gross, unsmoothed | 1.46 | 1.94 |
| Sharpe, gross, best-net half-life | 0.47 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.39 |
| best-net half-life | 0 | 5 |
| style R² | 0.40 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.47 | **0.14** | 0.15 | 0.16 | 0.18 |
| unsmoothed (h0) | 0.47 | 0.14 | 0.15 | 0.16 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.12 | 0.19 | 0.11 | -0.13 | 0.28 | 0.31 | -0.29 | 0.42 | -0.08 | -0.23 | -0.18 | -0.19 | -0.13 | 0.35 | 0.40 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.17 | 0.47 | 0.35% | 0.38% | 3.0% |
| 2 | 0.15 | 0.44 | 0.31% | 0.34% | 2.7% |
| 5 | 0.16 | 0.44 | 0.31% | 0.31% | 2.5% |
| 10 | 0.15 | 0.43 | 0.30% | 0.29% | 2.3% |
| 20 | 0.14 | 0.41 | 0.26% | 0.27% | 2.2% |
| 40 | 0.11 | 0.39 | 0.21% | 0.26% | 2.1% |
| 60 | 0.09 | 0.36 | 0.16% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.20 | 0.20 | 0.19 | 0.18 | 0.19 | 0.18 | 0.18 | 0.18 | 0.17 | 0.16 | 0.15 | 0.14 | 0.14 | 0.14 | 0.14 | 0.14 | 0.14 | 0.14 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 0.62 | 0.21 | 0.62 | 0.21 | 0.62 | 0.21 |
| 2013 | 0.33 | 1.40 | 0.93 | 1.40 | 0.93 | 1.40 | 0.93 |
| 2014 | -0.25 | -0.81 | -1.28 | -0.81 | -1.28 | -0.81 | -1.28 |
| 2015 | -0.25 | 0.19 | -0.23 | 0.19 | -0.23 | 0.19 | -0.23 |
| 2016 | 0.04 | -0.65 | -0.89 | -0.65 | -0.89 | -0.65 | -0.89 |
| 2017 | 0.95 | 1.30 | 1.04 | 1.30 | 1.04 | 1.30 | 1.04 |
| 2018 | -0.04 | 0.57 | 0.10 | 0.57 | 0.10 | 0.57 | 0.10 |
| 2019 | 0.24 | 1.23 | 0.75 | 1.23 | 0.75 | 1.23 | 0.75 |
| 2020 | 0.61 | 1.45 | 1.22 | 1.45 | 1.22 | 1.45 | 1.22 |
| 2021 | 0.44 | -0.06 | -0.24 | -0.06 | -0.24 | -0.06 | -0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.47

- Top 1% of name-days: 15% of the gross P&L (12% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 0.91% against 0.98%).
- Against the market: long side 0.49% a year (Sharpe 0.45), short side 0.51% (Sharpe 0.46; positive = its names lagged the market); long share 49%. Raw: long 8.35%, short -7.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -63% | -0.62% | -0.55 | 0.35 |
| mid | 75% | 0.74% | 0.71 | 0.33 |
| high | 87% | 0.86% | 0.92 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOOT@2014-10-30 | BOOT | 0.043% | 4.4% | 1446 |
| AMD@2004-01-02 | AMD | 0.037% | 3.7% | 1532 |
| REGN@2004-01-02 | REGN | -0.034% | -3.5% | 2517 |
| GME@2004-01-02 | GME | -0.033% | -3.4% | 2285 |
| SSYS@2004-01-02 | SSYS | -0.032% | -3.3% | 2517 |
| TRGP@2010-12-07 | TRGP | 0.032% | 3.3% | 2412 |
| FIZ@2004-01-02 | FIZZ | -0.031% | -3.2% | 1471 |
| MED@2004-01-02 | MED | -0.030% | -3.1% | 2517 |
| SIG@2004-11-16 | SIG | 0.029% | 3.0% | 2517 |
| CGNX@2004-01-02 | CGNX | -0.029% | -2.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00075 | 295.4% | 0.2213% | 2.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00110 | 168.1% | -0.1846% | -1.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00077 | 193.5% | -0.1499% | -1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00083 | 171.6% | 0.1420% | 1.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00129 | 109.7% | -0.1410% | -1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00060 | 230.9% | 0.1384% | 1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00094 | 145.0% | 0.1364% | 1.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00138 | 98.0% | -0.1355% | -1.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00111 | 121.7% | 0.1351% | 1.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00076 | 170.8% | 0.1303% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | 0.30 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **11,748**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
