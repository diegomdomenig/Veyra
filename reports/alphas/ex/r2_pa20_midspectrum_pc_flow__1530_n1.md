# r2_pa20_midspectrum_pc_flow__1530_n1

PA20 on the partial day t alone (factor returns from close t-1 to 15:30).

Family PX-A, catalogue idea PA20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.09** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.16 / 0.16 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.07 / 0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 464% / 12% / 60% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.34 |
| IC t-stat (Newey-West, 10 lags) | -0.94 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.25 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -10.68 |
| Sharpe, net, traded one session later | -1.36 |
| Sharpe, net of the cost model ($100M) | -4.24 |
| annual return, net of 5 bps | -2.52% |
| daily turnover | 18.5% |
| cost-model cost a year | 8.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.03% / 0.04% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.09 | 0.01 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.09 | -0.02 |
| residual Sharpe after momentum and reversal | 0.16 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.07 | 0.15 |
| rank IC x 100 | -0.07 | -0.10 |
| IC t-stat | -0.94 | -1.37 |
| P&L t-stat, gross, unsmoothed | 0.25 | -0.06 |
| Sharpe, gross, best-net half-life | 0.03 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.28 | -1.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.09 | **0.16** | -0.02 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.09 | 0.16 | -0.02 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.15 | -0.01 | -0.02 | -0.01 | -0.05 | 0.29 | 0.24 | 0.01 | 0.19 | -0.10 | -0.16 | -0.03 | -0.08 | 0.06 | 0.19 | -1.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.68 | 0.09 | -16.78% | 16.67% | 132.3% |
| 2 | -6.43 | -0.35 | -10.95% | 10.11% | 80.3% |
| 5 | -4.59 | -0.46 | -7.97% | 6.92% | 54.9% |
| 10 | -3.43 | -0.40 | -6.00% | 5.05% | 40.0% |
| 20 | -2.42 | -0.24 | -4.34% | 3.66% | 29.0% |
| 40 | -1.66 | -0.09 | -3.13% | 2.71% | 21.5% |
| 60 | -1.28 | 0.03 | -2.52% | 2.33% | 18.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.03 | -0.01 | 0.00 | 0.03 | -0.07 | 0.03 | -0.02 | -0.00 | -0.07 | 0.01 | 0.07 | 0.02 | -0.03 | 0.05 | 0.10 | 0.10 | 0.04 | 0.12 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 0.23 | -14.22 | 0.23 | -14.22 | 0.65 | -1.06 |
| 2013 | 0.47 | 1.68 | -14.76 | 1.68 | -14.76 | 1.22 | -0.35 |
| 2014 | -0.02 | -0.01 | -14.41 | -0.01 | -14.41 | -0.92 | -2.26 |
| 2015 | -0.15 | -0.56 | -13.59 | -0.56 | -13.59 | 0.30 | -1.26 |
| 2016 | -0.37 | -0.77 | -12.81 | -0.77 | -12.81 | -1.30 | -2.99 |
| 2017 | -0.04 | -0.28 | -13.33 | -0.28 | -13.33 | 0.31 | -1.23 |
| 2018 | -0.35 | -1.71 | -15.58 | -1.71 | -15.58 | 1.31 | -0.15 |
| 2019 | -0.12 | 0.12 | -11.95 | 0.12 | -11.95 | -0.48 | -1.92 |
| 2020 | -0.01 | 1.53 | -4.54 | 1.53 | -4.54 | 0.08 | -0.81 |
| 2021 | -0.31 | -0.39 | -8.78 | -0.39 | -8.78 | -0.41 | -1.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.09

- Top 1% of name-days: 464% of the gross P&L (12% of the absolute contributions); top 10 names: 60%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.11% against 0.14%).
- Against the market: long side 0.02% a year (Sharpe 0.01), short side 0.12% (Sharpe 0.10; positive = its names lagged the market); long share 12%. Raw: long 7.90%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -95% | -0.13% | -0.15 | 0.35 |
| mid | 168% | 0.23% | 0.26 | 0.34 |
| high | 28% | 0.04% | 0.05 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGI@2004-01-02 | TGI | 0.041% | 30.2% | 2517 |
| OMER@2009-10-08 | OMER | 0.038% | 27.8% | 1740 |
| MDP@2004-01-02 |  | 0.036% | 26.6% | 2499 |
| BAS@2005-12-09 | BAS | 0.034% | 24.7% | 1381 |
| ICPT@2012-10-11 | ICPT | -0.034% | -24.5% | 2008 |
| DXPE@2004-01-02 | DXPE | -0.033% | -24.0% | 2140 |
| ZAGG@2009-11-10 | ZAGG | -0.031% | -22.9% | 1083 |
| AKN@2004-11-24 | AKRX | 0.031% | 22.7% | 1761 |
| RRGB@2004-01-02 | RRGB | -0.031% | -22.6% | 2517 |
| EBIX@2004-01-02 | EBIX | 0.030% | 21.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00107 | 281.1% | -0.2999% | -21.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00088 | 295.4% | -0.2592% | -18.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00102 | 230.9% | 0.2359% | 17.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00125 | 151.2% | 0.1885% | 13.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00094 | 193.5% | 0.1818% | 13.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00090 | 170.8% | 0.1539% | 11.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00110 | 112.2% | -0.1231% | -9.0% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00106 | 109.7% | -0.1161% | -8.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00087 | 130.4% | -0.1130% | -8.3% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00133 | 81.4% | -0.1081% | -7.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.09 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **37,186**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
