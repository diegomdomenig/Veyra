# r2_ps6_rev_ex_jump__av04

PS6 main with the volume condition av > 0.4 (1.5x norm).

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.98** |
| Sharpe, gross, unsmoothed | 0.98 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.69 / 0.69 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.00 / 1.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 12% / 4% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.01 |
| IC t-stat (Newey-West, 10 lags) | -0.02 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.55 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.79 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 13.2% |
| cost-model cost a year | 4.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.97% / 0.64% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.98 | 0.79 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.98 | 0.79 |
| residual Sharpe after momentum and reversal | 0.69 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 1.00 | 0.80 |
| rank IC x 100 | -0.00 | 0.11 |
| IC t-stat | -0.02 | 0.61 |
| P&L t-stat, gross, unsmoothed | 2.55 | 2.13 |
| Sharpe, gross, best-net half-life | 0.53 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.02 |
| best-net half-life | 20 | 20 |
| style R² | 0.53 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.98 | **0.69** | 0.01 | 0.68 | 0.87 |
| unsmoothed (h0) | 0.98 | 0.69 | 0.01 | 0.68 | 0.87 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.28 | 0.33 | 0.01 | -0.11 | 0.07 | 0.22 | -0.43 | -0.46 | -0.15 | -0.32 | 0.22 | 0.29 | 0.21 | 0.21 | -0.10 | 0.53 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.79 | 0.98 | -4.91% | 7.36% | 58.4% |
| 2 | -0.68 | 0.92 | -1.87% | 4.15% | 32.9% |
| 5 | -0.31 | 0.83 | -0.88% | 2.98% | 23.6% |
| 10 | -0.12 | 0.74 | -0.34% | 2.24% | 17.7% |
| 20 | -0.10 | 0.53 | -0.29% | 1.66% | 13.2% |
| 40 | -0.16 | 0.29 | -0.54% | 1.24% | 9.8% |
| 60 | -0.22 | 0.16 | -0.76% | 1.06% | 8.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | 0.05 | 0.02 | -0.05 | -0.07 | -0.08 | -0.08 | -0.05 | 0.02 | 0.10 | 0.06 | 0.04 | 0.02 | -0.04 | -0.06 | -0.07 | -0.13 | -0.17 | -0.18 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 2.11 | -3.21 | 2.11 | -3.21 | 1.83 | 0.88 |
| 2013 | 0.46 | 3.69 | -2.32 | 3.69 | -2.32 | 0.77 | -0.42 |
| 2014 | -0.11 | -0.23 | -4.63 | -0.23 | -4.63 | -0.78 | -1.58 |
| 2015 | -0.21 | 0.58 | -3.01 | 0.58 | -3.01 | -0.93 | -1.57 |
| 2016 | -0.65 | -0.85 | -4.66 | -0.85 | -4.66 | 1.14 | 0.26 |
| 2017 | 0.38 | 2.02 | -2.60 | 2.02 | -2.60 | 1.68 | 0.67 |
| 2018 | -0.03 | 0.51 | -3.64 | 0.51 | -3.64 | -0.23 | -1.10 |
| 2019 | -0.50 | -0.18 | -4.11 | -0.18 | -4.11 | 2.07 | 1.25 |
| 2020 | 0.45 | 2.28 | 1.00 | 2.28 | 1.00 | 0.49 | 0.19 |
| 2021 | 0.14 | 0.63 | -1.57 | 0.63 | -1.57 | 0.75 | 0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.98

- Top 1% of name-days: 66% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 2.64% against 2.69%).
- Against the market: long side 1.39% a year (Sharpe 0.96), short side 1.31% (Sharpe 0.93; positive = its names lagged the market); long share 51%. Raw: long 9.27%, short -6.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.47% | 0.40 | 0.34 |
| mid | 42% | 1.12% | 0.94 | 0.34 |
| high | 41% | 1.11% | 1.00 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.038% | 1.4% | 1742 |
| TLRY@2018-07-19 | TLRY | -0.037% | -1.4% | 588 |
| HOLI@2008-08-01 | HOLI | 0.033% | 1.2% | 2390 |
| BWS@2004-01-02 | CAL | 0.031% | 1.1% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.030% | -1.1% | 2013 |
| CHRS@2014-11-06 | CHRS | 0.028% | 1.1% | 1491 |
| GME@2004-01-02 | GME | -0.027% | -1.0% | 2285 |
| RETA@2016-05-26 | RETA | 0.026% | 1.0% | 837 |
| IPXL@2004-01-02 |  | 0.026% | 1.0% | 1598 |
| PLNT@2015-08-06 | PLNT | 0.026% | 0.9% | 1342 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00075 | 281.1% | -0.2114% | -0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00143 | 121.7% | -0.1745% | -0.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00159 | 99.8% | -0.1589% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00090 | 171.6% | 0.1549% | 0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00095 | 140.1% | 0.1325% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00126 | 95.2% | -0.1202% | -0.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00060 | 199.7% | -0.1190% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00080 | 145.0% | 0.1158% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00096 | 109.7% | 0.1057% | 0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00045 | 230.9% | 0.1040% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.33 | 0.02 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **8,780**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
