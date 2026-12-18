# r2_ps42_extreme_day_info_split__1530_ts_z_c30

__1530_ts_z with the low-info cut at 0.30.

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.95 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.85 / 0.85 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.91 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 59% / 17% / 16% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.65 |
| IC t-stat (Newey-West, 10 lags) | 1.60 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0064 / 2.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.74 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.88 |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | -0.26% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / 0.20% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 1.15 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.95 | 1.15 |
| residual Sharpe after momentum and reversal | 0.85 | 1.03 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 1.14 |
| rank IC x 100 | 0.12 | 0.20 |
| IC t-stat | 1.60 | 2.17 |
| P&L t-stat, gross, unsmoothed | 2.74 | 3.38 |
| Sharpe, gross, best-net half-life | 0.32 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | 0.38 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.95 | **0.85** | -0.00 | 0.29 | 0.02 |
| unsmoothed (h0) | 0.95 | 0.85 | -0.00 | 0.29 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.15 | 0.00 | -0.07 | -0.00 | 0.17 | 0.05 | -0.17 | 0.08 | -0.04 | -0.02 | 0.05 | 0.10 | 0.08 | 0.03 | 0.11 | -0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.88 | 0.95 | -7.59% | 15.50% | 123.0% |
| 2 | -0.58 | 0.72 | -2.73% | 5.91% | 46.9% |
| 5 | -0.55 | 0.50 | -1.69% | 2.98% | 23.6% |
| 10 | -0.46 | 0.37 | -1.13% | 1.79% | 14.2% |
| 20 | -0.33 | 0.31 | -0.68% | 1.07% | 8.5% |
| 40 | -0.19 | 0.32 | -0.35% | 0.69% | 5.5% |
| 60 | -0.14 | 0.32 | -0.26% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.07 | 0.00 | 0.06 | -0.01 | 0.06 | 0.09 | 0.04 | 0.02 | -0.04 | 0.03 | 0.00 | -0.04 | -0.02 | 0.05 | 0.11 | 0.04 | 0.08 | 0.02 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 1.46 | -0.54 | 1.46 | -0.54 | 1.07 | 0.38 |
| 2013 | 0.24 | 2.47 | -0.58 | 2.47 | -0.58 | 0.02 | -0.80 |
| 2014 | -0.31 | 0.04 | -2.58 | 0.04 | -2.58 | -0.33 | -0.83 |
| 2015 | 0.02 | 1.95 | 0.08 | 1.95 | 0.08 | 0.52 | -0.06 |
| 2016 | 0.16 | 0.39 | -1.21 | 0.39 | -1.21 | -0.09 | -0.72 |
| 2017 | 0.06 | 0.07 | -1.88 | 0.07 | -1.88 | 0.76 | 0.23 |
| 2018 | 0.04 | -1.03 | -3.27 | -1.03 | -3.27 | 0.41 | -0.30 |
| 2019 | 0.09 | 1.75 | -0.24 | 1.75 | -0.24 | 0.05 | -0.48 |
| 2020 | 0.69 | 1.35 | 0.15 | 1.35 | 0.15 | 0.65 | 0.39 |
| 2021 | 0.12 | 1.14 | 0.01 | 1.14 | 0.01 | 0.21 | -0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.95

- Top 1% of name-days: 59% of the gross P&L (17% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 7.33% against 8.12%).
- Against the market: long side 2.19% a year (Sharpe 0.35), short side 5.90% (Sharpe 0.99; positive = its names lagged the market); long share 27%. Raw: long 7.91%, short 0.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 4.09% | 0.80 | 0.31 |
| mid | 31% | 2.51% | 0.51 | 0.29 |
| high | 19% | 1.53% | 0.36 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | 0.405% | 5.0% | 104 |
| IPOC@2020-06-12 | CLOV | 0.391% | 4.8% | 3 |
| DPII@2004-01-02 | INFI | -0.363% | -4.5% | 48 |
| GME@2004-01-02 | GME | 0.319% | 3.9% | 24 |
| ITCI@2014-01-31 | ITCI | 0.292% | 3.6% | 55 |
| ICPT@2012-10-11 | ICPT | 0.285% | 3.5% | 82 |
| IDIX@2004-07-22 | IDIX | 0.278% | 3.4% | 5 |
| APLS@2017-11-09 | APLS | -0.276% | -3.4% | 19 |
| CWEI@2004-01-02 | CWEI | -0.250% | -3.1% | 86 |
| BLNK@2018-02-14 | BLNK | 0.236% | 2.9% | 6 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.06432 | 85.8% | 5.5204% | 6.8% |  |
| 2015-01-16 | ASPS@2009-08-10 | ASPS | 0.05829 | 50.6% | 2.9480% | 3.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.02097 | 134.8% | 2.8275% | 3.5% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.05510 | 48.3% | 2.6616% | 3.3% |  |
| 2012-01-10 | IDIX@2004-07-22 | IDIX | 0.10435 | 24.2% | 2.5277% | 3.1% |  |
| 2017-02-14 | CYNO@2005-12-09 | CYNO | -0.08474 | 28.0% | -2.3735% | -2.9% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.02675 | 72.0% | 1.9268% | 2.4% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.02310 | 79.9% | -1.8468% | -2.3% |  |
| 2021-06-03 | BBBY@2004-01-02 | BBBY | 0.06479 | -27.8% | -1.8020% | -2.2% |  |
| 2015-11-24 | WFR@2004-01-02 | SUNE | 0.04825 | 37.3% | 1.8013% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.09 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **38,908**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
