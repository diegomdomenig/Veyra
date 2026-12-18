# r2_xs110_hf_pressure_in_funding_stress__main_eq

Hedge-fund holder pressure in funding stress: P = OW46's ORTH(HP[HF, LEV, w]); C = OWC5, log(1 + HF value price-updated to t-1 / 63-session dollar volume) ranked within market-cap deciles; S = mean z (own trailing 252 sessions) of the 21-session change in BAA10Y, VIX and VIX / VIX3M, closes to t-1; (a) on OW46's main with P and C both z-scored.

Family XS, catalogue idea XS110; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.49** |
| Sharpe, gross, unsmoothed | 1.49 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.68 / 1.68 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.50 / 1.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 16% / 10% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 1.29 |
| IC t-stat (Newey-West, 10 lags) | 4.11 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 4.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.53 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.76 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | 0.96% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.97% / 0.85% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.49 | 1.46 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.49 | 1.46 |
| residual Sharpe after momentum and reversal | 1.68 | 1.55 |
| Sharpe, gross, returns clipped at ±30% | 1.50 | 1.44 |
| rank IC x 100 | 0.36 | 0.35 |
| IC t-stat | 4.11 | 3.55 |
| P&L t-stat, gross, unsmoothed | 4.53 | 4.60 |
| Sharpe, gross, best-net half-life | 0.79 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.43 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.49 | **1.68** | 0.05 | -0.14 | 0.06 |
| unsmoothed (h0) | 1.49 | 1.68 | 0.05 | -0.14 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | 0.00 | 0.28 | 0.03 | -0.08 | 0.19 | 0.43 | 0.03 | 0.35 | -0.01 | -0.35 | -0.31 | -0.45 | -0.31 | 0.34 | 0.43 | 0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.76 | 1.49 | -4.01% | 7.15% | 56.7% |
| 2 | -0.28 | 1.22 | -0.63% | 3.12% | 24.8% |
| 5 | -0.10 | 0.92 | -0.23% | 2.03% | 16.1% |
| 10 | 0.00 | 0.76 | 0.00% | 1.44% | 11.4% |
| 20 | 0.21 | 0.78 | 0.46% | 1.01% | 8.0% |
| 40 | 0.36 | 0.79 | 0.80% | 0.72% | 5.7% |
| 60 | 0.42 | 0.79 | 0.96% | 0.61% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.27 | 0.17 | 0.16 | 0.12 | 0.10 | 0.10 | 0.07 | 0.08 | 0.04 | 0.10 | 0.10 | 0.18 | 0.19 | 0.02 | -0.01 | 0.09 | 0.04 | -0.08 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 2.89 | -2.18 | 2.89 | -2.18 | 0.29 | -0.36 |
| 2013 | -0.32 | -0.90 | -7.03 | -0.90 | -7.03 | -0.51 | -1.13 |
| 2014 | 0.39 | 2.90 | -1.37 | 2.90 | -1.37 | 2.06 | 1.60 |
| 2015 | 0.64 | 1.15 | -1.99 | 1.15 | -1.99 | 0.98 | 0.72 |
| 2016 | 0.37 | 2.46 | -0.58 | 2.46 | -0.58 | -0.80 | -1.23 |
| 2017 | 0.31 | 2.10 | -1.53 | 2.10 | -1.53 | 1.60 | 1.19 |
| 2018 | 0.56 | 1.50 | -2.53 | 1.50 | -2.53 | 0.96 | 0.57 |
| 2019 | 0.71 | 2.42 | -1.09 | 2.42 | -1.09 | 1.46 | 1.01 |
| 2020 | 0.42 | 0.65 | -1.03 | 0.65 | -1.03 | 1.59 | 1.32 |
| 2021 | 0.28 | 0.86 | -2.33 | 0.86 | -2.33 | -0.27 | -0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.49

- Top 1% of name-days: 64% of the gross P&L (16% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.50 (return a year 3.30% against 3.39%).
- Against the market: long side 2.23% a year (Sharpe 1.02), short side 1.15% (Sharpe 0.80; positive = its names lagged the market); long share 66%. Raw: long 10.03%, short -6.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 1.05% | 0.83 | 0.36 |
| mid | 41% | 1.39% | 1.18 | 0.34 |
| high | 28% | 0.95% | 0.89 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | 0.073% | 2.2% | 1570 |
| PCG@2004-01-02 | PCG | -0.061% | -1.8% | 2516 |
| IMMU@2004-01-02 |  | 0.059% | 1.7% | 916 |
| ICPT@2012-10-11 | ICPT | 0.051% | 1.5% | 2006 |
| EBIX@2004-01-02 | EBIX | 0.050% | 1.5% | 2516 |
| RUN@2015-08-05 | RUN | 0.050% | 1.5% | 1297 |
| AVII@2004-01-02 | SRPT | 0.050% | 1.5% | 2320 |
| INCY@2004-01-02 | INCY | 0.049% | 1.4% | 2516 |
| AERI@2013-10-25 | AERI | 0.046% | 1.4% | 1718 |
| AEGR@2010-10-22 | AEGR | -0.043% | -1.3% | 812 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00191 | 172.2% | 0.3289% | 1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00214 | 151.2% | 0.3242% | 1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00169 | 170.8% | 0.2885% | 0.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00294 | 98.0% | 0.2879% | 0.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00210 | 120.1% | -0.2518% | -0.7% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00269 | -89.9% | -0.2417% | -0.7% | yes |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00257 | 84.2% | 0.2164% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00180 | 119.6% | 0.2159% | 0.6% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00202 | 106.0% | 0.2145% | 0.6% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00238 | -84.5% | -0.2016% | -0.6% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.36 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **72,977**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
