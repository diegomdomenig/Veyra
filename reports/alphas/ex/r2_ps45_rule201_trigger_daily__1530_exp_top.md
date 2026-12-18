# r2_ps45_rule201_trigger_daily__1530_exp_top

__1530_exp, events in the more liquid half only.

Family PS, catalogue idea PS45; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.74 / 0.74 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.64 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 84% / 54% / -18% |
| rank IC (1 session ahead), mean | -0.0030 |
| IC information ratio, annualised | -0.37 |
| IC t-stat (Newey-West, 10 lags) | -0.85 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0229 / -1.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.00 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.87 |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -1.29 |
| annual return, net of 5 bps | -0.56% |
| daily turnover | 14.0% |
| cost-model cost a year | 7.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.32% / 1.76% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 48% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.61.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.67 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.58 | 0.67 |
| residual Sharpe after momentum and reversal | 0.74 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.73 |
| rank IC x 100 | -0.30 | 0.23 |
| IC t-stat | -0.85 | 0.81 |
| P&L t-stat, gross, unsmoothed | 2.00 | 2.37 |
| Sharpe, gross, best-net half-life | 0.29 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | 0.01 |
| best-net half-life | 5 | 60 |
| style R² | 0.21 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.58 | **0.74** | -0.10 | -0.29 | 0.03 |
| unsmoothed (h0) | 0.58 | 0.74 | -0.10 | -0.29 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.16 | -0.26 | 0.03 | 0.07 | -0.34 | -0.09 | 0.17 | -0.01 | -0.01 | -0.05 | -0.02 | 0.02 | -0.01 | -0.05 | 0.21 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.87 | 0.58 | -6.14% | 10.11% | 80.3% |
| 2 | -0.23 | 0.41 | -1.36% | 3.55% | 28.1% |
| 5 | -0.11 | 0.29 | -0.56% | 1.77% | 14.0% |
| 10 | -0.22 | 0.07 | -1.00% | 1.04% | 8.3% |
| 20 | -0.27 | -0.04 | -1.12% | 0.71% | 5.6% |
| 40 | -0.18 | 0.03 | -0.72% | 0.58% | 4.6% |
| 60 | -0.13 | 0.07 | -0.52% | 0.55% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.30 | 0.15 | -0.24 | -0.39 | -0.32 | -0.35 | -0.40 | -0.35 | -0.07 | -0.30 | -0.72 | 0.10 | -0.14 | -0.54 | -0.77 | -0.43 | -0.06 | -0.12 | -0.22 | -0.55 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.93 | 0.34 | -1.34 | 0.34 | -1.34 | -0.68 | -0.96 |
| 2013 | 0.24 | 0.20 | -1.07 | 0.20 | -1.07 | 1.19 | 0.81 |
| 2014 | 0.51 | 2.04 | 0.30 | 2.04 | 0.30 | 1.54 | 1.11 |
| 2015 | 0.23 | 0.45 | -0.90 | 0.45 | -0.90 | 0.83 | 0.41 |
| 2016 | 0.77 | -0.78 | -2.23 | -0.78 | -2.23 | -0.82 | -1.39 |
| 2017 | -0.33 | -0.16 | -1.71 | -0.16 | -1.71 | 0.29 | -0.33 |
| 2018 | 1.10 | 0.47 | -1.62 | 0.47 | -1.62 | -0.02 | -0.57 |
| 2019 | 0.39 | 2.90 | 1.58 | 2.90 | 1.58 | 1.58 | 1.13 |
| 2020 | -1.55 | 0.16 | -1.24 | 0.16 | -1.24 | -0.57 | -1.01 |
| 2021 | -2.36 | 0.36 | -1.05 | 0.36 | -1.05 | -0.10 | -0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.58

- Top 1% of name-days: 84% of the gross P&L (54% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 4.31% against 4.10%).
- Against the market: long side 0.28% a year (Sharpe 0.09), short side 3.82% (Sharpe 0.46; positive = its names lagged the market); long share 7%. Raw: long 2.50%, short 1.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -9% | -0.37% | -0.17 | 0.10 |
| mid | 36% | 1.46% | 0.33 | 0.18 |
| high | 73% | 3.00% | 0.49 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRC@2014-12-01 | CRC | -0.595% | -14.5% | 453 |
| CLVS@2011-11-16 | CLVS | 0.554% | 13.5% | 938 |
| I@2013-04-18 | I | 0.512% | 12.5% | 218 |
| CY@2004-01-02 | CY | -0.503% | -12.3% | 943 |
| TSRO@2012-06-28 |  | -0.429% | -10.5% | 646 |
| ANV@2007-05-10 | ANV | -0.429% | -10.5% | 172 |
| OSTK@2004-01-02 | OSTK | 0.407% | 9.9% | 1084 |
| HZNP@2011-07-28 | HZNP | 0.322% | 7.8% | 1050 |
| WFR@2004-01-02 | SUNE | -0.300% | -7.3% | 298 |
| MDV@2006-03-15 | MDVN | -0.296% | -7.2% | 524 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-10 | CY@2004-01-02 | CY | -0.10480 | 48.9% | -5.1234% | -12.5% |  |
| 2019-11-18 | I@2013-04-18 | I | -0.08877 | -40.1% | 3.5615% | 8.7% |  |
| 2015-11-24 | WFR@2004-01-02 | SUNE | -0.09448 | 37.3% | -3.5273% | -8.6% |  |
| 2013-04-09 | ANV@2007-05-10 | ANV | -0.11120 | 30.2% | -3.3577% | -8.2% |  |
| 2016-03-31 | MDV@2006-03-15 | MDVN | -0.12719 | 23.0% | -2.9221% | -7.1% |  |
| 2019-09-16 | CRC@2014-12-01 | CRC | -0.07544 | 38.0% | -2.8658% | -7.0% |  |
| 2019-12-05 | CLVS@2011-11-16 | CLVS | -0.08726 | -26.9% | 2.3470% | 5.7% |  |
| 2018-11-16 | TSRO@2012-06-28 | TSRO | -0.07083 | 31.5% | -2.2295% | -5.4% |  |
| 2016-11-30 | TOH@2007-10-08 | REN | -0.10591 | 20.3% | -2.1455% | -5.2% |  |
| 2015-09-28 | HZNP@2011-07-28 | HZNP | -0.09923 | -21.0% | 2.0801% | 5.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.67 | -0.43 | -0.24 |

## Trials

Trials in this window, every evaluation counted: **47,448**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
