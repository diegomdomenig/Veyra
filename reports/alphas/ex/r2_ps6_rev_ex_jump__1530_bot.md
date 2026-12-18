# r2_ps6_rev_ex_jump__1530_bot

__1530 within the less liquid half.

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.23** |
| Sharpe, gross, unsmoothed | 1.23 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.98 / 0.98 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.30 / 1.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 12% / 4% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.69 |
| IC t-stat (Newey-West, 10 lags) | 1.91 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 1.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.24 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.11 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -1.40 |
| annual return, net of 5 bps | 0.14% |
| daily turnover | 13.2% |
| cost-model cost a year | 6.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.43% / 0.63% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.23 | 0.99 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.23 | 0.99 |
| residual Sharpe after momentum and reversal | 0.98 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 1.30 | 1.05 |
| rank IC x 100 | 0.19 | 0.24 |
| IC t-stat | 1.91 | 2.11 |
| P&L t-stat, gross, unsmoothed | 3.24 | 2.81 |
| Sharpe, gross, best-net half-life | 0.64 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.09 |
| best-net half-life | 20 | 20 |
| style R² | 0.48 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.23 | **0.98** | 0.02 | 0.72 | 0.63 |
| unsmoothed (h0) | 1.23 | 0.98 | 0.02 | 0.72 | 0.63 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.32 | 0.06 | -0.10 | 0.05 | 0.22 | -0.29 | -0.55 | -0.08 | -0.29 | 0.14 | 0.25 | 0.14 | 0.17 | -0.02 | 0.48 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.11 | 1.23 | -3.75% | 7.67% | 60.8% |
| 2 | -0.39 | 0.92 | -1.34% | 4.26% | 33.8% |
| 5 | -0.18 | 0.80 | -0.59% | 3.03% | 24.0% |
| 10 | -0.01 | 0.76 | -0.04% | 2.26% | 18.0% |
| 20 | 0.04 | 0.64 | 0.14% | 1.67% | 13.2% |
| 40 | -0.01 | 0.45 | -0.02% | 1.25% | 9.9% |
| 60 | -0.07 | 0.33 | -0.24% | 1.07% | 8.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | -0.14 | -0.12 | -0.16 | -0.18 | -0.24 | -0.19 | -0.12 | -0.10 | -0.02 | 0.11 | 0.09 | 0.05 | -0.01 | -0.06 | -0.06 | -0.05 | -0.08 | -0.09 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 3.29 | -1.10 | 3.29 | -1.10 | 2.42 | 1.41 |
| 2013 | 0.33 | 3.95 | -1.02 | 3.95 | -1.02 | 0.28 | -0.86 |
| 2014 | 0.05 | 0.82 | -2.78 | 0.82 | -2.78 | -0.56 | -1.26 |
| 2015 | 0.32 | 1.09 | -2.03 | 1.09 | -2.03 | -0.43 | -1.07 |
| 2016 | 0.24 | 1.20 | -1.97 | 1.20 | -1.97 | 0.95 | 0.19 |
| 2017 | 0.32 | 0.72 | -3.08 | 0.72 | -3.08 | 1.60 | 0.72 |
| 2018 | 0.01 | -0.41 | -4.43 | -0.41 | -4.43 | -0.53 | -1.43 |
| 2019 | -0.31 | -0.68 | -4.09 | -0.68 | -4.09 | 1.19 | 0.43 |
| 2020 | 0.84 | 2.64 | 1.62 | 2.64 | 1.62 | 1.14 | 0.86 |
| 2021 | -0.07 | 0.47 | -1.76 | 0.47 | -1.76 | 0.82 | 0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.23

- Top 1% of name-days: 48% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.30 (return a year 4.15% against 4.17%).
- Against the market: long side 2.18% a year (Sharpe 0.88), short side 1.98% (Sharpe 0.85; positive = its names lagged the market); long share 52%. Raw: long 10.07%, short -5.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | 2.94% | 1.27 | 0.66 |
| mid | 29% | 1.23% | 0.77 | 0.34 |
| high | 0% | 0.00% | 0.30 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.077% | -1.9% | 297 |
| GCO@2004-01-02 | GCO | 0.057% | 1.4% | 2249 |
| INSM@2004-01-02 | INSM | 0.054% | 1.3% | 1991 |
| KOP@2006-02-01 | KOP | 0.052% | 1.3% | 2501 |
| BZH@2004-01-02 | BZH | 0.050% | 1.2% | 2135 |
| WVE@2015-11-11 | WVE | 0.049% | 1.2% | 631 |
| TGI@2004-01-02 | TGI | -0.046% | -1.1% | 1463 |
| HOLI@2008-08-01 | HOLI | 0.046% | 1.1% | 2390 |
| LGIH@2013-11-07 | LGIH | 0.046% | 1.1% | 1488 |
| UNT@2004-01-02 | UNT | -0.045% | -1.1% | 1929 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00161 | 281.1% | -0.4531% | -1.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00280 | 121.7% | -0.3407% | -0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00116 | 230.9% | -0.2685% | -0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00184 | 145.0% | 0.2670% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00130 | 193.5% | 0.2510% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00192 | 130.4% | 0.2504% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00197 | 119.6% | 0.2355% | 0.6% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00232 | 92.6% | -0.2145% | -0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00194 | 109.7% | 0.2132% | 0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00220 | 95.1% | -0.2092% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.12 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **8,206**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
