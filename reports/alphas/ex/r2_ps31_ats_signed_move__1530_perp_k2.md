# r2_ps31_ats_signed_move__1530_perp_k2

__1530_perp with k = 2.

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.32** |
| Sharpe, gross, unsmoothed | 1.32 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.14 / 1.14 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.34 / 1.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 20% / 12% / 0% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 1.91 |
| IC t-stat (Newey-West, 10 lags) | 5.44 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0030 / 5.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.83 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -8.94 |
| Sharpe, net, traded one session later | -1.14 |
| Sharpe, net of the cost model ($100M) | -2.91 |
| annual return, net of 5 bps | -1.72% |
| daily turnover | 13.5% |
| cost-model cost a year | 4.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.41% / -0.18% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.32 | 1.16 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.32 | 1.16 |
| residual Sharpe after momentum and reversal | 1.14 | 1.02 |
| Sharpe, gross, returns clipped at ±30% | 1.34 | 1.17 |
| rank IC x 100 | 0.30 | 0.28 |
| IC t-stat | 5.44 | 4.81 |
| P&L t-stat, gross, unsmoothed | 3.83 | 3.54 |
| Sharpe, gross, best-net half-life | 0.14 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.03 | -0.69 |
| best-net half-life | 60 | 60 |
| style R² | 0.26 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.32 | **1.14** | 0.01 | 0.08 | 0.07 |
| unsmoothed (h0) | 1.32 | 1.14 | 0.01 | 0.08 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.17 | 0.26 | 0.01 | -0.09 | 0.31 | 0.04 | -0.34 | 0.14 | -0.06 | -0.09 | 0.01 | -0.09 | -0.03 | 0.19 | 0.26 | -1.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.94 | 1.32 | -10.74% | 12.07% | 95.8% |
| 2 | -4.73 | 1.04 | -6.22% | 7.34% | 58.2% |
| 5 | -2.99 | 0.86 | -4.12% | 5.06% | 40.2% |
| 10 | -2.05 | 0.72 | -2.94% | 3.71% | 29.4% |
| 20 | -1.47 | 0.50 | -2.21% | 2.70% | 21.5% |
| 40 | -1.15 | 0.25 | -1.84% | 2.00% | 15.9% |
| 60 | -1.03 | 0.14 | -1.72% | 1.70% | 13.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.02 | 0.00 | 0.06 | 0.00 | 0.05 | 0.01 | 0.01 | 0.02 | -0.02 | -0.05 | 0.04 | 0.10 | 0.01 | -0.01 | -0.06 | -0.00 | 0.07 | 0.12 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 1.68 | -11.98 | 1.68 | -11.98 | -0.49 | -2.16 |
| 2013 | 0.42 | 1.30 | -11.51 | 1.30 | -11.51 | -0.26 | -1.97 |
| 2014 | 0.34 | 0.23 | -10.54 | 0.23 | -10.54 | -1.39 | -2.40 |
| 2015 | 0.07 | -0.34 | -10.73 | -0.34 | -10.73 | -0.70 | -1.75 |
| 2016 | 0.05 | 1.10 | -9.22 | 1.10 | -9.22 | 0.84 | -0.58 |
| 2017 | 0.51 | 3.12 | -10.01 | 3.12 | -10.01 | 0.51 | -1.10 |
| 2018 | 0.75 | 5.58 | -6.84 | 5.58 | -6.84 | 0.40 | -1.10 |
| 2019 | 0.11 | 0.39 | -12.42 | 0.39 | -12.42 | 0.24 | -1.43 |
| 2020 | 0.20 | 0.66 | -5.76 | 0.66 | -5.76 | 1.52 | 0.71 |
| 2021 | 0.21 | 1.30 | -7.47 | 1.30 | -7.47 | 0.33 | -0.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.32

- Top 1% of name-days: 20% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 1.34 (return a year 1.50% against 1.59%).
- Against the market: long side 0.62% a year (Sharpe 0.77), short side 0.96% (Sharpe 1.38; positive = its names lagged the market); long share 39%. Raw: long 8.51%, short -6.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 1.06% | 1.42 | 0.35 |
| mid | 37% | 0.59% | 0.81 | 0.34 |
| high | -4% | -0.06% | -0.08 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UIS@2004-01-02 | UIS | 0.035% | 2.2% | 2517 |
| ASPS@2009-08-10 | ASPS | -0.032% | -2.0% | 2150 |
| XENT@2014-07-24 | XENT | 0.029% | 1.8% | 1581 |
| UNT@2004-01-02 | UNT | -0.027% | -1.7% | 1929 |
| HIBB@2004-01-02 | HIBB | 0.027% | 1.7% | 2517 |
| RARE@2014-01-31 | RARE | -0.027% | -1.7% | 1707 |
| OCN@2004-01-02 | OCN | -0.026% | -1.6% | 1090 |
| DVAX@2004-02-19 | DVAX | 0.025% | 1.6% | 868 |
| LCI@2004-01-02 | LCI | 0.025% | 1.6% | 1569 |
| TERP@2014-07-18 |  | -0.025% | -1.6% | 1245 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00085 | 193.5% | -0.1643% | -1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00112 | 146.0% | 0.1639% | 1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00093 | 171.6% | -0.1597% | -1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00094 | 151.2% | 0.1414% | 0.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00079 | 168.1% | -0.1325% | -0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00093 | 130.4% | 0.1209% | 0.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00113 | 99.8% | 0.1127% | 0.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00100 | 109.7% | 0.1092% | 0.7% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00114 | 92.6% | 0.1052% | 0.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00096 | 108.0% | 0.1038% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.57 | 0.24 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **30,340**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
