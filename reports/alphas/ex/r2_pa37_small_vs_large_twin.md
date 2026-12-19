# r2_pa37_small_vs_large_twin

Tier S only: minus the 5-session sum of the residual against a frozen replica of at most 8 of the 30 most correlated tier-L names (non-negative elastic net on 252 sessions, refitted every 21) over its 63-session sd x sqrt 5; bars to t-1.

Family PX-A, catalogue idea PA37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.27 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.86 / 0.86 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 88% / 12% / 3% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.31 |
| IC t-stat (Newey-West, 10 lags) | -0.81 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0011 / -0.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.83 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.91 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -1.77 |
| annual return, net of 5 bps | -0.36% |
| daily turnover | 13.9% |
| cost-model cost a year | 6.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.11% / 0.52% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 49% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.83 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.82 | 0.83 |
| residual Sharpe after momentum and reversal | 0.27 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.86 |
| rank IC x 100 | -0.11 | -0.13 |
| IC t-stat | -0.81 | -0.87 |
| P&L t-stat, gross, unsmoothed | 1.83 | 1.86 |
| Sharpe, gross, best-net half-life | 0.54 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | -0.07 |
| best-net half-life | 20 | 20 |
| style R² | 0.46 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.82 | **0.27** | -0.00 | 0.69 | 0.80 |
| unsmoothed (h0) | 0.82 | 0.27 | -0.00 | 0.69 | 0.80 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.32 | -0.00 | -0.10 | 0.06 | 0.19 | -0.42 | -0.40 | -0.11 | -0.33 | 0.19 | 0.26 | 0.16 | 0.19 | -0.07 | 0.46 | -0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.91 | 0.82 | -5.54% | 7.66% | 60.8% |
| 2 | -0.83 | 0.71 | -2.41% | 4.24% | 33.7% |
| 5 | -0.45 | 0.69 | -1.30% | 3.05% | 24.2% |
| 10 | -0.18 | 0.69 | -0.53% | 2.30% | 18.2% |
| 20 | -0.12 | 0.54 | -0.36% | 1.75% | 13.9% |
| 40 | -0.18 | 0.30 | -0.59% | 1.34% | 10.6% |
| 60 | -0.23 | 0.18 | -0.78% | 1.16% | 9.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.10 | -0.16 | -0.27 | -0.25 | -0.20 | -0.14 | -0.02 | 0.06 | 0.13 | 0.17 | 0.14 | 0.06 | -0.05 | -0.01 | 0.02 | -0.11 | -0.12 | -0.06 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.54 | 2.94 | -1.62 | 2.94 | -1.62 | 1.62 | 0.76 |
| 2013 | -0.16 | 1.17 | -3.69 | 1.17 | -3.69 | -0.97 | -2.04 |
| 2014 | -0.33 | -0.30 | -3.94 | -0.30 | -3.94 | -0.21 | -0.94 |
| 2015 | -0.24 | 0.54 | -3.06 | 0.54 | -3.06 | -0.45 | -1.16 |
| 2016 | -0.84 | -1.92 | -5.98 | -1.92 | -5.98 | 1.07 | 0.27 |
| 2017 | 0.11 | 0.11 | -4.14 | 0.11 | -4.14 | 1.03 | 0.11 |
| 2018 | 0.09 | 1.50 | -2.38 | 1.50 | -2.38 | 0.10 | -0.74 |
| 2019 | -0.57 | -1.00 | -5.04 | -1.00 | -5.04 | 1.30 | 0.50 |
| 2020 | 0.39 | 2.32 | 1.07 | 2.32 | 1.07 | 0.44 | 0.10 |
| 2021 | -0.11 | 1.08 | -1.41 | 1.08 | -1.41 | 1.56 | 0.96 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.82

- Top 1% of name-days: 88% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 2.42% against 2.37%).
- Against the market: long side 1.31% a year (Sharpe 0.64), short side 1.05% (Sharpe 0.45; positive = its names lagged the market); long share 55%. Raw: long 9.19%, short -6.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 1.02% | 0.50 | 0.66 |
| mid | 56% | 1.33% | 0.95 | 0.34 |
| high | 1% | 0.02% | 0.42 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 | CWEI | -0.089% | -3.8% | 1148 |
| HOLI@2008-08-01 | HOLI | 0.066% | 2.8% | 2374 |
| MXWL@2004-01-02 | MXWL | -0.057% | -2.4% | 879 |
| MGNX@2013-10-10 | MGNX | 0.056% | 2.4% | 1418 |
| SSRI@2004-01-02 | SSRM | -0.053% | -2.3% | 2047 |
| CHRS@2014-11-06 | CHRS | 0.050% | 2.1% | 1480 |
| ICPT@2012-10-11 | ICPT | -0.049% | -2.1% | 297 |
| HYH@2014-11-03 | AVNS | 0.048% | 2.0% | 1532 |
| BZH@2004-01-02 | BZH | 0.048% | 2.0% | 2119 |
| CENX@2004-01-02 | CENX | 0.045% | 1.9% | 1338 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00145 | 281.1% | -0.4086% | -1.7% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | 0.00542 | 57.4% | 0.3111% | 1.3% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00279 | 109.7% | 0.3059% | 1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00139 | 193.5% | 0.2686% | 1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00106 | 230.9% | 0.2454% | 1.0% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00257 | 95.1% | -0.2448% | -1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00160 | 145.0% | 0.2321% | 1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00133 | 170.8% | 0.2270% | 1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00128 | 171.6% | 0.2202% | 0.9% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.00252 | 82.0% | 0.2062% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | -0.05 | nan |

## Trials

Trials in this window, every evaluation counted: **80,208**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
