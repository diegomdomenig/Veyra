# r2_ow73_activist_track_record__small_good

OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2; less liquid half, good records only.

Family OW, catalogue idea OW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.34** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.34 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.33 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 256% / 51% / 228% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.03 |
| IC t-stat (Newey-West, 10 lags) | 0.09 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.04 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | 1.93% |
| daily turnover | 5.3% |
| cost-model cost a year | 5.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 4.50% / -1.45% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.34 | 0.38 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.34 | 0.38 |
| residual Sharpe after momentum and reversal | 0.34 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.37 |
| rank IC x 100 | 0.02 | -0.61 |
| IC t-stat | 0.09 | -3.55 |
| P&L t-stat, gross, unsmoothed | 1.04 | 1.20 |
| Sharpe, gross, best-net half-life | 0.34 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.32 |
| best-net half-life | 0 | 0 |
| style R² | 0.02 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.34 | **0.34** | -0.11 | 0.07 | 0.00 |
| unsmoothed (h0) | 0.34 | 0.34 | -0.11 | 0.07 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.01 | -0.08 | 0.02 | 0.04 | 0.02 | -0.07 | -0.05 | -0.06 | 0.05 | 0.02 | 0.05 | 0.06 | 0.06 | -0.06 | 0.02 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.23 | 0.34 | 1.93% | 0.67% | 5.3% |
| 2 | 0.14 | 0.24 | 1.18% | 0.59% | 4.7% |
| 5 | 0.07 | 0.16 | 0.57% | 0.54% | 4.3% |
| 10 | 0.09 | 0.18 | 0.75% | 0.50% | 4.0% |
| 20 | 0.08 | 0.18 | 0.67% | 0.47% | 3.7% |
| 40 | 0.09 | 0.18 | 0.59% | 0.43% | 3.4% |
| 60 | 0.14 | 0.24 | 0.89% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | -0.00 | -0.00 | -0.02 | 0.03 | 0.03 | 0.02 | 0.06 | 0.10 | 0.10 | 0.08 | 0.06 | 0.04 | 0.07 | 0.05 | 0.04 | -0.04 | -0.02 | -0.02 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | -0.50 | -0.64 | -0.50 | -0.64 | -0.50 | -0.64 |
| 2013 | -0.31 | -0.16 | -0.25 | -0.16 | -0.25 | -0.16 | -0.25 |
| 2014 | 0.64 | -0.53 | -0.68 | -0.53 | -0.68 | -0.53 | -0.68 |
| 2015 | -0.47 | 2.11 | 2.01 | 2.11 | 2.01 | 2.11 | 2.01 |
| 2016 | -0.52 | 1.20 | 1.12 | 1.20 | 1.12 | 1.20 | 1.12 |
| 2017 | 0.15 | 1.36 | 1.28 | 1.36 | 1.28 | 1.36 | 1.28 |
| 2018 | -0.49 | 0.10 | -0.06 | 0.10 | -0.06 | 0.10 | -0.06 |
| 2019 | 0.52 | -0.62 | -0.75 | -0.62 | -0.75 | -0.62 | -0.75 |
| 2020 | -1.21 | -1.00 | -1.10 | -1.00 | -1.10 | -1.00 | -1.10 |
| 2021 | 1.91 | 0.34 | 0.23 | 0.34 | 0.23 | 0.34 | 0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.34

- Top 1% of name-days: 256% of the gross P&L (51% of the absolute contributions); top 10 names: 228%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 2.67% against 2.83%).
- Against the market: long side 4.50% a year (Sharpe 0.53), short side -1.45% (Sharpe -0.58; positive = its names lagged the market); long share 147%. Raw: long 11.49%, short -8.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 1.76% | 0.26 | 0.39 |
| mid | 68% | 1.92% | 0.29 | 0.36 |
| high | -30% | -0.84% | -0.61 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLOX@2012-04-20 |  | 1.028% | 36.3% | 857 |
| BETR@2015-08-05 |  | 0.955% | 33.7% | 352 |
| VVI@2004-01-02 | VVI | 0.917% | 32.4% | 2423 |
| MDAS@2007-12-13 |  | 0.868% | 30.6% | 974 |
| TQNT@2004-01-02 |  | 0.796% | 28.1% | 638 |
| EVH@2015-06-05 | EVH | 0.667% | 23.5% | 1296 |
| LOCK@2012-10-03 |  | 0.619% | 21.8% | 811 |
| RCII@2004-01-02 | RCII | 0.588% | 20.8% | 2423 |
| MCRL@2004-01-02 |  | 0.526% | 18.6% | 870 |
| ACHC@2011-11-01 | ACHC | -0.494% | -17.4% | 2172 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.12685 | 71.6% | 9.0786% | 32.1% |  |
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.33425 | 24.4% | 8.1434% | 28.8% |  |
| 2015-11-02 | MDAS@2007-12-13 | MDAS | 0.20438 | 30.9% | 6.3179% | 22.3% |  |
| 2021-11-17 | ABG@2004-01-02 | ABG | 0.40333 | -9.4% | -3.7927% | -13.4% |  |
| 2013-02-04 | VVI@2004-01-02 | VVI | 0.34316 | -10.3% | -3.5315% | -12.5% |  |
| 2013-07-25 | TQNT@2004-01-02 | TQNT | 0.18474 | 17.5% | 3.2377% | 11.4% |  |
| 2013-02-05 | VVI@2004-01-02 | VVI | 0.34488 | 9.2% | 3.1786% | 11.2% |  |
| 2013-10-29 | NSI@2004-05-11 | NTRI | 0.14904 | 20.7% | 3.0860% | 10.9% |  |
| 2012-12-14 | VVI@2004-01-02 | VVI | 0.30884 | 8.2% | 2.5180% | 8.9% |  |
| 2018-12-10 | NSI@2004-05-11 | NTRI | 0.09003 | 27.7% | 2.4955% | 8.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.21 | -0.32 |

## Trials

Trials in this window, every evaluation counted: **65,662**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
