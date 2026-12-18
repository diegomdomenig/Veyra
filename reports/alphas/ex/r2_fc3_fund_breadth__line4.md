# r2_fc3_fund_breadth__line4

Diagnostic: signal 4 alone as a magnitude (NI change / assets[4]), state from t_Q.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.12** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.10 / -0.10 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.14 / 0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -751% / 12% / -4% |
| rank IC (1 session ahead), mean | 0.0057 |
| IC information ratio, annualised | 2.02 |
| IC t-stat (Newey-West, 10 lags) | 6.20 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0057 / 6.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.35 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.53% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.13% / -0.08% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | 0.08 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.12 | 0.08 |
| residual Sharpe after momentum and reversal | -0.10 | 0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.14 | 0.11 |
| rank IC x 100 | 0.57 | 0.65 |
| IC t-stat | 6.20 | 6.04 |
| P&L t-stat, gross, unsmoothed | 0.35 | 0.23 |
| Sharpe, gross, best-net half-life | 0.03 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 | -0.27 |
| best-net half-life | 60 | 2 |
| style R² | 0.43 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.12 | **-0.10** | 0.25 | -0.02 | 0.37 |
| unsmoothed (h0) | 0.12 | -0.10 | 0.25 | -0.02 | 0.37 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.20 | -0.14 | 0.06 | 0.01 | -0.13 | 0.47 | 0.01 | 0.13 | 0.22 | -0.15 | -0.16 | 0.15 | -0.01 | 0.26 | 0.43 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | 0.12 | -0.60% | 0.56% | 4.4% |
| 2 | -0.30 | 0.09 | -0.57% | 0.48% | 3.8% |
| 5 | -0.32 | 0.05 | -0.61% | 0.45% | 3.5% |
| 10 | -0.34 | 0.02 | -0.64% | 0.42% | 3.3% |
| 20 | -0.32 | 0.01 | -0.62% | 0.39% | 3.1% |
| 40 | -0.30 | 0.01 | -0.59% | 0.36% | 2.8% |
| 60 | -0.26 | 0.03 | -0.53% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.57 | 0.56 | 0.53 | 0.52 | 0.52 | 0.50 | 0.50 | 0.50 | 0.48 | 0.48 | 0.50 | 0.49 | 0.48 | 0.47 | 0.46 | 0.46 | 0.46 | 0.45 | 0.45 | 0.45 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.71 | 0.44 | -0.09 | 0.44 | -0.09 | -0.05 | -0.43 |
| 2013 | 0.56 | 0.00 | -0.65 | 0.00 | -0.65 | -0.60 | -1.02 |
| 2014 | 0.66 | 0.36 | -0.27 | 0.36 | -0.27 | 0.83 | 0.44 |
| 2015 | 1.16 | 1.48 | 1.02 | 1.48 | 1.02 | 1.30 | 1.00 |
| 2016 | 0.57 | -0.22 | -0.69 | -0.22 | -0.69 | -0.97 | -1.24 |
| 2017 | 1.16 | 0.87 | 0.41 | 0.87 | 0.41 | 0.06 | -0.23 |
| 2018 | 0.08 | -1.35 | -1.91 | -1.35 | -1.91 | -0.79 | -1.12 |
| 2019 | -0.22 | -1.54 | -2.12 | -1.54 | -2.12 | -1.47 | -1.84 |
| 2020 | 0.20 | -0.73 | -1.02 | -0.73 | -1.02 | -0.38 | -0.62 |
| 2021 | 0.82 | 1.74 | 1.39 | 1.74 | 1.39 | 1.71 | 1.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.12

- Top 1% of name-days: -751% of the gross P&L (12% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.24% against 0.21%).
- Against the market: long side 0.30% a year (Sharpe 0.19), short side -0.10% (Sharpe -0.06; positive = its names lagged the market); long share 148%. Raw: long 8.17%, short -7.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -38% | -0.08% | -0.09 | 0.33 |
| mid | 33% | 0.07% | 0.08 | 0.34 |
| high | 105% | 0.22% | 0.23 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.043% | -20.3% | 565 |
| ARRY@2004-01-02 |  | -0.039% | -18.5% | 1023 |
| WTW@2004-01-02 | WW | 0.038% | 18.2% | 2411 |
| LE@2014-04-07 | LE | 0.036% | 16.9% | 1701 |
| WKHS@2016-01-07 | WKHS | -0.035% | -16.6% | 379 |
| SPWRA@2008-09-30 | SPWR | 0.035% | 16.5% | 2331 |
| CARA@2014-01-31 | CARA | -0.034% | -16.3% | 1382 |
| GME@2004-01-02 | GME | 0.034% | 16.0% | 2285 |
| AMD@2004-01-02 | AMD | 0.033% | 15.4% | 1532 |
| NBIX@2004-01-02 | NBIX | -0.032% | -15.3% | 2392 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00134 | 230.9% | 0.3093% | 14.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00146 | 130.4% | 0.1910% | 9.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00121 | 151.2% | -0.1831% | -8.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00105 | 170.8% | -0.1801% | -8.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00098 | 168.1% | -0.1647% | -7.8% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00157 | 92.5% | 0.1449% | 6.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00146 | 98.0% | 0.1430% | 6.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00144 | -92.8% | 0.1339% | 6.3% | yes |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00137 | 95.2% | 0.1305% | 6.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00108 | 120.1% | 0.1295% | 6.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.48 | 0.73 |

## Trials

Trials in this window, every evaluation counted: **59,012**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
