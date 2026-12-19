# r2_an14_rc_valuation_vs_fundamental__f_up_h21

As f_up, DECAY 21.

Family AN, catalogue idea AN14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.75 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.86 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 108% / 18% / 33% |
| rank IC (1 session ahead), mean | -0.0020 |
| IC information ratio, annualised | -0.40 |
| IC t-stat (Newey-West, 10 lags) | -1.28 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0020 / 0.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.41 |
| Sharpe, net, traded one session later | 0.41 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 0.59% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / 0.53% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.58 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.36 | 0.31 |
| residual Sharpe after momentum and reversal | 0.75 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.62 |
| rank IC x 100 | -0.20 | 0.13 |
| IC t-stat | -1.28 | 1.11 |
| P&L t-stat, gross, unsmoothed | 1.22 | 1.14 |
| Sharpe, gross, best-net half-life | 0.84 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.84 | **0.75** | 0.11 | -0.00 | 0.11 |
| unsmoothed (h0) | 0.36 | 0.42 | 0.07 | -0.07 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.13 | -0.15 | 0.16 | -0.07 | 0.04 | 0.26 | -0.00 | -0.04 | 0.22 | -0.12 | -0.06 | -0.02 | 0.00 | 0.02 | 0.19 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | 0.36 | -1.03% | 1.50% | 11.9% |
| 2 | -0.52 | 0.17 | -0.95% | 1.03% | 8.2% |
| 5 | -0.40 | 0.22 | -0.69% | 0.85% | 6.8% |
| 10 | -0.22 | 0.35 | -0.36% | 0.70% | 5.5% |
| 20 | -0.01 | 0.51 | -0.01% | 0.55% | 4.3% |
| 40 | 0.32 | 0.77 | 0.47% | 0.42% | 3.3% |
| 60 | 0.41 | 0.84 | 0.59% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.20 | -0.19 | -0.21 | -0.24 | -0.24 | -0.27 | -0.29 | -0.25 | -0.22 | -0.23 | -0.25 | -0.25 | -0.28 | -0.29 | -0.27 | -0.22 | -0.22 | -0.28 | -0.20 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.44 | 0.44 | -0.09 | 0.80 | -0.26 | 0.44 | -0.09 |
| 2013 | -0.02 | 1.74 | 1.19 | 1.80 | 0.51 | 1.74 | 1.19 |
| 2014 | -0.23 | 1.01 | 0.41 | 0.58 | -0.59 | 1.01 | 0.41 |
| 2015 | -0.52 | 0.00 | -0.51 | 1.08 | 0.12 | 0.00 | -0.51 |
| 2016 | 0.18 | -0.48 | -0.89 | 0.14 | -0.77 | -0.48 | -0.89 |
| 2017 | -1.17 | -0.56 | -1.02 | -1.50 | -2.18 | -0.56 | -1.02 |
| 2018 | -0.28 | 1.45 | 1.07 | 0.10 | -0.78 | 1.45 | 1.07 |
| 2019 | -0.34 | 1.11 | 0.69 | 0.12 | -0.81 | 1.11 | 0.69 |
| 2020 | -0.48 | 0.68 | 0.33 | 0.02 | -0.63 | 0.68 | 0.33 |
| 2021 | -0.15 | 2.53 | 2.15 | 0.48 | -0.42 | 2.53 | 2.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.84

