# r2_al1_fda_decision_reaction_drift__ap_avol15

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, reactions with at least 1.5 times the mean dollar volume, x = clip(RZ, +-4), decayed over 20.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.09** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.06 / -0.11 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.04 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -121% / 27% / 5% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 0.30 |
| IC t-stat (Newey-West, 10 lags) | 0.54 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.12 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.01 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | -0.09% |
| daily turnover | 4.2% |
| cost-model cost a year | 2.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.51% / 1.12% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 4% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.09 | -0.10 |
| best-gross half-life | 60 | 10 |
| Sharpe, gross, unsmoothed | -0.04 | -0.12 |
| residual Sharpe after momentum and reversal | 0.06 | -0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.04 | -0.10 |
| rank IC x 100 | 0.30 | 0.50 |
| IC t-stat | 0.54 | 0.74 |
| P&L t-stat, gross, unsmoothed | -0.12 | -0.38 |
| Sharpe, gross, best-net half-life | 0.09 | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | -0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.01 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.09 | **0.06** | 0.07 | 0.03 | 0.00 |
| unsmoothed (h0) | -0.04 | -0.11 | 0.00 | 0.13 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.06 | -0.06 | 0.03 | 0.01 | -0.02 | 0.03 | -0.01 | 0.01 | 0.04 | -0.03 | -0.01 | 0.05 | -0.00 | -0.00 | 0.01 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.25 | -0.04 | -1.40% | 1.09% | 8.6% |
| 2 | -0.28 | -0.13 | -1.81% | 0.89% | 7.0% |
| 5 | -0.21 | -0.07 | -1.39% | 0.76% | 6.0% |
| 10 | -0.16 | -0.04 | -1.12% | 0.68% | 5.4% |
| 20 | -0.12 | -0.00 | -0.83% | 0.62% | 4.9% |
| 40 | -0.08 | 0.02 | -0.63% | 0.56% | 4.4% |
| 60 | -0.01 | 0.09 | -0.09% | 0.52% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.36 | 0.58 | 0.46 | 0.43 | 0.60 | 0.55 | 0.58 | 0.61 | 0.90 | 0.88 | 0.86 | 0.91 | 0.99 | 1.05 | 0.91 | 0.90 | 0.79 | 0.94 | 0.93 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 2.72 | 0.33 | 0.22 | 0.66 | 0.48 | 0.33 | 0.22 |
| 2013 | -4.07 | 0.10 | -0.02 | 0.38 | -0.00 | 0.10 | -0.02 |
| 2014 | 0.35 | -0.85 | -0.97 | -3.16 | -3.37 | -0.85 | -0.97 |
| 2015 | 0.02 | 0.68 | 0.54 | -0.67 | -0.91 | 0.68 | 0.54 |
| 2016 | 6.20 | 0.10 | 0.02 | 2.28 | 2.19 | 0.10 | 0.02 |
| 2017 | -0.94 | 0.63 | 0.53 | -0.29 | -0.54 | 0.63 | 0.53 |
| 2018 | -0.60 | -0.82 | -0.94 | 0.25 | -0.02 | -0.82 | -0.94 |
| 2019 | 1.21 | -0.47 | -0.55 | 0.84 | 0.64 | -0.47 | -0.55 |
| 2020 | 1.68 | 1.52 | 1.42 | -0.09 | -0.32 | 1.52 | 1.42 |
| 2021 | -1.96 | -0.39 | -0.50 | -0.03 | -0.25 | -0.39 | -0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.09

