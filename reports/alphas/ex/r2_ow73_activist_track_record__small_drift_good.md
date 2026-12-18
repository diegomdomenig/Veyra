# r2_ow73_activist_track_record__small_drift_good

OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2; less liquid half, drift record, good records only.

Family OW, catalogue idea OW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.36 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.39 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 236% / 51% / 196% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.13 |
| IC t-stat (Newey-West, 10 lags) | -0.41 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.19 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | 2.44% |
| daily turnover | 5.3% |
| cost-model cost a year | 5.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 4.95% / -1.38% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.44 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.39 | 0.44 |
| residual Sharpe after momentum and reversal | 0.36 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.42 |
| rank IC x 100 | -0.09 | -0.59 |
| IC t-stat | -0.41 | -3.40 |
| P&L t-stat, gross, unsmoothed | 1.19 | 1.36 |
| Sharpe, gross, best-net half-life | 0.39 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.37 |
| best-net half-life | 0 | 0 |
| style R² | 0.01 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.39 | **0.36** | -0.01 | 0.08 | 0.00 |
| unsmoothed (h0) | 0.39 | 0.36 | -0.01 | 0.08 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.02 | -0.03 | 0.01 | 0.04 | 0.03 | -0.01 | -0.05 | -0.03 | 0.05 | -0.00 | 0.02 | 0.03 | 0.04 | -0.03 | 0.01 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.28 | 0.39 | 2.44% | 0.67% | 5.3% |
| 2 | 0.19 | 0.29 | 1.63% | 0.59% | 4.7% |
| 5 | 0.11 | 0.20 | 0.96% | 0.54% | 4.3% |
| 10 | 0.16 | 0.25 | 1.35% | 0.50% | 4.0% |
| 20 | 0.15 | 0.24 | 1.21% | 0.47% | 3.8% |
| 40 | 0.14 | 0.23 | 0.96% | 0.43% | 3.4% |
| 60 | 0.18 | 0.28 | 1.17% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.09 | -0.09 | -0.11 | -0.07 | -0.06 | -0.03 | 0.01 | 0.04 | 0.04 | 0.02 | 0.01 | -0.03 | -0.00 | -0.03 | -0.05 | -0.13 | -0.09 | -0.12 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | -0.50 | -0.64 | -0.50 | -0.64 | -0.50 | -0.64 |
| 2013 | -0.28 | -0.37 | -0.45 | -0.37 | -0.45 | -0.37 | -0.45 |
| 2014 | 1.28 | -0.84 | -0.96 | -0.84 | -0.96 | -0.84 | -0.96 |
| 2015 | -0.47 | 2.11 | 2.01 | 2.11 | 2.01 | 2.11 | 2.01 |
| 2016 | -0.52 | 1.20 | 1.12 | 1.20 | 1.12 | 1.20 | 1.12 |
| 2017 | 0.15 | 1.36 | 1.28 | 1.36 | 1.28 | 1.36 | 1.28 |
| 2018 | -0.60 | 0.26 | 0.11 | 0.26 | 0.11 | 0.26 | 0.11 |
| 2019 | 0.52 | -0.65 | -0.78 | -0.65 | -0.78 | -0.65 | -0.78 |
| 2020 | -1.40 | -0.44 | -0.53 | -0.44 | -0.53 | -0.44 | -0.53 |
| 2021 | 0.54 | 0.72 | 0.61 | 0.72 | 0.61 | 0.72 | 0.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.39

- Top 1% of name-days: 236% of the gross P&L (51% of the absolute contributions); top 10 names: 196%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 3.18% against 3.35%).
- Against the market: long side 4.95% a year (Sharpe 0.57), short side -1.38% (Sharpe -0.56; positive = its names lagged the market); long share 139%. Raw: long 11.94%, short -8.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 1.74% | 0.25 | 0.40 |
| mid | 76% | 2.54% | 0.39 | 0.34 |
| high | -28% | -0.93% | -0.68 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLOX@2012-04-20 |  | 1.028% | 30.7% | 857 |
| BETR@2015-08-05 |  | 0.956% | 28.5% | 352 |
| VVI@2004-01-02 | VVI | 0.919% | 27.4% | 2410 |
| MDAS@2007-12-13 |  | 0.868% | 25.9% | 974 |
| TQNT@2004-01-02 |  | 0.796% | 23.8% | 638 |
| ALKS@2004-01-02 | ALKS | 0.775% | 23.1% | 2410 |
| EVH@2015-06-05 | EVH | 0.742% | 22.1% | 1283 |
| WMO@2004-01-02 | WPP | -0.741% | -22.1% | 827 |
| LOCK@2012-10-03 |  | 0.619% | 18.5% | 811 |
| RCII@2004-01-02 | RCII | 0.590% | 17.6% | 2410 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.12697 | 71.6% | 9.0873% | 27.1% |  |
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.33425 | 24.4% | 8.1434% | 24.3% |  |
| 2015-11-02 | MDAS@2007-12-13 | MDAS | 0.20438 | 30.9% | 6.3179% | 18.9% |  |
| 2021-11-17 | ABG@2004-01-02 | ABG | 0.40333 | -9.4% | -3.7927% | -11.3% |  |
| 2013-02-04 | VVI@2004-01-02 | VVI | 0.34316 | -10.3% | -3.5315% | -10.6% |  |
| 2021-02-25 | TSAI@2004-01-02 | ACIW | 0.38109 | -9.2% | -3.5046% | -10.5% |  |
| 2013-07-25 | TQNT@2004-01-02 | TQNT | 0.18474 | 17.5% | 3.2377% | 9.7% |  |
| 2013-02-05 | VVI@2004-01-02 | VVI | 0.34488 | 9.2% | 3.1786% | 9.5% |  |
| 2013-10-29 | NSI@2004-05-11 | NTRI | 0.14904 | 20.7% | 3.0860% | 9.2% |  |
| 2018-12-10 | NSI@2004-05-11 | NTRI | 0.10996 | 27.7% | 3.0479% | 9.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | -0.32 | -0.51 |

## Trials

Trials in this window, every evaluation counted: **66,159**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