- Top 1% of name-days: 108% of the gross P&L (18% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 1.23% against 1.22%).
- Against the market: long side 0.68% a year (Sharpe 0.41), short side 0.53% (Sharpe 0.59; positive = its names lagged the market); long share 56%. Raw: long 8.08%, short -6.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.09% | 0.12 | 0.18 |
| mid | 29% | 0.35% | 0.39 | 0.31 |
| high | 64% | 0.78% | 0.66 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.104% | 8.5% | 985 |
| AMD@2004-01-02 | AMD | 0.085% | 7.0% | 1487 |
| FB@2012-05-18 | FB | 0.072% | 6.0% | 2117 |
| SQ@2015-11-19 | SQ | 0.071% | 5.8% | 1234 |
| GPRO@2014-06-26 | GPRO | -0.069% | -5.7% | 1199 |
| MTSI@2012-03-15 | MTSI | -0.060% | -4.9% | 1678 |
| NVDA@2004-01-02 | NVDA | 0.053% | 4.4% | 2472 |
| SNAP@2017-03-02 | SNAP | 0.049% | 4.0% | 903 |
| ARNA@2004-01-02 | ARNA | 0.048% | 3.9% | 1521 |
| CVNA@2017-04-28 | CVNA | 0.046% | 3.8% | 903 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-02-07 | MTSI@2012-03-15 | MTSI | 0.01385 | -36.7% | -0.5086% | -4.2% |  |
| 2018-05-30 | DKS@2004-01-02 | DKS | 0.01389 | 25.8% | 0.3587% | 2.9% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00277 | 108.3% | 0.2996% | 2.5% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00412 | 62.5% | 0.2573% | 2.1% |  |
| 2019-11-22 | STNE@2018-10-25 | STNE | 0.01170 | 20.5% | 0.2398% | 2.0% |  |
| 2020-04-22 | SNAP@2017-03-02 | SNAP | 0.00651 | 36.7% | 0.2393% | 2.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00119 | 199.7% | -0.2379% | -2.0% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | 0.00334 | -71.0% | -0.2370% | -1.9% |  |
| 2013-07-25 | FB@2012-05-18 | FB | 0.00800 | 29.6% | 0.2369% | 1.9% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | 0.00276 | 74.6% | 0.2057% | 1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.36

- Top 1% of name-days: 487% of the gross P&L (31% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 0.72% against 0.70%).
- Against the market: long side 0.72% a year (Sharpe 0.30), short side -0.04% (Sharpe -0.03; positive = its names lagged the market); long share 107%. Raw: long 7.39%, short -6.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 0.40% | 0.44 | 0.16 |
| mid | 10% | 0.07% | 0.05 | 0.27 |
| high | 33% | 0.23% | 0.15 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | 0.088% | 12.7% | 2265 |
| ROSE@2006-02-13 |  | -0.088% | -12.6% | 898 |
| AMD@2004-01-02 | AMD | 0.080% | 11.5% | 1280 |
| SAM@2004-01-02 | SAM | -0.075% | -10.8% | 2265 |
| SNDK@2004-01-02 |  | -0.070% | -10.1% | 1107 |
| ARO@2004-01-02 | ARO | -0.066% | -9.5% | 582 |
| SPR@2006-11-21 | SPR | 0.065% | 9.4% | 2265 |
| APA@2004-01-02 | APA | -0.064% | -9.2% | 2244 |
| TSLA@2010-06-29 | TSLA | 0.063% | 9.0% | 2265 |
| W@2014-10-02 | W | 0.061% | 8.8% | 1325 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-03-14 | WAGE@2012-05-10 | WAGE | 0.01492 | 30.5% | 0.4554% | 6.6% |  |
| 2014-09-17 | AUXL@2004-07-23 | AUXL | 0.00950 | 44.9% | 0.4263% | 6.1% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | 0.00848 | 43.1% | 0.3651% | 5.3% |  |
| 2015-10-06 | PMCS@2004-01-02 | PMCS | 0.00934 | 33.2% | 0.3098% | 4.5% |  |
| 2015-11-02 | DYAX@2004-01-02 | DYAX | 0.01060 | 28.4% | 0.3011% | 4.3% |  |
| 2016-09-06 | KPTI@2013-11-06 | KPTI | 0.01893 | -15.5% | -0.2942% | -4.2% |  |
| 2019-08-07 | WTW@2004-01-02 | WW | 0.00675 | 42.6% | 0.2881% | 4.1% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.00586 | 48.1% | 0.2823% | 4.1% |  |
| 2016-11-10 | CAG@2004-01-02 | CAG | 0.00966 | -28.3% | -0.2735% | -3.9% |  |
| 2012-08-02 | ARO@2004-01-02 | ARO | 0.00815 | -32.8% | -0.2671% | -3.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.12 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **89,945**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
