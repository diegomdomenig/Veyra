# r2_ps14_liq_matched_horizon_rev__kern_flip

__kern with the matching reversed: half-life 5 sessions for the fastest names, 1 for the slowest.

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.46 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.92 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.17 |
| IC t-stat (Newey-West, 10 lags) | 0.47 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.18 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.47 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.50 |
| annual return, net of 5 bps | 0.72% |
| daily turnover | 15.4% |
| cost-model cost a year | 4.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.52% / 1.39% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.65 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.88 | 0.64 |
| residual Sharpe after momentum and reversal | 0.46 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.68 |
| rank IC x 100 | 0.07 | 0.15 |
| IC t-stat | 0.47 | 0.80 |
| P&L t-stat, gross, unsmoothed | 2.18 | 1.81 |
| Sharpe, gross, best-net half-life | 0.71 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.09 |
| best-net half-life | 10 | 10 |
| style R² | 0.57 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.88 | **0.46** | -0.03 | 0.92 | 0.88 |
| unsmoothed (h0) | 0.88 | 0.46 | -0.03 | 0.92 | 0.88 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.37 | 0.03 | -0.12 | 0.07 | 0.26 | -0.32 | -0.56 | -0.06 | -0.32 | 0.17 | 0.29 | 0.19 | 0.20 | -0.04 | 0.57 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.47 | 0.88 | -5.41% | 8.39% | 66.6% |
| 2 | -0.21 | 0.86 | -0.83% | 3.97% | 31.5% |
| 5 | 0.07 | 0.80 | 0.30% | 2.65% | 21.0% |
| 10 | 0.17 | 0.71 | 0.72% | 1.95% | 15.4% |
| 20 | 0.09 | 0.48 | 0.37% | 1.44% | 11.4% |
| 40 | -0.09 | 0.20 | -0.40% | 1.09% | 8.7% |
| 60 | -0.19 | 0.05 | -0.94% | 0.95% | 7.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.09 | 0.05 | -0.13 | -0.06 | 0.00 | -0.06 | -0.06 | -0.12 | 0.03 | 0.12 | 0.06 | -0.02 | -0.14 | -0.09 | -0.01 | -0.03 | -0.04 | -0.13 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.55 | 3.36 | -1.90 | 3.36 | -1.90 | 2.23 | 1.35 |
| 2013 | 0.12 | 1.35 | -4.70 | 1.35 | -4.70 | -0.34 | -1.38 |
| 2014 | -0.24 | -0.81 | -4.43 | -0.81 | -4.43 | -0.83 | -1.49 |
| 2015 | -0.07 | 0.52 | -2.81 | 0.52 | -2.81 | -0.52 | -1.11 |
| 2016 | -0.24 | 0.31 | -3.30 | 0.31 | -3.30 | 1.63 | 0.90 |
| 2017 | 0.30 | 1.10 | -3.37 | 1.10 | -3.37 | 0.86 | -0.01 |
| 2018 | 0.22 | 1.65 | -2.53 | 1.65 | -2.53 | 0.06 | -0.77 |
| 2019 | -0.52 | -0.53 | -4.24 | -0.53 | -4.24 | 1.74 | 0.99 |
| 2020 | 0.82 | 2.16 | 1.14 | 2.16 | 1.14 | 1.24 | 0.99 |
| 2021 | -0.20 | 0.30 | -1.63 | 0.30 | -1.63 | 1.15 | 0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.88

- Top 1% of name-days: 64% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 3.27% against 3.22%).
- Against the market: long side 1.58% a year (Sharpe 0.81), short side 1.65% (Sharpe 0.91; positive = its names lagged the market); long share 49%. Raw: long 9.45%, short -6.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.95% | 0.71 | 0.33 |
| mid | 40% | 1.30% | 0.86 | 0.34 |
| high | 30% | 0.98% | 0.66 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.057% | -1.8% | 2285 |
| INSM@2004-01-02 | INSM | 0.034% | 1.0% | 2054 |
| GCO@2004-01-02 | GCO | 0.030% | 0.9% | 2517 |
| MXWL@2004-01-02 | MXWL | -0.028% | -0.9% | 901 |
| CSTM@2013-05-23 | CSTM | 0.027% | 0.8% | 1702 |
| TEX@2004-01-02 | TEX | 0.025% | 0.8% | 2517 |
| HOLI@2008-08-01 | HOLI | 0.025% | 0.8% | 2390 |
| CHRS@2014-11-06 | CHRS | 0.025% | 0.8% | 1491 |
| ICPT@2012-10-11 | ICPT | -0.024% | -0.7% | 2013 |
| ITG@2004-01-02 |  | -0.024% | -0.7% | 1803 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00088 | 281.1% | -0.2482% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00098 | 171.6% | 0.1677% | 0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00112 | 134.8% | -0.1504% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00093 | 145.0% | 0.1348% | 0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00099 | 130.4% | 0.1297% | 0.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00136 | 95.2% | -0.1295% | -0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00057 | 193.5% | -0.1112% | -0.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00077 | 140.1% | 0.1086% | 0.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00090 | 119.6% | 0.1081% | 0.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00094 | 112.4% | -0.1059% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | 0.06 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **12,070**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
