# r2_ps31_ats_signed_move__1530_perp_smallats

__1530_perp within names usually traded in small lots (PSC17, below-median 63-session ats).

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.48** |
| Sharpe, gross, unsmoothed | 1.48 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.31 / 1.31 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.54 / 1.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 12% / 4% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.75 |
| IC t-stat (Newey-West, 10 lags) | 5.35 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0041 / 5.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.62 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.29 |
| Sharpe, net, traded one session later | -0.57 |
| Sharpe, net of the cost model ($100M) | -2.16 |
| annual return, net of 5 bps | -0.89% |
| daily turnover | 10.7% |
| cost-model cost a year | 4.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / 0.31% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.48 | 1.32 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.48 | 1.32 |
| residual Sharpe after momentum and reversal | 1.31 | 1.19 |
| Sharpe, gross, returns clipped at ±30% | 1.54 | 1.37 |
| rank IC x 100 | 0.26 | 0.26 |
| IC t-stat | 5.35 | 5.19 |
| P&L t-stat, gross, unsmoothed | 4.62 | 4.40 |
| Sharpe, gross, best-net half-life | 0.35 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 | -0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.48 | **1.31** | -0.01 | 0.15 | 0.09 |
| unsmoothed (h0) | 1.48 | 1.31 | -0.01 | 0.15 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.19 | 0.18 | -0.04 | -0.03 | 0.20 | -0.11 | -0.36 | 0.03 | -0.07 | -0.02 | 0.10 | -0.00 | 0.04 | 0.08 | 0.21 | -0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.29 | 1.48 | -8.27% | 10.87% | 86.3% |
| 2 | -1.88 | 1.28 | -3.87% | 6.24% | 49.5% |
| 5 | -1.07 | 1.09 | -2.26% | 4.31% | 34.2% |
| 10 | -0.70 | 0.92 | -1.47% | 3.15% | 25.0% |
| 20 | -0.54 | 0.68 | -1.11% | 2.26% | 17.9% |
| 40 | -0.48 | 0.44 | -0.98% | 1.62% | 12.9% |
| 60 | -0.45 | 0.35 | -0.89% | 1.35% | 10.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | -0.00 | 0.04 | 0.09 | 0.04 | 0.05 | 0.03 | 0.02 | -0.01 | -0.03 | -0.00 | 0.01 | 0.02 | -0.02 | -0.03 | -0.07 | -0.04 | 0.09 | 0.07 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 1.16 | -6.94 | 1.16 | -6.94 | -0.47 | -1.51 |
| 2013 | 0.56 | 2.17 | -5.38 | 2.17 | -5.38 | 0.12 | -1.00 |
| 2014 | 0.34 | 0.40 | -6.31 | 0.40 | -6.31 | -0.49 | -1.25 |
| 2015 | -0.05 | -0.28 | -6.73 | -0.28 | -6.73 | -0.55 | -1.29 |
| 2016 | -0.02 | 1.26 | -4.66 | 1.26 | -4.66 | 1.46 | 0.57 |
| 2017 | 0.46 | 3.15 | -3.77 | 3.15 | -3.77 | -0.34 | -1.35 |
| 2018 | 0.50 | 4.65 | -2.35 | 4.65 | -2.35 | 0.95 | -0.09 |
| 2019 | 0.08 | 1.00 | -5.78 | 1.00 | -5.78 | 0.67 | -0.45 |
| 2020 | 0.20 | 0.75 | -2.41 | 0.75 | -2.41 | 1.14 | 0.64 |
| 2021 | 0.23 | 2.48 | -3.74 | 2.48 | -3.74 | 0.65 | -0.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.48

- Top 1% of name-days: 36% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.54 (return a year 2.64% against 2.85%).
- Against the market: long side 0.98% a year (Sharpe 0.38), short side 1.87% (Sharpe 0.81; positive = its names lagged the market); long share 34%. Raw: long 8.86%, short -6.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | 1.79% | 1.34 | 0.54 |
| mid | 32% | 0.90% | 0.77 | 0.34 |
| high | 5% | 0.15% | 0.22 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UIS@2004-01-02 | UIS | 0.070% | 2.5% | 2517 |
| UNT@2004-01-02 | UNT | -0.062% | -2.2% | 1185 |
| XENT@2014-07-24 | XENT | 0.057% | 2.0% | 1580 |
| DK@2006-05-04 | DK | -0.051% | -1.8% | 2311 |
| CPS@2013-10-17 | CPS | 0.050% | 1.8% | 604 |
| BCRX@2004-01-02 | BCRX | 0.050% | 1.8% | 879 |
| CHUY@2012-07-24 | CHUY | 0.048% | 1.7% | 2047 |
| SRNE@2013-10-25 | SRNE | -0.047% | -1.7% | 777 |
| PENN@2004-01-02 | PENN | -0.047% | -1.6% | 1637 |
| NAV@2004-01-02 | NAV | 0.046% | 1.6% | 2022 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00199 | 171.6% | -0.3421% | -1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00174 | 193.5% | -0.3375% | -1.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00201 | 151.2% | 0.3040% | 1.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00206 | 146.0% | 0.3010% | 1.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00195 | 130.4% | 0.2537% | 0.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00235 | 99.8% | 0.2349% | 0.8% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00234 | 92.6% | 0.2166% | 0.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00181 | 109.7% | 0.1983% | 0.7% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00186 | 103.9% | -0.1932% | -0.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00114 | 168.1% | -0.1922% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.21 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **30,564**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