- Top 1% of name-days: -121% of the gross P&L (27% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.28% against 0.67%).
- Against the market: long side -0.51% a year (Sharpe -0.06), short side 1.12% (Sharpe 0.14; positive = its names lagged the market); long share -84%. Raw: long 6.71%, short -6.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 229% | 1.54% | 0.41 | 0.17 |
| mid | -379% | -2.55% | -0.48 | 0.23 |
| high | 250% | 1.69% | 0.35 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ANAC@2010-11-24 |  | -1.030% | -152.8% | 500 |
| EOLS@2018-02-08 | EOLS | -1.000% | -148.4% | 274 |
| HZNP@2011-07-28 | HZNP | 0.678% | 100.6% | 1964 |
| EXEL@2004-01-02 | EXEL | 0.571% | 84.7% | 1573 |
| EGRX@2014-02-12 | EGRX | -0.558% | -82.8% | 1604 |
| REGN@2004-01-02 | REGN | 0.528% | 78.3% | 2373 |
| KPTI@2013-11-06 | KPTI | -0.510% | -75.7% | 1584 |
| VRTX@2004-01-02 | VRTX | 0.474% | 70.3% | 2373 |
| BCRX@2004-01-02 | BCRX | 0.443% | 65.7% | 963 |
| VNDA@2006-04-12 | VNDA | 0.441% | 65.5% | 2033 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-05-16 | EOLS@2018-02-08 | EOLS | 0.18818 | -17.4% | -3.2785% | -48.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.01613 | 199.7% | -3.2222% | -47.9% |  |
| 2019-06-05 | EOLS@2018-02-08 | EOLS | 0.18948 | 16.2% | 3.0704% | 45.6% |  |
| 2016-03-18 | EGRX@2014-02-12 | EGRX | 0.15755 | -19.0% | -2.9877% | -44.4% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.04573 | 55.4% | 2.5314% | 37.6% |  |
| 2019-06-07 | EOLS@2018-02-08 | EOLS | 0.18304 | -13.8% | -2.5262% | -37.5% |  |
| 2014-11-07 | SLXP@2004-01-02 | SLXP | -0.07309 | -34.0% | 2.4836% | 36.9% |  |
| 2020-01-22 | BPMC@2015-04-30 | BPMC | 0.19953 | -12.4% | -2.4822% | -36.9% |  |
| 2017-05-09 | VRX@2004-01-02 | VRX | 0.10290 | 24.1% | 2.4799% | 36.8% |  |
| 2019-05-17 | EOLS@2018-02-08 | EOLS | 0.18791 | -12.5% | -2.3399% | -34.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.04

- Top 1% of name-days: -78% of the gross P&L (40% of the absolute contributions); top 10 names: -113%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.10% against -0.22%).
- Against the market: long side 0.06% a year (Sharpe 0.01), short side -0.32% (Sharpe -0.05; positive = its names lagged the market); long share -21%. Raw: long 2.16%, short -2.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -270% | 0.59% | 0.19 | 0.07 |
| mid | -154% | 0.33% | 0.09 | 0.08 |
| high | 524% | -1.14% | -0.29 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALXN@2004-01-02 | ALXN | -0.756% | 347.9% | 877 |
| PRTK@2014-10-31 | PRTK | -0.612% | 281.8% | 271 |
| GILD@2004-01-02 | GILD | -0.601% | 276.7% | 917 |
| VRX@2004-01-02 | BHC | -0.558% | 256.9% | 917 |
| ESPR@2013-06-26 | ESPR | 0.553% | -254.5% | 729 |
| ACAD@2004-05-27 | ACAD | 0.494% | -227.2% | 857 |
| APLS@2017-11-09 | APLS | 0.459% | -211.4% | 319 |
| JNJ@2004-01-02 | JNJ | 0.445% | -204.9% | 917 |
| RMTI@2004-01-02 | RMTI | 0.421% | -193.7% | 387 |
| INSM@2004-01-02 | INSM | 0.401% | -184.4% | 854 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-25 | WPI@2004-01-02 | AGN | 0.13483 | 25.4% | 3.4194% | -157.5% |  |
| 2020-03-16 | ESPR@2013-06-26 | ESPR | -0.16057 | -20.3% | 3.2598% | -150.2% |  |
| 2020-03-12 | ESPR@2013-06-26 | ESPR | -0.15394 | -18.5% | 2.8507% | -131.3% |  |
| 2021-05-27 | APLS@2017-11-09 | APLS | 0.22189 | 10.1% | 2.2327% | -102.9% |  |
| 2016-05-11 | RMTI@2004-01-02 | RMTI | 0.14207 | 15.4% | 2.1932% | -101.0% |  |
| 2020-03-16 | ABBVw@2012-12-10 | ABBV | 0.16181 | -13.0% | -2.1039% | 96.9% |  |
| 2016-06-28 | ICPT@2012-10-11 | ICPT | 0.14501 | 14.3% | 2.0753% | -95.6% |  |
| 2020-03-17 | ESPR@2013-06-26 | ESPR | -0.16038 | 12.8% | -2.0456% | 94.2% |  |
| 2020-04-17 | GILD@2004-01-02 | GILD | -0.19793 | 9.7% | -1.9266% | 88.8% |  |
| 2018-11-09 | CHRS@2014-11-06 | CHRS | -0.12180 | -15.7% | 1.9144% | -88.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.59 | 0.89 | -0.35 |

## Trials

Trials in this window, every evaluation counted: **75,014**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
