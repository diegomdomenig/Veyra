# r2_ow38_cost_basis_overhang__inter

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; demeaned zc x z(sector-relative 21-session return).

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.48 / -0.19 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.15 / -0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 483% / 21% / -24% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.32 |
| IC t-stat (Newey-West, 10 lags) | -1.09 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0010 / -1.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.03 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 5.1% |
| cost-model cost a year | 2.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / 0.53% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.62.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.24 |
| best-gross half-life | 40 | 10 |
| Sharpe, gross, unsmoothed | 0.05 | 0.09 |
| residual Sharpe after momentum and reversal | 0.48 | 0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.15 | 0.09 |
| rank IC x 100 | -0.10 | -0.33 |
| IC t-stat | -1.09 | -4.76 |
| P&L t-stat, gross, unsmoothed | 0.14 | 0.26 |
| Sharpe, gross, best-net half-life | 0.29 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | 0.01 |
| best-net half-life | 60 | 40 |
| style R² | 0.30 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.32 | **0.48** | -0.25 | 0.03 | 0.17 |
| unsmoothed (h0) | 0.05 | -0.19 | -0.06 | 0.24 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.11 | 0.09 | -0.01 | -0.07 | 0.18 | -0.45 | -0.01 | -0.16 | -0.08 | 0.16 | 0.23 | 0.04 | 0.18 | -0.01 | 0.30 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.54 | 0.05 | -4.11% | 3.99% | 31.7% |
| 2 | -0.72 | 0.12 | -1.85% | 1.90% | 15.1% |
| 5 | -0.43 | 0.22 | -1.08% | 1.38% | 11.0% |
| 10 | -0.26 | 0.28 | -0.64% | 1.09% | 8.7% |
| 20 | -0.16 | 0.28 | -0.40% | 0.87% | 6.9% |
| 40 | -0.03 | 0.32 | -0.09% | 0.71% | 5.6% |
| 60 | -0.02 | 0.29 | -0.05% | 0.65% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.11 | -0.09 | -0.07 | -0.06 | -0.06 | -0.07 | -0.10 | -0.09 | -0.11 | -0.04 | -0.02 | 0.01 | 0.01 | 0.06 | 0.06 | 0.05 | 0.05 | 0.07 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | 0.83 | 0.39 | -0.09 | -2.57 | 0.84 | 0.47 |
| 2013 | -0.17 | -1.51 | -1.96 | -2.11 | -4.17 | -1.32 | -1.71 |
| 2014 | -0.02 | 0.41 | 0.14 | -0.92 | -2.32 | 0.60 | 0.36 |
| 2015 | 0.34 | -0.27 | -0.52 | 0.62 | -0.82 | -0.39 | -0.62 |
| 2016 | -0.52 | 0.59 | 0.24 | -0.01 | -1.81 | 0.57 | 0.26 |
| 2017 | -0.15 | 1.23 | 0.82 | -0.44 | -2.29 | 1.25 | 0.88 |
| 2018 | -0.04 | 0.61 | 0.16 | 0.75 | -1.36 | 0.18 | -0.22 |
| 2019 | -0.47 | -1.71 | -2.11 | 0.96 | -1.07 | -1.44 | -1.80 |
| 2020 | 0.02 | 2.66 | 2.29 | 1.16 | 0.08 | 2.63 | 2.28 |
| 2021 | 0.12 | 0.07 | -0.25 | -0.31 | -1.71 | -0.15 | -0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.32

- Top 1% of name-days: 483% of the gross P&L (21% of the absolute contributions); top 10 names: -24%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.39% against 0.87%).
- Against the market: long side 0.31% a year (Sharpe 0.10), short side 0.58% (Sharpe 0.25; positive = its names lagged the market); long share 35%. Raw: long 8.16%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -42% | -0.37% | -0.23 | 0.36 |
| mid | 66% | 0.58% | 0.34 | 0.34 |
| high | 76% | 0.66% | 0.51 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.265% | 30.4% | 2014 |
| ESPR@2013-06-26 | ESPR | -0.108% | -12.4% | 1762 |
| TROX@2012-06-18 | TROX | -0.107% | -12.3% | 1658 |
| WFR@2004-01-02 | SUNE | -0.098% | -11.2% | 671 |
| CWEI@2004-01-02 |  | 0.097% | 11.2% | 1340 |
| MARA@2014-07-28 | MARA | -0.091% | -10.5% | 251 |
| ACAD@2004-05-27 | ACAD | -0.088% | -10.1% | 2245 |
| AVII@2004-01-02 | SRPT | 0.080% | 9.2% | 2328 |
| MVIS@2004-01-02 | MVIS | -0.080% | -9.1% | 232 |
| AR@2013-10-10 | AR | -0.079% | -9.1% | 1459 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00677 | 281.1% | 1.9033% | 21.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00512 | 199.7% | 1.0231% | 11.8% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00648 | 110.5% | 0.7158% | 8.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00460 | 140.1% | 0.6450% | 7.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00218 | 295.4% | 0.6447% | 7.4% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00599 | 87.3% | -0.5228% | -6.0% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00686 | 61.6% | 0.4229% | 4.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00199 | 171.6% | 0.3418% | 3.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00256 | 130.4% | 0.3344% | 3.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00206 | 146.0% | 0.3009% | 3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.05

- Top 1% of name-days: 2599% of the gross P&L (20% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.07% against 0.13%).
- Against the market: long side -0.02% a year (Sharpe -0.01), short side 0.16% (Sharpe 0.07; positive = its names lagged the market); long share -17%. Raw: long 7.85%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -413% | -0.55% | -0.37 | 0.37 |
| mid | 102% | 0.14% | 0.09 | 0.34 |
| high | 411% | 0.55% | 0.47 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.136% | 101.3% | 2012 |
| ASPS@2009-08-10 | ASPS | 0.091% | 68.1% | 2223 |
| AVII@2004-01-02 | SRPT | 0.085% | 63.5% | 2326 |
| ESPR@2013-06-26 | ESPR | -0.084% | -62.9% | 1762 |
| INSM@2004-01-02 | INSM | 0.082% | 60.9% | 2053 |
| ARWR@2004-09-03 | ARWR | -0.070% | -52.3% | 1429 |
| MXWL@2004-01-02 | MXWL | -0.060% | -45.0% | 901 |
| MARA@2014-07-28 | MARA | -0.060% | -44.5% | 251 |
| OMER@2009-10-08 | OMER | -0.059% | -44.1% | 1742 |
| IMGN@2004-01-02 | IMGN | -0.057% | -42.8% | 1508 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00262 | 281.1% | 0.7366% | 55.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00264 | 170.8% | 0.4508% | 33.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00279 | 145.0% | 0.4046% | 30.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00331 | 119.6% | 0.3964% | 29.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00133 | 295.4% | -0.3939% | -29.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00208 | 171.6% | 0.3574% | 26.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00248 | 130.4% | 0.3229% | 24.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00216 | 140.1% | 0.3026% | 22.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00269 | 110.5% | 0.2972% | 22.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00147 | 199.7% | 0.2928% | 21.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.14 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **33,924**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
