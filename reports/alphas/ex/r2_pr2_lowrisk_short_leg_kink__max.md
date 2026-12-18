# r2_pr2_lowrisk_short_leg_kink__max

Minus the largest of the three hinges (any one tail), kink at 0.8.

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.43 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.61 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -83% / 11% / -28% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 1.61 |
| IC t-stat (Newey-West, 10 lags) | 4.99 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0046 / 4.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | -0.10% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / -0.14% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.58.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.12 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.57 | 0.12 |
| residual Sharpe after momentum and reversal | 0.43 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.22 |
| rank IC x 100 | 0.46 | 0.76 |
| IC t-stat | 4.99 | 5.64 |
| P&L t-stat, gross, unsmoothed | 1.73 | 0.36 |
| Sharpe, gross, best-net half-life | 0.26 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | -0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.61 | 0.86 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.57 | **0.43** | -0.07 | 0.14 | 0.12 |
| unsmoothed (h0) | 0.57 | 0.33 | -0.05 | 0.20 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.04 | -0.42 | -0.03 | 0.10 | -0.58 | -0.35 | -0.03 | -0.11 | 0.01 | 0.23 | 0.22 | 0.34 | 0.21 | -0.27 | 0.61 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.85 | 0.57 | -1.53% | 2.31% | 18.3% |
| 2 | -0.28 | 0.57 | -0.51% | 1.30% | 10.3% |
| 5 | -0.13 | 0.53 | -0.24% | 0.96% | 7.6% |
| 10 | -0.07 | 0.46 | -0.14% | 0.76% | 6.0% |
| 20 | -0.05 | 0.36 | -0.11% | 0.59% | 4.7% |
| 40 | -0.05 | 0.28 | -0.11% | 0.47% | 3.7% |
| 60 | -0.04 | 0.26 | -0.10% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.44 | 0.44 | 0.43 | 0.43 | 0.41 | 0.40 | 0.39 | 0.38 | 0.35 | 0.31 | 0.29 | 0.29 | 0.28 | 0.28 | 0.29 | 0.27 | 0.26 | 0.23 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.72 | 1.53 | 0.46 | 1.60 | -0.28 | 1.24 | 0.86 |
| 2013 | 0.26 | -0.38 | -1.64 | -0.48 | -2.67 | 0.07 | -0.38 |
| 2014 | 0.20 | 0.70 | -0.58 | 0.48 | -1.75 | 0.72 | 0.33 |
| 2015 | 0.36 | 0.77 | -0.39 | 0.94 | -0.97 | 0.74 | 0.36 |
| 2016 | 0.59 | 0.77 | -0.22 | 0.41 | -1.25 | 0.60 | 0.24 |
| 2017 | 0.54 | 0.34 | -0.70 | 0.18 | -1.57 | 0.78 | 0.42 |
| 2018 | 0.12 | -0.30 | -1.43 | 0.02 | -1.90 | -0.26 | -0.63 |
| 2019 | 0.69 | 1.44 | 0.53 | 1.53 | -0.09 | 0.84 | 0.52 |
| 2020 | 0.35 | 0.12 | -0.36 | 0.37 | -0.38 | -1.41 | -1.60 |
| 2021 | 0.76 | 1.20 | 0.51 | 1.02 | -0.16 | 1.07 | 0.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.57

- Top 1% of name-days: -83% of the gross P&L (11% of the absolute contributions); top 10 names: -28%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.12% against 1.04%).
- Against the market: long side 0.68% a year (Sharpe 0.69), short side 0.31% (Sharpe 0.28; positive = its names lagged the market); long share 69%. Raw: long 8.56%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 146% | 1.52% | 1.02 | 0.33 |
| mid | 21% | 0.22% | 0.27 | 0.32 |
| high | -67% | -0.69% | -0.64 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.053% | -5.1% | 2517 |
| AMD@2004-01-02 | AMD | -0.050% | -4.8% | 1532 |
| MU@2004-01-02 | MU | -0.038% | -3.7% | 2517 |
| NFLX@2004-01-02 | NFLX | -0.036% | -3.5% | 2517 |
| TTD@2016-09-21 | TTD | -0.032% | -3.1% | 1024 |
| GME@2004-01-02 | GME | 0.030% | 2.9% | 2285 |
| CROX@2006-02-08 | CROX | -0.030% | -2.9% | 2517 |
| TWLO@2016-06-23 | TWLO | -0.030% | -2.9% | 1087 |
| TTWO@2004-01-02 | TTWO | -0.029% | -2.7% | 2517 |
| KBH@2004-01-02 | KBH | -0.028% | -2.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00177 | 112.2% | 0.1983% | 1.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00083 | 193.5% | -0.1612% | -1.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00090 | 168.1% | -0.1520% | -1.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00088 | 124.5% | -0.1100% | -1.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00105 | 103.9% | 0.1095% | 1.1% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00127 | 83.9% | 0.1068% | 1.0% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00116 | 89.7% | 0.1038% | 1.0% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.00233 | -44.4% | 0.1037% | 1.0% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00123 | 83.4% | 0.1024% | 1.0% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00125 | -81.4% | -0.1019% | -1.0% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.57

- Top 1% of name-days: -64% of the gross P&L (11% of the absolute contributions); top 10 names: -21%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.11% against 1.03%).
- Against the market: long side 0.65% a year (Sharpe 0.67), short side 0.32% (Sharpe 0.27; positive = its names lagged the market); long share 67%. Raw: long 8.53%, short -7.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 133% | 1.36% | 0.98 | 0.33 |
| mid | 33% | 0.34% | 0.42 | 0.32 |
| high | -65% | -0.67% | -0.65 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.049% | -4.7% | 2517 |
| AMD@2004-01-02 | AMD | -0.046% | -4.5% | 1532 |
| MU@2004-01-02 | MU | -0.035% | -3.4% | 2517 |
| NFLX@2004-01-02 | NFLX | -0.032% | -3.1% | 2517 |
| GME@2004-01-02 | GME | 0.030% | 2.9% | 2285 |
| TWLO@2016-06-23 | TWLO | -0.029% | -2.9% | 1087 |
| CROX@2006-02-08 | CROX | -0.029% | -2.8% | 2517 |
| TTD@2016-09-21 | TTD | -0.028% | -2.8% | 1024 |
| EXAS@2004-01-02 | EXAS | -0.027% | -2.6% | 2517 |
| BKE@2004-01-02 | BKE | 0.027% | 2.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00162 | 112.2% | 0.1819% | 1.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00083 | 193.5% | -0.1615% | -1.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00092 | 168.1% | -0.1540% | -1.5% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00119 | 83.9% | 0.0999% | 1.0% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00109 | 89.7% | 0.0980% | 1.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00093 | 103.9% | 0.0971% | 0.9% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.00218 | -44.4% | 0.0970% | 0.9% |  |
| 2014-06-02 | OIS@2004-01-02 | OIS | -0.00224 | -42.7% | 0.0955% | 0.9% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00113 | 83.4% | 0.0945% | 0.9% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00114 | -81.4% | -0.0929% | -0.9% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.66 | 0.55 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **8,360**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
