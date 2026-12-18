# r2_xs18_ea_drift_news_silence__rev

As main with revenue_sue only.

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.46 / 0.04 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.73 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -35% / 15% / 8% |
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 1.79 |
| IC t-stat (Newey-West, 10 lags) | 5.30 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0062 / 4.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.03 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.47 |
| Sharpe, net, traded one session later | 0.46 |
| Sharpe, net of the cost model ($100M) | 0.32 |
| annual return, net of 5 bps | 1.52% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.12% / -0.05% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.48 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.34 | 0.32 |
| residual Sharpe after momentum and reversal | 0.46 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.53 |
| rank IC x 100 | 0.44 | 0.49 |
| IC t-stat | 5.30 | 5.07 |
| P&L t-stat, gross, unsmoothed | 1.03 | 1.00 |
| Sharpe, gross, best-net half-life | 0.64 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 | 0.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.74 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.64 | **0.46** | 0.52 | 0.06 | 0.53 |
| unsmoothed (h0) | 0.34 | 0.04 | 0.49 | 0.07 | 0.46 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.13 | 0.23 | 0.05 | -0.06 | 0.11 | 0.66 | -0.09 | 0.52 | 0.07 | -0.44 | -0.42 | -0.30 | -0.32 | 0.57 | 0.74 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.41 | 0.34 | -1.34% | 2.22% | 17.6% |
| 2 | -0.06 | 0.46 | -0.19% | 1.43% | 11.4% |
| 5 | 0.17 | 0.55 | 0.54% | 0.98% | 7.8% |
| 10 | 0.32 | 0.60 | 1.04% | 0.66% | 5.2% |
| 20 | 0.41 | 0.63 | 1.34% | 0.46% | 3.6% |
| 40 | 0.46 | 0.64 | 1.48% | 0.35% | 2.8% |
| 60 | 0.47 | 0.64 | 1.52% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.44 | 0.47 | 0.50 | 0.47 | 0.49 | 0.48 | 0.49 | 0.48 | 0.47 | 0.46 | 0.46 | 0.45 | 0.43 | 0.40 | 0.41 | 0.42 | 0.41 | 0.43 | 0.44 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 0.55 | 0.26 | 0.28 | -1.06 | 0.55 | 0.26 |
| 2013 | -0.02 | -0.86 | -1.25 | -1.80 | -3.22 | -0.86 | -1.25 |
| 2014 | 0.47 | 1.47 | 1.14 | 0.91 | -0.54 | 1.47 | 1.14 |
| 2015 | 0.73 | 1.61 | 1.40 | 0.88 | 0.03 | 1.61 | 1.40 |
| 2016 | 0.09 | -1.40 | -1.58 | -1.93 | -2.68 | -1.40 | -1.58 |
| 2017 | 0.83 | 2.44 | 2.22 | 2.94 | 1.94 | 2.44 | 2.22 |
| 2018 | 0.58 | 2.24 | 2.02 | 1.69 | 0.59 | 2.24 | 2.02 |
| 2019 | 0.44 | -0.12 | -0.32 | 0.30 | -0.56 | -0.12 | -0.32 |
| 2020 | 0.40 | 1.05 | 0.94 | 0.89 | 0.48 | 1.05 | 0.94 |
| 2021 | 0.74 | 0.09 | -0.05 | -0.42 | -0.98 | 0.09 | -0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.64

- Top 1% of name-days: -35% of the gross P&L (15% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 2.34% against 2.09%).
- Against the market: long side 2.12% a year (Sharpe 0.85), short side -0.05% (Sharpe -0.03; positive = its names lagged the market); long share 102%. Raw: long 9.99%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.22% | 0.19 | 0.30 |
| mid | 71% | 1.48% | 0.95 | 0.34 |
| high | 19% | 0.39% | 0.24 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.166% | -7.9% | 2257 |
| FTNT@2009-11-18 | FTNT | 0.075% | 3.6% | 2372 |
| HUBS@2014-10-09 | HUBS | 0.071% | 3.4% | 1547 |
| PANW@2012-07-20 | PANW | 0.070% | 3.4% | 2036 |
| EPAM@2012-02-08 | EPAM | 0.064% | 3.1% | 2048 |
| DVAX@2004-02-19 | DVAX | 0.059% | 2.8% | 986 |
| VEEV@2013-10-16 | VEEV | 0.057% | 2.7% | 1784 |
| DXCM@2005-04-14 | DXCM | 0.055% | 2.6% | 2430 |
| DDS@2004-01-02 | DDS | -0.055% | -2.6% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.054% | -2.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00370 | 134.8% | -0.4995% | -2.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00370 | 92.7% | -0.3429% | -1.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00325 | 103.9% | -0.3382% | -1.6% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00434 | 68.6% | -0.2980% | -1.4% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00374 | 67.9% | -0.2538% | -1.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00256 | 95.2% | -0.2436% | -1.2% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00378 | -60.0% | 0.2266% | 1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00123 | 170.8% | -0.2108% | -1.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00119 | 168.1% | -0.2007% | -1.0% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00344 | 57.4% | -0.1975% | -0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.34

- Top 1% of name-days: -49% of the gross P&L (18% of the absolute contributions); top 10 names: -21%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 1.41% against 1.13%).
- Against the market: long side 1.38% a year (Sharpe 0.52), short side -0.27% (Sharpe -0.13; positive = its names lagged the market); long share 124%. Raw: long 9.25%, short -8.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.41% | 0.33 | 0.30 |
| mid | 77% | 0.87% | 0.53 | 0.33 |
| high | -13% | -0.15% | -0.08 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.328% | -29.0% | 1294 |
| LULU@2007-07-30 | LULU | 0.097% | 8.6% | 1594 |
| BBBY@2004-01-02 | BBBY | -0.078% | -6.9% | 1408 |
| DOMO@2018-06-29 | DOMO | 0.074% | 6.5% | 377 |
| FDS@2004-01-02 | FDS | 0.071% | 6.3% | 1235 |
| TWST@2018-10-31 | TWST | 0.071% | 6.3% | 264 |
| ORCL@2004-01-02 | ORCL | -0.070% | -6.2% | 1608 |
| ZS@2018-03-16 | ZS | -0.069% | -6.1% | 419 |
| PRGS@2004-01-02 | PRGS | -0.064% | -5.7% | 1600 |
| RAD@2004-01-02 | RAD | 0.061% | 5.4% | 902 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00783 | 134.8% | -1.0554% | -9.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00906 | 92.7% | -0.8401% | -7.4% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.01256 | 51.1% | -0.6414% | -5.7% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.01073 | 57.4% | -0.6157% | -5.5% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00745 | 67.9% | -0.5053% | -4.5% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.02968 | 14.1% | -0.4172% | -3.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00397 | 98.0% | 0.3889% | 3.4% |  |
| 2021-01-28 | GME@2004-01-02 | GME | -0.00830 | -44.3% | 0.3677% | 3.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00217 | 168.1% | -0.3652% | -3.2% |  |
| 2019-01-16 | UNFI@2004-01-02 | UNFI | 0.01251 | 28.3% | 0.3538% | 3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.46 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **26,518**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
