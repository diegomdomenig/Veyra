# r2_fc3_fund_breadth__line4

Diagnostic: signal 4 alone as a magnitude (NI change / assets[4]), state from t_Q.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.13** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.09 / -0.09 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.15 / 0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -680% / 12% / -3% |
| rank IC (1 session ahead), mean | 0.0057 |
| IC information ratio, annualised | 2.01 |
| IC t-stat (Newey-West, 10 lags) | 6.16 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0057 / 6.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.39 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -0.54% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / -0.10% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | 0.08 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.13 | 0.08 |
| residual Sharpe after momentum and reversal | -0.09 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.15 | 0.12 |
| rank IC x 100 | 0.57 | 0.65 |
| IC t-stat | 6.16 | 6.00 |
| P&L t-stat, gross, unsmoothed | 0.39 | 0.26 |
| Sharpe, gross, best-net half-life | 0.03 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | -0.26 |
| best-net half-life | 60 | 0 |
| style R² | 0.43 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.13 | **-0.09** | 0.25 | -0.02 | 0.37 |
| unsmoothed (h0) | 0.13 | -0.09 | 0.25 | -0.02 | 0.37 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.20 | -0.14 | 0.05 | 0.01 | -0.13 | 0.48 | 0.00 | 0.13 | 0.22 | -0.15 | -0.16 | 0.15 | -0.01 | 0.26 | 0.43 | -0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | 0.13 | -0.58% | 0.56% | 4.4% |
| 2 | -0.30 | 0.09 | -0.56% | 0.48% | 3.8% |
| 5 | -0.32 | 0.05 | -0.61% | 0.45% | 3.5% |
| 10 | -0.33 | 0.02 | -0.63% | 0.42% | 3.3% |
| 20 | -0.31 | 0.02 | -0.61% | 0.39% | 3.1% |
| 40 | -0.29 | 0.02 | -0.57% | 0.36% | 2.8% |
| 60 | -0.27 | 0.03 | -0.54% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.57 | 0.55 | 0.53 | 0.52 | 0.52 | 0.50 | 0.49 | 0.49 | 0.47 | 0.47 | 0.49 | 0.48 | 0.47 | 0.46 | 0.45 | 0.45 | 0.45 | 0.45 | 0.45 | 0.44 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.71 | 0.39 | -0.13 | 0.39 | -0.13 | -0.04 | -0.42 |
| 2013 | 0.54 | 0.03 | -0.63 | 0.03 | -0.63 | -0.58 | -0.99 |
| 2014 | 0.67 | 0.42 | -0.20 | 0.42 | -0.20 | 0.84 | 0.45 |
| 2015 | 1.16 | 1.44 | 0.98 | 1.44 | 0.98 | 1.28 | 0.99 |
| 2016 | 0.57 | -0.27 | -0.74 | -0.27 | -0.74 | -0.99 | -1.26 |
| 2017 | 1.16 | 0.86 | 0.39 | 0.86 | 0.39 | 0.03 | -0.26 |
| 2018 | 0.05 | -1.42 | -1.99 | -1.42 | -1.99 | -0.78 | -1.12 |
| 2019 | -0.22 | -1.55 | -2.12 | -1.55 | -2.12 | -1.49 | -1.86 |
| 2020 | 0.19 | -0.70 | -0.99 | -0.70 | -0.99 | -0.38 | -0.61 |
| 2021 | 0.85 | 1.88 | 1.53 | 1.88 | 1.53 | 1.70 | 1.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.13

- Top 1% of name-days: -680% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.26% against 0.23%).
- Against the market: long side 0.30% a year (Sharpe 0.20), short side -0.09% (Sharpe -0.06; positive = its names lagged the market); long share 139%. Raw: long 8.18%, short -7.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -35% | -0.08% | -0.09 | 0.33 |
| mid | 39% | 0.09% | 0.10 | 0.34 |
| high | 96% | 0.22% | 0.23 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.043% | -18.7% | 565 |
| WTW@2004-01-02 | WW | 0.039% | 16.9% | 2411 |
| ARRY@2004-01-02 |  | -0.039% | -16.9% | 1023 |
| LE@2014-04-07 | LE | 0.036% | 15.6% | 1654 |
| WKHS@2016-01-07 | WKHS | -0.035% | -15.2% | 379 |
| SPWRA@2008-09-30 | SPWR | 0.035% | 15.1% | 2331 |
| CARA@2014-01-31 | CARA | -0.034% | -14.9% | 1382 |
| GME@2004-01-02 | GME | 0.034% | 14.7% | 2285 |
| AMD@2004-01-02 | AMD | 0.033% | 14.1% | 1532 |
| NBIX@2004-01-02 | NBIX | -0.032% | -14.1% | 2392 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00137 | 230.9% | 0.3153% | 13.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00147 | 130.4% | 0.1914% | 8.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00122 | 151.2% | -0.1840% | -8.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00106 | 170.8% | -0.1802% | -7.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00098 | 168.1% | -0.1646% | -7.1% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00157 | 92.5% | 0.1448% | 6.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00145 | 98.0% | 0.1425% | 6.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00144 | -92.8% | 0.1340% | 5.8% | yes |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00137 | 95.2% | 0.1302% | 5.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00108 | 120.1% | 0.1301% | 5.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.48 | 0.73 |

## Trials

Trials in this window, every evaluation counted: **21,604**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
