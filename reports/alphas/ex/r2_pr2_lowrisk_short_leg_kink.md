# r2_pr2_lowrisk_short_leg_kink

Minus the top-quintile hinges of iv63, SMAX and turnover (kink at 0.8), summed.

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.41 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.56 / 0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -100% / 11% / -31% |
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 1.49 |
| IC t-stat (Newey-West, 10 lags) | 4.66 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0044 / 4.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.61 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | -0.11% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.24% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / -0.13% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.50.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.10 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.52 | 0.10 |
| residual Sharpe after momentum and reversal | 0.41 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.21 |
| rank IC x 100 | 0.44 | 0.78 |
| IC t-stat | 4.66 | 5.62 |
| P&L t-stat, gross, unsmoothed | 1.61 | 0.30 |
| Sharpe, gross, best-net half-life | 0.34 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | -0.12 |
| best-net half-life | 20 | 60 |
| style R² | 0.57 | 0.86 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.53 | **0.41** | -0.08 | 0.15 | 0.12 |
| unsmoothed (h0) | 0.52 | 0.30 | -0.06 | 0.20 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.10 | -0.38 | -0.05 | 0.12 | -0.55 | -0.29 | -0.10 | -0.08 | -0.05 | 0.16 | 0.23 | 0.31 | 0.11 | -0.23 | 0.57 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.83 | 0.52 | -1.54% | 2.27% | 18.0% |
| 2 | -0.28 | 0.53 | -0.52% | 1.27% | 10.1% |
| 5 | -0.12 | 0.50 | -0.24% | 0.94% | 7.5% |
| 10 | -0.07 | 0.43 | -0.13% | 0.74% | 5.9% |
| 20 | -0.05 | 0.34 | -0.11% | 0.57% | 4.5% |
| 40 | -0.06 | 0.25 | -0.14% | 0.46% | 3.6% |
| 60 | -0.06 | 0.23 | -0.13% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.42 | 0.41 | 0.41 | 0.42 | 0.39 | 0.38 | 0.37 | 0.36 | 0.33 | 0.30 | 0.27 | 0.27 | 0.27 | 0.26 | 0.28 | 0.26 | 0.24 | 0.22 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.71 | 1.63 | 0.58 | 1.78 | -0.04 | 1.28 | 0.79 |
| 2013 | 0.29 | -0.38 | -1.54 | -0.42 | -2.48 | 0.20 | -0.35 |
| 2014 | 0.20 | 0.89 | -0.32 | 0.71 | -1.40 | 0.72 | 0.19 |
| 2015 | 0.28 | 0.72 | -0.37 | 0.80 | -0.98 | 0.82 | 0.30 |
| 2016 | 0.60 | 0.89 | -0.04 | 0.41 | -1.16 | 0.79 | 0.33 |
| 2017 | 0.43 | 0.06 | -0.93 | -0.14 | -1.82 | 0.32 | -0.15 |
| 2018 | 0.11 | -0.23 | -1.29 | 0.08 | -1.71 | -0.20 | -0.69 |
| 2019 | 0.68 | 1.34 | 0.46 | 1.41 | -0.15 | 0.79 | 0.38 |
| 2020 | 0.31 | -0.06 | -0.52 | 0.20 | -0.52 | -1.03 | -1.27 |
| 2021 | 0.78 | 1.16 | 0.51 | 1.00 | -0.11 | 1.13 | 0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.53

- Top 1% of name-days: -100% of the gross P&L (11% of the absolute contributions); top 10 names: -31%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.07% against 1.00%).
- Against the market: long side 0.74% a year (Sharpe 0.73), short side 0.21% (Sharpe 0.18; positive = its names lagged the market); long share 78%. Raw: long 8.59%, short -7.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 168% | 1.68% | 1.02 | 0.32 |
| mid | 12% | 0.12% | 0.14 | 0.33 |
| high | -80% | -0.80% | -0.69 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.054% | -5.4% | 2517 |
| AMD@2004-01-02 | AMD | -0.046% | -4.6% | 1532 |
| NFLX@2004-01-02 | NFLX | -0.037% | -3.7% | 2517 |
| EXAS@2004-01-02 | EXAS | -0.037% | -3.7% | 2517 |
| MU@2004-01-02 | MU | -0.037% | -3.7% | 2517 |
| CROX@2006-02-08 | CROX | -0.034% | -3.4% | 2517 |
| TTD@2016-09-21 | TTD | -0.034% | -3.4% | 1024 |
| GME@2004-01-02 | GME | 0.032% | 3.2% | 2285 |
| TWLO@2016-06-23 | TWLO | -0.031% | -3.1% | 1087 |
| AA@2004-01-02 | AA | -0.029% | -2.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00183 | 112.2% | 0.2053% | 2.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00089 | 193.5% | -0.1731% | -1.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00095 | 168.1% | -0.1604% | -1.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00110 | 103.9% | 0.1145% | 1.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00091 | 124.5% | -0.1129% | -1.1% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00123 | 89.7% | 0.1105% | 1.1% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00133 | -81.4% | -0.1083% | -1.1% | yes |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00126 | 83.9% | 0.1053% | 1.1% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00124 | 83.4% | 0.1034% | 1.0% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.00216 | -44.4% | 0.0959% | 1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.52

- Top 1% of name-days: -85% of the gross P&L (11% of the absolute contributions); top 10 names: -23%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.05% against 0.97%).
- Against the market: long side 0.71% a year (Sharpe 0.72), short side 0.21% (Sharpe 0.18; positive = its names lagged the market); long share 77%. Raw: long 8.56%, short -7.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 156% | 1.51% | 0.99 | 0.32 |
| mid | 25% | 0.24% | 0.29 | 0.33 |
| high | -81% | -0.78% | -0.72 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.050% | -5.2% | 2517 |
| AMD@2004-01-02 | AMD | -0.042% | -4.3% | 1532 |
| EXAS@2004-01-02 | EXAS | -0.036% | -3.7% | 2517 |
| NFLX@2004-01-02 | NFLX | -0.033% | -3.4% | 2517 |
| MU@2004-01-02 | MU | -0.033% | -3.4% | 2517 |
| CROX@2006-02-08 | CROX | -0.032% | -3.3% | 2517 |
| GME@2004-01-02 | GME | 0.032% | 3.3% | 2285 |
| TWLO@2016-06-23 | TWLO | -0.030% | -3.1% | 1087 |
| TTD@2016-09-21 | TTD | -0.030% | -3.1% | 1024 |
| BCEI@2011-12-15 |  | 0.029% | 3.0% | 1544 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00167 | 112.2% | 0.1871% | 1.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00086 | 193.5% | -0.1674% | -1.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00095 | 168.1% | -0.1594% | -1.6% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00117 | 89.7% | 0.1049% | 1.1% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00124 | 83.9% | 0.1042% | 1.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00098 | 103.9% | 0.1023% | 1.1% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00122 | -81.4% | -0.0990% | -1.0% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00079 | 124.5% | -0.0980% | -1.0% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00115 | 83.4% | 0.0956% | 1.0% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.00201 | -44.4% | 0.0892% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.64 | 0.54 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **1,836**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
