# r2_pr2_lowrisk_short_leg_kink

Minus the top-quintile hinges of iv63, SMAX and turnover (kink at 0.8), summed.

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.43 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.60 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -91% / 11% / -28% |
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 1.55 |
| IC t-stat (Newey-West, 10 lags) | 4.81 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0045 / 4.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.69 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.25 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / -0.12% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.58.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.11 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.55 | 0.11 |
| residual Sharpe after momentum and reversal | 0.43 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.21 |
| rank IC x 100 | 0.45 | 0.77 |
| IC t-stat | 4.81 | 5.60 |
| P&L t-stat, gross, unsmoothed | 1.69 | 0.33 |
| Sharpe, gross, best-net half-life | 0.27 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | -0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.62 | 0.86 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.56 | **0.43** | -0.08 | 0.14 | 0.12 |
| unsmoothed (h0) | 0.55 | 0.33 | -0.06 | 0.20 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.04 | -0.42 | -0.03 | 0.10 | -0.59 | -0.35 | -0.02 | -0.12 | 0.02 | 0.23 | 0.22 | 0.34 | 0.21 | -0.28 | 0.62 | 0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | 0.55 | -1.49% | 2.27% | 18.0% |
| 2 | -0.25 | 0.56 | -0.47% | 1.27% | 10.1% |
| 5 | -0.10 | 0.52 | -0.20% | 0.94% | 7.5% |
| 10 | -0.04 | 0.46 | -0.09% | 0.74% | 5.9% |
| 20 | -0.02 | 0.37 | -0.05% | 0.57% | 4.6% |
| 40 | -0.03 | 0.29 | -0.06% | 0.46% | 3.6% |
| 60 | -0.02 | 0.27 | -0.05% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.43 | 0.42 | 0.42 | 0.42 | 0.40 | 0.39 | 0.38 | 0.37 | 0.34 | 0.30 | 0.28 | 0.28 | 0.27 | 0.27 | 0.28 | 0.26 | 0.25 | 0.22 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.73 | 1.52 | 0.50 | 1.64 | -0.14 | 1.20 | 0.84 |
| 2013 | 0.26 | -0.36 | -1.54 | -0.48 | -2.56 | 0.04 | -0.38 |
| 2014 | 0.21 | 0.86 | -0.36 | 0.62 | -1.51 | 0.80 | 0.42 |
| 2015 | 0.31 | 0.69 | -0.43 | 0.85 | -0.98 | 0.71 | 0.35 |
| 2016 | 0.63 | 0.93 | -0.00 | 0.57 | -1.01 | 0.78 | 0.44 |
| 2017 | 0.47 | 0.14 | -0.85 | -0.07 | -1.73 | 0.78 | 0.43 |
| 2018 | 0.12 | -0.23 | -1.31 | 0.12 | -1.71 | -0.21 | -0.56 |
| 2019 | 0.69 | 1.45 | 0.56 | 1.53 | -0.06 | 0.77 | 0.46 |
| 2020 | 0.32 | 0.03 | -0.43 | 0.29 | -0.43 | -1.45 | -1.64 |
| 2021 | 0.76 | 1.18 | 0.53 | 1.00 | -0.11 | 1.12 | 0.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.56

- Top 1% of name-days: -91% of the gross P&L (11% of the absolute contributions); top 10 names: -28%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.13% against 1.05%).
- Against the market: long side 0.68% a year (Sharpe 0.69), short side 0.32% (Sharpe 0.28; positive = its names lagged the market); long share 68%. Raw: long 8.56%, short -7.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 160% | 1.68% | 1.05 | 0.32 |
| mid | 8% | 0.08% | 0.09 | 0.33 |
| high | -67% | -0.71% | -0.65 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.052% | -5.0% | 2517 |
| AMD@2004-01-02 | AMD | -0.045% | -4.3% | 1532 |
| MU@2004-01-02 | MU | -0.036% | -3.4% | 2517 |
| EXAS@2004-01-02 | EXAS | -0.036% | -3.4% | 2517 |
| CROX@2006-02-08 | CROX | -0.035% | -3.4% | 2517 |
| NFLX@2004-01-02 | NFLX | -0.034% | -3.3% | 2517 |
| TTD@2016-09-21 | TTD | -0.033% | -3.2% | 1024 |
| GME@2004-01-02 | GME | 0.033% | 3.1% | 2285 |
| TWLO@2016-06-23 | TWLO | -0.030% | -2.9% | 1087 |
| ETSY@2015-04-16 | ETSY | -0.029% | -2.8% | 1403 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00182 | 112.2% | 0.2037% | 1.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00091 | 193.5% | -0.1759% | -1.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00101 | 168.1% | -0.1705% | -1.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00111 | 103.9% | 0.1150% | 1.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00091 | 124.5% | -0.1127% | -1.1% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00131 | 83.9% | 0.1100% | 1.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00062 | 172.2% | -0.1073% | -1.0% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00119 | 89.7% | 0.1070% | 1.0% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00130 | -81.4% | -0.1061% | -1.0% | yes |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00123 | 83.4% | 0.1024% | 1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.55

- Top 1% of name-days: -79% of the gross P&L (11% of the absolute contributions); top 10 names: -27%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.12% against 1.03%).
- Against the market: long side 0.66% a year (Sharpe 0.68), short side 0.32% (Sharpe 0.27; positive = its names lagged the market); long share 67%. Raw: long 8.54%, short -7.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 146% | 1.51% | 1.01 | 0.33 |
| mid | 21% | 0.22% | 0.26 | 0.33 |
| high | -67% | -0.69% | -0.67 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.049% | -4.7% | 2517 |
| AMD@2004-01-02 | AMD | -0.041% | -4.0% | 1532 |
| CROX@2006-02-08 | CROX | -0.034% | -3.3% | 2517 |
| EXAS@2004-01-02 | EXAS | -0.033% | -3.2% | 2517 |
| GME@2004-01-02 | GME | 0.032% | 3.1% | 2285 |
| MU@2004-01-02 | MU | -0.032% | -3.1% | 2517 |
| TWLO@2016-06-23 | TWLO | -0.030% | -2.9% | 1087 |
| TTD@2016-09-21 | TTD | -0.030% | -2.9% | 1024 |
| NFLX@2004-01-02 | NFLX | -0.030% | -2.9% | 2517 |
| ETSY@2015-04-16 | ETSY | -0.029% | -2.8% | 1403 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00166 | 112.2% | 0.1866% | 1.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00088 | 193.5% | -0.1697% | -1.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00101 | 168.1% | -0.1692% | -1.6% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00123 | 83.9% | 0.1033% | 1.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00098 | 103.9% | 0.1017% | 1.0% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00113 | 89.7% | 0.1010% | 1.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00078 | 124.5% | -0.0972% | -0.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00056 | 172.2% | -0.0971% | -0.9% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00119 | -81.4% | -0.0966% | -0.9% | yes |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00114 | 83.4% | 0.0948% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.66 | 0.55 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **7,744**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
