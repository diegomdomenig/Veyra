# r2_ps18_lowvol_move_rev__split

One book: thin-volume weights clip(1 - av, 0, 2) in the more liquid half, the mirror clip(1 + av, 0, 2) in the less liquid half, k = 3.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.05** |
| Sharpe, gross, unsmoothed | 1.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.75 / 0.75 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.07 / 1.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 12% / -0% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.35 |
| IC t-stat (Newey-West, 10 lags) | 0.95 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 0.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.61 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.06 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -1.46 |
| annual return, net of 5 bps | -0.45% |
| daily turnover | 23.6% |
| cost-model cost a year | 7.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.58% / 1.20% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.05 | 0.82 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.05 | 0.82 |
| residual Sharpe after momentum and reversal | 0.75 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 1.07 | 0.84 |
| rank IC x 100 | 0.14 | 0.28 |
| IC t-stat | 0.95 | 1.49 |
| P&L t-stat, gross, unsmoothed | 2.61 | 2.36 |
| Sharpe, gross, best-net half-life | 0.75 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | -0.07 |
| best-net half-life | 10 | 20 |
| style R² | 0.62 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.05 | **0.75** | -0.01 | 0.72 | 0.74 |
| unsmoothed (h0) | 1.05 | 0.75 | -0.01 | 0.72 | 0.74 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.36 | 0.06 | -0.10 | 0.05 | 0.29 | -0.24 | -0.66 | -0.07 | -0.27 | 0.14 | 0.25 | 0.16 | 0.17 | -0.01 | 0.62 | -1.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.06 | 1.05 | -6.44% | 9.48% | 75.3% |
| 2 | -0.74 | 0.98 | -2.57% | 5.71% | 45.3% |
| 5 | -0.33 | 0.86 | -1.18% | 4.01% | 31.8% |
| 10 | -0.12 | 0.75 | -0.45% | 2.97% | 23.6% |
| 20 | -0.13 | 0.51 | -0.49% | 2.17% | 17.2% |
| 40 | -0.24 | 0.22 | -0.96% | 1.60% | 12.7% |
| 60 | -0.32 | 0.06 | -1.35% | 1.36% | 10.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.04 | -0.06 | -0.15 | -0.09 | 0.01 | -0.18 | -0.21 | -0.14 | 0.04 | 0.21 | 0.08 | -0.05 | -0.11 | -0.06 | 0.02 | 0.02 | -0.01 | -0.17 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.82 | 4.40 | -2.12 | 4.40 | -2.12 | 1.83 | 0.32 |
| 2013 | 0.36 | 2.47 | -5.21 | 2.47 | -5.21 | 0.42 | -1.48 |
| 2014 | -0.08 | -0.44 | -5.34 | -0.44 | -5.34 | -0.70 | -1.82 |
| 2015 | 0.26 | 0.96 | -3.38 | 0.96 | -3.38 | -0.55 | -1.56 |
| 2016 | -0.45 | 0.11 | -4.44 | 0.11 | -4.44 | 0.90 | -0.35 |
| 2017 | 0.26 | 1.33 | -4.14 | 1.33 | -4.14 | 1.08 | -0.37 |
| 2018 | 0.19 | 1.31 | -3.79 | 1.31 | -3.79 | 0.23 | -1.13 |
| 2019 | -0.59 | -0.67 | -5.30 | -0.67 | -5.30 | 2.20 | 0.87 |
| 2020 | 0.82 | 2.38 | 1.02 | 2.38 | 1.02 | 1.35 | 0.94 |
| 2021 | -0.21 | 0.24 | -2.21 | 0.24 | -2.21 | 1.19 | 0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.05

- Top 1% of name-days: 52% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 3.25% against 3.29%).
- Against the market: long side 1.76% a year (Sharpe 1.05), short side 1.54% (Sharpe 0.99; positive = its names lagged the market); long share 53%. Raw: long 9.64%, short -6.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 1.03% | 0.81 | 0.36 |
| mid | 38% | 1.24% | 0.90 | 0.34 |
| high | 31% | 1.02% | 0.86 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SLCA@2012-02-01 | SLCA | 0.034% | 1.0% | 1738 |
| ICPT@2012-10-11 | ICPT | -0.032% | -1.0% | 2012 |
| XONE@2013-02-07 |  | -0.030% | -0.9% | 1183 |
| GCO@2004-01-02 | GCO | 0.029% | 0.9% | 2517 |
| UNFI@2004-01-02 | UNFI | -0.029% | -0.9% | 2517 |
| PBYI@2012-10-19 | PBYI | 0.028% | 0.9% | 1950 |
| COKE@2004-01-02 | COKE | -0.027% | -0.8% | 2517 |
| QSII@2004-01-02 | NXGN | 0.027% | 0.8% | 2517 |
| GME@2004-01-02 | GME | -0.026% | -0.8% | 2283 |
| WYNw@2006-07-19 | TNL | 0.025% | 0.7% | 2516 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00083 | 295.4% | 0.2463% | 0.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00086 | 281.1% | -0.2427% | -0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00115 | 193.5% | 0.2222% | 0.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00122 | 172.2% | 0.2094% | 0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00085 | 230.9% | -0.1972% | -0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00110 | 145.0% | 0.1601% | 0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00084 | 171.6% | 0.1438% | 0.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00078 | 168.1% | 0.1318% | 0.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00098 | 121.7% | 0.1192% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00100 | 119.6% | 0.1192% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.17 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **18,860**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
