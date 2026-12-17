# r2_pr2_lowrisk_short_leg_kink__k70

As the main one, kink at 0.7.

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.40 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.62 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -33% / 11% / -12% |
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 1.32 |
| IC t-stat (Newey-West, 10 lags) | 4.10 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0041 / 4.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.80 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.73 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 5.9% |
| cost-model cost a year | 1.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.98% / -0.10% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.44.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.13 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.61 | 0.13 |
| residual Sharpe after momentum and reversal | 0.40 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.23 |
| rank IC x 100 | 0.41 | 0.87 |
| IC t-stat | 4.10 | 5.20 |
| P&L t-stat, gross, unsmoothed | 1.80 | 0.38 |
| Sharpe, gross, best-net half-life | 0.47 | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | -0.14 |
| best-net half-life | 10 | 20 |
| style R² | 0.57 | 0.86 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.61 | **0.40** | -0.08 | 0.22 | 0.22 |
| unsmoothed (h0) | 0.61 | 0.40 | -0.08 | 0.22 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.14 | -0.35 | -0.09 | 0.14 | -0.52 | -0.29 | -0.15 | -0.10 | -0.08 | 0.18 | 0.27 | 0.29 | 0.11 | -0.24 | 0.57 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.73 | 0.61 | -1.42% | 2.35% | 18.7% |
| 2 | -0.20 | 0.60 | -0.38% | 1.29% | 10.2% |
| 5 | -0.06 | 0.55 | -0.12% | 0.95% | 7.5% |
| 10 | -0.02 | 0.47 | -0.05% | 0.74% | 5.9% |
| 20 | -0.04 | 0.35 | -0.08% | 0.57% | 4.5% |
| 40 | -0.07 | 0.24 | -0.15% | 0.45% | 3.6% |
| 60 | -0.07 | 0.21 | -0.17% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.39 | 0.38 | 0.38 | 0.39 | 0.36 | 0.34 | 0.36 | 0.35 | 0.31 | 0.27 | 0.23 | 0.22 | 0.21 | 0.21 | 0.23 | 0.21 | 0.19 | 0.17 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.72 | 1.55 | -0.23 | 1.55 | -0.23 | 1.46 | 0.87 |
| 2013 | 0.26 | -0.54 | -2.70 | -0.54 | -2.70 | -0.36 | -1.05 |
| 2014 | 0.26 | 0.76 | -1.37 | 0.76 | -1.37 | 0.90 | 0.21 |
| 2015 | 0.23 | 0.82 | -1.06 | 0.82 | -1.06 | 0.83 | 0.14 |
| 2016 | 0.83 | 1.54 | -0.07 | 1.54 | -0.07 | 1.47 | 0.90 |
| 2017 | 0.41 | 0.05 | -1.72 | 0.05 | -1.72 | 0.02 | -0.60 |
| 2018 | 0.05 | 0.22 | -1.60 | 0.22 | -1.60 | -0.30 | -0.91 |
| 2019 | 0.66 | 1.46 | -0.14 | 1.46 | -0.14 | 1.24 | 0.72 |
| 2020 | 0.02 | 0.12 | -0.55 | 0.12 | -0.55 | -0.79 | -1.07 |
| 2021 | 0.70 | 1.12 | -0.08 | 1.12 | -0.08 | 1.47 | 1.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.61

- Top 1% of name-days: -33% of the gross P&L (11% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.23% against 1.18%).
- Against the market: long side 0.99% a year (Sharpe 0.85), short side 0.14% (Sharpe 0.12; positive = its names lagged the market); long share 88%. Raw: long 8.84%, short -7.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 154% | 1.82% | 1.03 | 0.32 |
| mid | 21% | 0.25% | 0.29 | 0.33 |
| high | -75% | -0.88% | -0.76 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.047% | -4.0% | 2517 |
| GME@2004-01-02 | GME | 0.043% | 3.6% | 2285 |
| AMD@2004-01-02 | AMD | -0.037% | -3.2% | 1532 |
| MU@2004-01-02 | MU | -0.032% | -2.7% | 2517 |
| CROX@2006-02-08 | CROX | -0.032% | -2.7% | 2517 |
| NVDA@2004-01-02 | NVDA | -0.031% | -2.6% | 2517 |
| EXAS@2004-01-02 | EXAS | -0.029% | -2.5% | 2517 |
| MTSI@2012-03-15 | MTSI | 0.029% | 2.5% | 1677 |
| NFLX@2004-01-02 | NFLX | -0.029% | -2.4% | 2517 |
| SCS@2004-01-02 | SCS | 0.028% | 2.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00077 | 193.5% | -0.1486% | -1.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00083 | 168.1% | -0.1400% | -1.2% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00147 | 89.7% | 0.1319% | 1.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00042 | 295.4% | 0.1253% | 1.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00114 | 103.9% | 0.1184% | 1.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00117 | 99.8% | 0.1172% | 1.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00085 | 124.5% | -0.1054% | -0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00058 | 170.8% | 0.0993% | 0.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00084 | 112.2% | 0.0942% | 0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00069 | 134.8% | 0.0929% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.65 | 0.55 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **1,934**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
