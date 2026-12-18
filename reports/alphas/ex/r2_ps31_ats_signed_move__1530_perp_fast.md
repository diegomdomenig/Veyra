# r2_ps31_ats_signed_move__1530_perp_fast

__1530_perp within PS14's fastest third (slow < 1/3).

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.15** |
| Sharpe, gross, unsmoothed | 1.15 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.94 / 0.94 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.14 / 1.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 46% / 12% / 13% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.79 |
| IC t-stat (Newey-West, 10 lags) | 2.29 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 3.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.37 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.70 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -1.28 |
| annual return, net of 5 bps | -0.31% |
| daily turnover | 10.3% |
| cost-model cost a year | 4.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / 0.68% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.15 | 1.02 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 1.15 | 0.96 |
| residual Sharpe after momentum and reversal | 0.94 | 0.80 |
| Sharpe, gross, returns clipped at ±30% | 1.14 | 0.98 |
| rank IC x 100 | 0.14 | 0.11 |
| IC t-stat | 2.29 | 1.78 |
| P&L t-stat, gross, unsmoothed | 3.37 | 2.99 |
| Sharpe, gross, best-net half-life | 0.45 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | -0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.15 | **0.94** | 0.03 | 0.24 | 0.09 |
| unsmoothed (h0) | 1.15 | 0.94 | 0.03 | 0.24 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.23 | 0.26 | -0.03 | -0.07 | 0.25 | -0.00 | -0.33 | 0.11 | -0.09 | -0.06 | 0.09 | -0.04 | 0.03 | 0.15 | 0.24 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.70 | 1.15 | -7.97% | 11.12% | 88.3% |
| 2 | -1.08 | 1.08 | -3.27% | 6.31% | 50.1% |
| 5 | -0.58 | 0.92 | -1.77% | 4.31% | 34.2% |
| 10 | -0.33 | 0.81 | -0.97% | 3.11% | 24.7% |
| 20 | -0.19 | 0.66 | -0.54% | 2.19% | 17.4% |
| 40 | -0.14 | 0.51 | -0.40% | 1.56% | 12.4% |
| 60 | -0.12 | 0.45 | -0.31% | 1.30% | 10.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.03 | 0.08 | 0.12 | 0.01 | 0.01 | -0.02 | -0.05 | -0.05 | -0.10 | -0.06 | 0.07 | 0.04 | -0.03 | -0.04 | 0.03 | 0.07 | 0.13 | 0.01 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 1.05 | -4.50 | 1.05 | -4.50 | 0.85 | 0.07 |
| 2013 | 0.13 | -0.08 | -5.33 | -0.08 | -5.33 | 0.15 | -0.62 |
| 2014 | 0.05 | 0.08 | -3.80 | 0.08 | -3.80 | -0.47 | -0.98 |
| 2015 | 0.01 | 0.53 | -3.76 | 0.53 | -3.76 | -0.44 | -0.94 |
| 2016 | -0.05 | 0.91 | -3.22 | 0.91 | -3.22 | 0.76 | 0.14 |
| 2017 | 0.40 | 2.82 | -2.34 | 2.82 | -2.34 | 0.57 | -0.16 |
| 2018 | 0.69 | 4.99 | 0.56 | 4.99 | 0.56 | 0.06 | -0.58 |
| 2019 | -0.21 | -0.78 | -5.62 | -0.78 | -5.62 | -0.46 | -1.24 |
| 2020 | 0.07 | 0.85 | -1.43 | 0.85 | -1.43 | 2.32 | 1.85 |
| 2021 | 0.07 | 1.86 | -1.41 | 1.86 | -1.41 | 0.70 | 0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.15

- Top 1% of name-days: 46% of the gross P&L (12% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 1.14 (return a year 3.01% against 3.40%).
- Against the market: long side 1.33% a year (Sharpe 0.28), short side 2.07% (Sharpe 0.49; positive = its names lagged the market); long share 39%. Raw: long 9.22%, short -5.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 70% | 2.39% | 1.50 | 0.26 |
| mid | 31% | 1.05% | 0.58 | 0.40 |
| high | -1% | -0.04% | -0.03 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | -0.091% | -2.7% | 875 |
| RGNX@2015-09-17 | RGNX | 0.090% | 2.7% | 956 |
| CPS@2013-10-17 | CPS | 0.090% | 2.6% | 747 |
| HIBB@2004-01-02 | HIBB | 0.082% | 2.4% | 2046 |
| BCRX@2004-01-02 | BCRX | 0.080% | 2.4% | 879 |
| UIS@2004-01-02 | UIS | 0.069% | 2.0% | 2083 |
| PTLA@2013-05-22 |  | 0.068% | 2.0% | 1238 |
| DVAX@2004-02-19 | DVAX | 0.065% | 1.9% | 864 |
| NAV@2004-01-02 | NAV | 0.063% | 1.8% | 1444 |
| GME@2004-01-02 | GME | -0.062% | -1.8% | 2212 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00279 | 193.5% | -0.5403% | -1.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00334 | 146.0% | 0.4871% | 1.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00283 | 171.6% | -0.4863% | -1.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00161 | 295.4% | 0.4771% | 1.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00285 | 151.2% | 0.4306% | 1.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00302 | 130.4% | 0.3933% | 1.2% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00338 | 108.0% | 0.3646% | 1.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00352 | 99.8% | 0.3516% | 1.0% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00320 | 109.7% | 0.3515% | 1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00237 | 145.0% | 0.3430% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.39 | 0.10 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **30,060**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
