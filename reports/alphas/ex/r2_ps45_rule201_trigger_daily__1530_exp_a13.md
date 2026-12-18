# r2_ps45_rule201_trigger_daily__1530_exp_a13

After expiry held over the first three unrestricted days (ages 1-3).

Family PS, catalogue idea PS45; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.59** |
| Sharpe, gross, unsmoothed | 1.59 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.73 / 1.73 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.75 / 1.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 41% / 45% / 9% |
| rank IC (1 session ahead), mean | -0.0057 |
| IC information ratio, annualised | -0.71 |
| IC t-stat (Newey-West, 10 lags) | -2.35 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0073 / -1.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.63 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | -1.31 |
| Sharpe, net of the cost model ($100M) | -10.15 |
| annual return, net of 5 bps | 1.39% |
| daily turnover | 63.2% |
| cost-model cost a year | 74.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.50% / 9.10% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.59 | 1.31 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.59 | 1.31 |
| residual Sharpe after momentum and reversal | 1.73 | 1.50 |
| Sharpe, gross, returns clipped at ±30% | 1.75 | 1.45 |
| rank IC x 100 | -0.57 | -0.08 |
| IC t-stat | -2.35 | -0.50 |
| P&L t-stat, gross, unsmoothed | 4.63 | 3.87 |
| Sharpe, gross, best-net half-life | 1.59 | 1.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.35 |
| best-net half-life | 0 | 0 |
| style R² | 0.08 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.59 | **1.73** | -0.00 | -0.26 | 0.02 |
| unsmoothed (h0) | 1.59 | 1.73 | -0.00 | -0.26 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.08 | -0.12 | -0.02 | 0.07 | -0.12 | -0.00 | 0.16 | -0.00 | -0.05 | -0.05 | -0.06 | 0.08 | -0.03 | -0.00 | 0.08 | 0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.23 | 1.59 | 1.39% | 7.96% | 63.2% |
| 2 | -0.18 | 0.69 | -0.82% | 3.74% | 29.7% |
| 5 | -0.29 | 0.33 | -1.15% | 2.21% | 17.5% |
| 10 | -0.40 | 0.08 | -1.46% | 1.49% | 11.8% |
| 20 | -0.47 | -0.10 | -1.66% | 1.07% | 8.5% |
| 40 | -0.43 | -0.12 | -1.54% | 0.85% | 6.8% |
| 60 | -0.35 | -0.07 | -1.30% | 0.78% | 6.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.57 | -0.64 | -0.69 | -0.72 | -0.75 | -0.67 | -0.69 | -0.79 | -0.88 | -0.89 | -0.83 | -0.79 | -0.73 | -0.76 | -0.88 | -0.67 | -0.64 | -0.75 | -0.73 | -0.65 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.05 | 1.30 | 0.01 | 1.30 | 0.01 | 1.30 | 0.01 |
| 2013 | -0.42 | 3.32 | 1.86 | 3.32 | 1.86 | 3.32 | 1.86 |
| 2014 | -1.05 | 2.83 | 1.31 | 2.83 | 1.31 | 2.83 | 1.31 |
| 2015 | -1.47 | 2.85 | 1.60 | 2.85 | 1.60 | 2.85 | 1.60 |
| 2016 | 0.76 | 0.96 | -0.61 | 0.96 | -0.61 | 0.96 | -0.61 |
| 2017 | -0.38 | 1.68 | 0.25 | 1.68 | 0.25 | 1.68 | 0.25 |
| 2018 | -0.43 | 0.93 | -0.53 | 0.93 | -0.53 | 0.93 | -0.53 |
| 2019 | 0.24 | 1.44 | 0.02 | 1.44 | 0.02 | 1.44 | 0.02 |
| 2020 | 0.28 | 1.29 | -0.09 | 1.29 | -0.09 | 1.29 | -0.09 |
| 2021 | -2.27 | -0.07 | -1.12 | -0.07 | -1.12 | -0.07 | -1.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.59

- Top 1% of name-days: 41% of the gross P&L (45% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.75 (return a year 9.89% against 9.59%).
- Against the market: long side 0.50% a year (Sharpe 0.16), short side 9.10% (Sharpe 1.27; positive = its names lagged the market); long share 5%. Raw: long 8.33%, short 1.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 4.84% | 1.42 | 0.35 |
| mid | 28% | 2.73% | 0.71 | 0.35 |
| high | 21% | 2.02% | 0.65 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.304% | -3.2% | 2306 |
| OSG@2004-01-02 | OSG | 0.286% | 3.0% | 209 |
| INHX@2004-06-04 |  | -0.274% | -2.9% | 28 |
| FRED@2004-01-02 | FRED | 0.261% | 2.7% | 1425 |
| SPWRA@2008-09-30 | SPWR | -0.240% | -2.5% | 2311 |
| NVAX@2004-01-02 | NVAX | 0.237% | 2.5% | 972 |
| VHC@2007-12-26 | VHC | 0.229% | 2.4% | 838 |
| ZFGN@2014-06-19 | ZFGN | 0.216% | 2.3% | 250 |
| HTI@2004-11-01 | HALO | 0.211% | 2.2% | 2496 |
| OSTK@2004-01-02 | OSTK | 0.198% | 2.1% | 2160 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.01886 | 140.1% | -2.6420% | -2.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.01818 | 145.0% | -2.6351% | -2.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.01858 | 130.4% | -2.4230% | -2.5% |  |
| 2021-06-30 | CVM@2004-01-02 | CVM | -0.04839 | -32.3% | 1.5653% | 1.6% |  |
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | -0.02575 | -60.6% | 1.5601% | 1.6% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.02106 | 73.9% | -1.5557% | -1.6% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.01912 | 74.6% | -1.4260% | -1.5% |  |
| 2019-12-27 | MIK@2014-06-27 | MIK | -0.04210 | 32.9% | -1.3847% | -1.4% |  |
| 2013-09-13 | AVN@2004-01-02 | AVNR | -0.07500 | -18.2% | 1.3678% | 1.4% |  |
| 2013-07-15 | CSIQ@2006-11-09 | CSIQ | -0.06476 | 20.6% | -1.3345% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.61 | -0.50 | -0.46 |

## Trials

Trials in this window, every evaluation counted: **47,224**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
