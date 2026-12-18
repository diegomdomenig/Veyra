# r2_pr2_lowrisk_short_leg_kink__k70

As the main one, kink at 0.7.

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.53 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.66 / 0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -41% / 11% / -16% |
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 1.36 |
| IC t-stat (Newey-West, 10 lags) | 4.20 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0042 / 4.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.88 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.16 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | 0.02% |
| daily turnover | 5.9% |
| cost-model cost a year | 1.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.95% / 0.01% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.45.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.14 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.64 | 0.14 |
| residual Sharpe after momentum and reversal | 0.53 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.23 |
| rank IC x 100 | 0.42 | 0.86 |
| IC t-stat | 4.20 | 5.17 |
| P&L t-stat, gross, unsmoothed | 1.88 | 0.41 |
| Sharpe, gross, best-net half-life | 0.50 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | -0.12 |
| best-net half-life | 10 | 20 |
| style R² | 0.57 | 0.87 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.64 | **0.53** | -0.10 | 0.15 | 0.14 |
| unsmoothed (h0) | 0.64 | 0.42 | -0.08 | 0.22 | 0.21 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.13 | -0.37 | -0.09 | 0.13 | -0.51 | -0.28 | -0.14 | -0.09 | -0.08 | 0.23 | 0.26 | 0.29 | 0.23 | -0.24 | 0.57 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.70 | 0.64 | -1.37% | 2.36% | 18.7% |
| 2 | -0.16 | 0.64 | -0.30% | 1.29% | 10.2% |
| 5 | -0.03 | 0.59 | -0.05% | 0.95% | 7.5% |
| 10 | 0.01 | 0.50 | 0.02% | 0.74% | 5.9% |
| 20 | -0.00 | 0.39 | -0.00% | 0.57% | 4.6% |
| 40 | -0.04 | 0.27 | -0.08% | 0.45% | 3.6% |
| 60 | -0.04 | 0.24 | -0.09% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.40 | 0.39 | 0.39 | 0.40 | 0.38 | 0.36 | 0.37 | 0.36 | 0.31 | 0.28 | 0.24 | 0.24 | 0.22 | 0.22 | 0.24 | 0.22 | 0.20 | 0.17 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.75 | 1.47 | 0.48 | 1.54 | -0.23 | 1.46 | 0.88 |
| 2013 | 0.24 | -0.62 | -1.80 | -0.57 | -2.73 | -0.33 | -1.03 |
| 2014 | 0.28 | 1.02 | -0.19 | 0.83 | -1.32 | 0.94 | 0.24 |
| 2015 | 0.29 | 0.80 | -0.32 | 0.91 | -0.97 | 0.85 | 0.16 |
| 2016 | 0.82 | 1.81 | 0.88 | 1.51 | -0.12 | 1.45 | 0.87 |
| 2017 | 0.44 | 0.07 | -0.95 | 0.11 | -1.64 | 0.07 | -0.54 |
| 2018 | 0.03 | -0.20 | -1.28 | 0.13 | -1.73 | -0.24 | -0.86 |
| 2019 | 0.66 | 1.75 | 0.85 | 1.59 | -0.03 | 1.34 | 0.81 |
| 2020 | 0.04 | -0.16 | -0.58 | 0.16 | -0.51 | -0.75 | -1.03 |
| 2021 | 0.68 | 1.47 | 0.79 | 1.19 | -0.00 | 1.55 | 1.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.64

- Top 1% of name-days: -41% of the gross P&L (11% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 1.29% against 1.24%).
- Against the market: long side 0.95% a year (Sharpe 0.83), short side 0.24% (Sharpe 0.21; positive = its names lagged the market); long share 80%. Raw: long 8.82%, short -7.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 161% | 1.99% | 1.09 | 0.32 |
| mid | 7% | 0.08% | 0.09 | 0.33 |
| high | -68% | -0.84% | -0.72 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.048% | -3.9% | 2517 |
| GME@2004-01-02 | GME | 0.044% | 3.6% | 2285 |
| AMD@2004-01-02 | AMD | -0.039% | -3.2% | 1532 |
| MU@2004-01-02 | MU | -0.034% | -2.8% | 2517 |
| NVDA@2004-01-02 | NVDA | -0.033% | -2.7% | 2517 |
| CROX@2006-02-08 | CROX | -0.033% | -2.7% | 2517 |
| NFLX@2004-01-02 | NFLX | -0.030% | -2.4% | 2517 |
| MTSI@2012-03-15 | MTSI | 0.029% | 2.4% | 1677 |
| ETSY@2015-04-16 | ETSY | -0.029% | -2.3% | 1403 |
| PANW@2012-07-20 | PANW | -0.029% | -2.3% | 2074 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00080 | 193.5% | -0.1542% | -1.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00091 | 168.1% | -0.1524% | -1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00049 | 295.4% | 0.1457% | 1.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00132 | 103.9% | 0.1370% | 1.1% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00145 | 89.7% | 0.1303% | 1.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00109 | 99.8% | 0.1089% | 0.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00083 | 124.5% | -0.1029% | -0.8% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00152 | 66.3% | 0.1009% | 0.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00089 | 112.2% | 0.0995% | 0.8% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.00205 | -44.4% | 0.0912% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.64

- Top 1% of name-days: -33% of the gross P&L (11% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 1.30% against 1.24%).
- Against the market: long side 0.95% a year (Sharpe 0.82), short side 0.24% (Sharpe 0.20; positive = its names lagged the market); long share 80%. Raw: long 8.83%, short -7.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 148% | 1.84% | 1.06 | 0.32 |
| mid | 19% | 0.23% | 0.27 | 0.33 |
| high | -67% | -0.83% | -0.74 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.045% | -3.7% | 2517 |
| GME@2004-01-02 | GME | 0.043% | 3.5% | 2285 |
| AMD@2004-01-02 | AMD | -0.036% | -2.9% | 1532 |
| CROX@2006-02-08 | CROX | -0.032% | -2.6% | 2517 |
| MU@2004-01-02 | MU | -0.031% | -2.5% | 2517 |
| NVDA@2004-01-02 | NVDA | -0.031% | -2.5% | 2517 |
| EXAS@2004-01-02 | EXAS | -0.029% | -2.3% | 2517 |
| MTSI@2012-03-15 | MTSI | 0.028% | 2.3% | 1677 |
| ETSY@2015-04-16 | ETSY | -0.027% | -2.2% | 1403 |
| PANW@2012-07-20 | PANW | -0.027% | -2.2% | 2074 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00077 | 193.5% | -0.1499% | -1.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00089 | 168.1% | -0.1490% | -1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00044 | 295.4% | 0.1305% | 1.1% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00143 | 89.7% | 0.1285% | 1.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00112 | 103.9% | 0.1165% | 0.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00116 | 99.8% | 0.1160% | 0.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00083 | 124.5% | -0.1039% | -0.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00083 | 112.2% | 0.0931% | 0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00068 | 134.8% | 0.0922% | 0.7% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00138 | 66.3% | 0.0915% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.68 | 0.57 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **8,122**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
