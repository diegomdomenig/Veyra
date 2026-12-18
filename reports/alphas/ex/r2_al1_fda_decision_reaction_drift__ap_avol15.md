# r2_al1_fda_decision_reaction_drift__ap_avol15

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, reactions with at least 1.5 times the mean dollar volume, x = clip(RZ, +-4), decayed over 20.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.07** |
| Sharpe, gross, unsmoothed | -0.10 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.05 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.01 / -0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -116% / 27% / -37% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.47 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.03 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 4.1% |
| cost-model cost a year | 2.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.66% / 1.16% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 3% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.07 | -0.12 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.10 | -0.15 |
| residual Sharpe after momentum and reversal | 0.05 | -0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.01 | -0.18 |
| rank IC x 100 | 0.27 | 0.61 |
| IC t-stat | 0.47 | 0.87 |
| P&L t-stat, gross, unsmoothed | -0.30 | -0.47 |
| Sharpe, gross, best-net half-life | 0.07 | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | -0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.07 | **0.05** | 0.06 | 0.03 | 0.00 |
| unsmoothed (h0) | -0.10 | -0.17 | 0.01 | 0.12 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.05 | -0.05 | 0.03 | 0.01 | -0.02 | 0.03 | -0.01 | 0.01 | 0.03 | -0.03 | -0.01 | 0.05 | -0.00 | -0.00 | 0.01 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | -0.10 | -1.68% | 1.07% | 8.5% |
| 2 | -0.32 | -0.17 | -2.04% | 0.88% | 7.0% |
| 5 | -0.23 | -0.10 | -1.55% | 0.74% | 5.9% |
| 10 | -0.16 | -0.04 | -1.09% | 0.67% | 5.3% |
| 20 | -0.13 | -0.02 | -0.91% | 0.61% | 4.8% |
| 40 | -0.08 | 0.01 | -0.66% | 0.55% | 4.4% |
| 60 | -0.03 | 0.07 | -0.19% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.43 | 0.58 | 0.45 | 0.45 | 0.60 | 0.52 | 0.63 | 0.65 | 0.91 | 0.84 | 0.65 | 0.77 | 0.91 | 1.11 | 0.90 | 0.90 | 0.76 | 0.88 | 0.90 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 2.62 | 0.33 | 0.22 | 0.66 | 0.48 | 0.33 | 0.22 |
| 2013 | -4.38 | 0.08 | -0.03 | 0.44 | -0.00 | 0.08 | -0.03 |
| 2014 | 0.46 | -0.50 | -0.61 | -2.76 | -2.97 | -0.50 | -0.61 |
| 2015 | 1.04 | 0.89 | 0.76 | -1.02 | -1.24 | 0.89 | 0.76 |
| 2016 | 6.20 | 0.03 | -0.05 | 2.28 | 2.19 | 0.03 | -0.05 |
| 2017 | -0.94 | 0.63 | 0.53 | -0.29 | -0.54 | 0.63 | 0.53 |
| 2018 | -0.51 | -0.86 | -0.99 | 0.06 | -0.21 | -0.86 | -0.99 |
| 2019 | -0.13 | -0.82 | -0.90 | 0.33 | 0.04 | -0.82 | -0.90 |
| 2020 | 1.68 | 1.46 | 1.36 | -0.09 | -0.32 | 1.46 | 1.36 |
| 2021 | -2.15 | -0.38 | -0.49 | -0.10 | -0.31 | -0.38 | -0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.07

