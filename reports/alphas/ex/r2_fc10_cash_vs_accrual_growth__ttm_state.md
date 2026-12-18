# r2_fc10_cash_vs_accrual_growth__ttm_state

__ttm as a state signal (kept until the next quarter replaces it).

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.74 / 0.74 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.89 / 0.89 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -47% / 12% / 5% |
| rank IC (1 session ahead), mean | 0.0050 |
| IC information ratio, annualised | 2.40 |
| IC t-stat (Newey-West, 10 lags) | 6.89 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0050 / 6.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.60 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.32 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | 0.45% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.98% / 0.17% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.67 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.81 | 0.67 |
| residual Sharpe after momentum and reversal | 0.74 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.72 |
| rank IC x 100 | 0.50 | 0.49 |
| IC t-stat | 6.89 | 6.17 |
| P&L t-stat, gross, unsmoothed | 2.60 | 2.12 |
| Sharpe, gross, best-net half-life | 0.81 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.22 |
| best-net half-life | 0 | 0 |
| style R² | 0.17 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.81 | **0.74** | 0.11 | -0.01 | 0.12 |
| unsmoothed (h0) | 0.81 | 0.74 | 0.11 | -0.01 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.07 | 0.05 | 0.00 | -0.03 | -0.06 | 0.32 | -0.00 | 0.13 | 0.07 | -0.14 | -0.14 | -0.02 | -0.07 | 0.26 | 0.17 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.32 | 0.81 | 0.45% | 0.45% | 3.6% |
| 2 | 0.16 | 0.61 | 0.23% | 0.39% | 3.1% |
| 5 | 0.10 | 0.53 | 0.14% | 0.37% | 2.9% |
| 10 | 0.07 | 0.49 | 0.10% | 0.35% | 2.8% |
| 20 | 0.03 | 0.44 | 0.04% | 0.34% | 2.7% |
| 40 | -0.05 | 0.34 | -0.07% | 0.32% | 2.5% |
| 60 | -0.10 | 0.28 | -0.15% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.50 | 0.45 | 0.41 | 0.40 | 0.40 | 0.39 | 0.39 | 0.38 | 0.38 | 0.37 | 0.36 | 0.35 | 0.36 | 0.35 | 0.35 | 0.35 | 0.34 | 0.33 | 0.33 | 0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.40 | 0.98 | 0.37 | 0.98 | 0.37 | 0.98 | 0.37 |
| 2013 | 0.39 | 0.94 | 0.31 | 0.94 | 0.31 | 0.94 | 0.31 |
| 2014 | 0.39 | 0.53 | -0.05 | 0.53 | -0.05 | 0.53 | -0.05 |
| 2015 | 0.46 | 0.46 | -0.11 | 0.46 | -0.11 | 0.46 | -0.11 |
| 2016 | 0.43 | 0.98 | 0.44 | 0.98 | 0.44 | 0.98 | 0.44 |
| 2017 | 0.85 | 1.55 | 1.07 | 1.55 | 1.07 | 1.55 | 1.07 |
| 2018 | 1.22 | 2.55 | 2.09 | 2.55 | 2.09 | 2.55 | 2.09 |
| 2019 | 0.04 | -1.05 | -1.62 | -1.05 | -1.62 | -1.05 | -1.62 |
| 2020 | -0.05 | -0.65 | -1.03 | -0.65 | -1.03 | -0.65 | -1.03 |
| 2021 | 0.87 | 2.09 | 1.66 | 2.09 | 1.66 | 2.09 | 1.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.81

- Top 1% of name-days: -47% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 1.21% against 1.16%).
- Against the market: long side 0.98% a year (Sharpe 0.76), short side 0.17% (Sharpe 0.14; positive = its names lagged the market); long share 85%. Raw: long 8.85%, short -7.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.29% | 0.33 | 0.34 |
| mid | 58% | 0.67% | 0.80 | 0.34 |
| high | 17% | 0.20% | 0.25 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.074% | 6.4% | 2014 |
| NVAX@2004-01-02 | NVAX | 0.051% | 4.4% | 985 |
| AAOI@2013-09-26 | AAOI | 0.039% | 3.4% | 1553 |
| CVNA@2017-04-28 | CVNA | -0.037% | -3.2% | 855 |
| BHVN@2017-05-04 | BHVN | -0.036% | -3.1% | 925 |
| CTRN@2005-05-18 | CTRN | 0.036% | 3.1% | 2280 |
| APPY@2007-08-28 | RIOT | -0.035% | -3.1% | 439 |
| DXCM@2005-04-14 | DXCM | 0.034% | 2.9% | 2414 |
| AEGR@2010-10-22 | AEGR | -0.033% | -2.9% | 817 |
| ARVN@2018-09-27 | ARVN | -0.033% | -2.8% | 525 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00127 | 281.1% | 0.3570% | 3.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00135 | 199.7% | -0.2703% | -2.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00120 | 151.2% | 0.1813% | 1.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00105 | 171.6% | -0.1794% | -1.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00130 | 130.4% | 0.1696% | 1.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00129 | 130.0% | 0.1677% | 1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00114 | 145.0% | -0.1657% | -1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00071 | 230.9% | 0.1638% | 1.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00089 | 172.2% | 0.1531% | 1.3% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00127 | 87.0% | -0.1108% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.50 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **49,716**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