- Top 1% of name-days: -116% of the gross P&L (27% of the absolute contributions); top 10 names: -37%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.07% against 0.56%).
- Against the market: long side -0.66% a year (Sharpe -0.07), short side 1.16% (Sharpe 0.14; positive = its names lagged the market); long share -132%. Raw: long 6.56%, short -5.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 318% | 1.79% | 0.45 | 0.18 |
| mid | -517% | -2.91% | -0.53 | 0.22 |
| high | 298% | 1.68% | 0.35 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ANAC@2010-11-24 |  | -1.069% | -190.0% | 500 |
| EOLS@2018-02-08 | EOLS | -1.027% | -182.4% | 274 |
| EXEL@2004-01-02 | EXEL | 0.571% | 101.5% | 1573 |
| EGRX@2014-02-12 | EGRX | -0.559% | -99.3% | 1604 |
| REGN@2004-01-02 | REGN | 0.554% | 98.4% | 2373 |
| KPTI@2013-11-06 | KPTI | -0.525% | -93.3% | 1584 |
| BCRX@2004-01-02 | BCRX | 0.487% | 86.5% | 963 |
| SGEN@2004-01-02 | SGEN | 0.476% | 84.5% | 2373 |
| LLY@2004-01-02 | LLY | 0.458% | 81.4% | 2373 |
| VRTX@2004-01-02 | VRTX | 0.428% | 76.0% | 2373 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-05-16 | EOLS@2018-02-08 | EOLS | 0.20165 | -17.4% | -3.5133% | -62.5% |  |
| 2019-06-05 | EOLS@2018-02-08 | EOLS | 0.20126 | 16.2% | 3.2614% | 58.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.01613 | 199.7% | -3.2222% | -57.3% |  |
| 2016-03-18 | EGRX@2014-02-12 | EGRX | 0.15861 | -19.0% | -3.0080% | -53.5% |  |
| 2019-06-07 | EOLS@2018-02-08 | EOLS | 0.19342 | -13.8% | -2.6694% | -47.5% |  |
| 2020-01-22 | BPMC@2015-04-30 | BPMC | 0.20668 | -12.4% | -2.5712% | -45.7% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.04573 | 55.4% | 2.5315% | 45.0% |  |
| 2019-05-17 | EOLS@2018-02-08 | EOLS | 0.20134 | -12.5% | -2.5071% | -44.6% |  |
| 2017-05-09 | VRX@2004-01-02 | VRX | 0.10290 | 24.1% | 2.4799% | 44.1% |  |
| 2014-11-07 | SLXP@2004-01-02 | SLXP | -0.07248 | -34.0% | 2.4628% | 43.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.10

- Top 1% of name-days: 61% of the gross P&L (41% of the absolute contributions); top 10 names: -65%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.45% against -0.53%).
- Against the market: long side -0.57% a year (Sharpe -0.10), short side -0.00% (Sharpe -0.00; positive = its names lagged the market); long share 99%. Raw: long 1.00%, short -1.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -121% | 0.64% | 0.20 | 0.07 |
| mid | 13% | -0.07% | -0.02 | 0.07 |
| high | 208% | -1.10% | -0.29 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALXN@2004-01-02 | ALXN | -0.633% | 120.1% | 837 |
| PRTK@2014-10-31 | PRTK | -0.606% | 114.9% | 261 |
| GILD@2004-01-02 | GILD | -0.599% | 113.6% | 877 |
| ESPR@2013-06-26 | ESPR | 0.558% | -105.8% | 697 |
| VRX@2004-01-02 | BHC | -0.557% | 105.6% | 877 |
| ACAD@2004-05-27 | ACAD | 0.474% | -89.8% | 817 |
| APLS@2017-11-09 | APLS | 0.460% | -87.3% | 312 |
| JNJ@2004-01-02 | JNJ | 0.444% | -84.2% | 877 |
| RMTI@2004-01-02 | RMTI | 0.417% | -79.1% | 364 |
| INSM@2004-01-02 | INSM | 0.385% | -73.0% | 814 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-16 | ESPR@2013-06-26 | ESPR | -0.16057 | -20.3% | 3.2598% | -61.9% |  |
| 2020-03-12 | ESPR@2013-06-26 | ESPR | -0.15394 | -18.5% | 2.8507% | -54.1% |  |
| 2021-05-27 | APLS@2017-11-09 | APLS | 0.22189 | 10.1% | 2.2327% | -42.4% |  |
| 2018-08-27 | ALNY@2004-05-28 | ALNY | -0.13698 | 16.2% | -2.2229% | 42.2% |  |
| 2016-05-11 | RMTI@2004-01-02 | RMTI | 0.14207 | 15.4% | 2.1932% | -41.7% |  |
| 2020-03-16 | ABBVw@2012-12-10 | ABBV | 0.16181 | -13.0% | -2.1039% | 40.0% |  |
| 2016-06-28 | ICPT@2012-10-11 | ICPT | 0.14501 | 14.3% | 2.0753% | -39.4% |  |
| 2020-03-17 | ESPR@2013-06-26 | ESPR | -0.16038 | 12.8% | -2.0456% | 38.9% |  |
| 2020-04-17 | GILD@2004-01-02 | GILD | -0.19793 | 9.7% | -1.9266% | 36.6% |  |
| 2018-11-09 | CHRS@2014-11-06 | CHRS | -0.12180 | -15.7% | 1.9144% | -36.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.70 | -0.37 |

## Trials

Trials in this window, every evaluation counted: **18,174**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
