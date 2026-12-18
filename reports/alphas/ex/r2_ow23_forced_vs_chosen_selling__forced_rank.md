# r2_ow23_forced_vs_chosen_selling__forced_rank

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); forced leg alone, rank transform.

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.06** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.08 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.13 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -311% / 12% / -76% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.30 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 5% |
| event IC (scored names only), mean / t-stat | -0.0011 / -1.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.19 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.66 |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -0.81 |
| annual return, net of 5 bps | -0.71% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.19% / 0.10% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.06 | 0.15 |
| best-gross half-life | 0 | 10 |
| Sharpe, gross, unsmoothed | 0.06 | 0.12 |
| residual Sharpe after momentum and reversal | -0.08 | -0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.13 | 0.18 |
| rank IC x 100 | 0.02 | -0.01 |
| IC t-stat | 0.30 | -0.12 |
| P&L t-stat, gross, unsmoothed | 0.19 | 0.39 |
| Sharpe, gross, best-net half-life | -0.07 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.15 |
| best-net half-life | 40 | 60 |
| style R² | 0.37 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.06 | **-0.08** | 0.02 | 0.05 | 0.02 |
| unsmoothed (h0) | 0.06 | -0.08 | 0.02 | 0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.12 | -0.04 | 0.17 | -0.16 | 0.46 | 0.02 | -0.25 | 0.06 | 0.01 | -0.13 | 0.08 | 0.09 | 0.21 | 0.10 | 0.37 | -1.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.66 | 0.06 | -0.93% | 0.76% | 6.0% |
| 2 | -0.52 | 0.06 | -0.74% | 0.57% | 4.5% |
| 5 | -0.48 | 0.04 | -0.68% | 0.49% | 3.9% |
| 10 | -0.45 | 0.02 | -0.66% | 0.44% | 3.5% |
| 20 | -0.43 | -0.01 | -0.67% | 0.39% | 3.1% |
| 40 | -0.43 | -0.07 | -0.71% | 0.35% | 2.8% |
| 60 | -0.43 | -0.10 | -0.75% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 | -0.01 | -0.02 | -0.02 | 0.00 | 0.00 | 0.01 | 0.00 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.03 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | 0.02 | -0.70 | 0.02 | -0.70 | 0.11 | -0.24 |
| 2013 | 0.23 | 1.58 | 0.64 | 1.58 | 0.64 | 1.68 | 1.19 |
| 2014 | 0.12 | -0.01 | -0.80 | -0.01 | -0.80 | -0.46 | -0.86 |
| 2015 | -0.13 | -0.99 | -1.87 | -0.99 | -1.87 | -1.36 | -1.85 |
| 2016 | -0.34 | -1.07 | -1.76 | -1.07 | -1.76 | -0.90 | -1.28 |
| 2017 | 0.34 | 0.84 | 0.09 | 0.84 | 0.09 | 0.81 | 0.41 |
| 2018 | -0.31 | -1.44 | -2.34 | -1.44 | -2.34 | -1.58 | -2.05 |
| 2019 | -0.05 | 0.28 | -0.56 | 0.28 | -0.56 | 0.02 | -0.43 |
| 2020 | 0.25 | 0.42 | -0.07 | 0.42 | -0.07 | 0.38 | 0.15 |
| 2021 | 0.18 | 0.72 | -0.01 | 0.72 | -0.01 | 0.13 | -0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.06

- Top 1% of name-days: -311% of the gross P&L (12% of the absolute contributions); top 10 names: -76%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.18% against 0.08%).
- Against the market: long side -0.02% a year (Sharpe -0.02), short side 0.12% (Sharpe 0.13; positive = its names lagged the market); long share -15%. Raw: long 7.84%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1164% | -0.97% | -0.55 | 0.39 |
| mid | 854% | 0.71% | 0.63 | 0.34 |
| high | 410% | 0.34% | 0.36 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | -0.033% | -39.6% | 336 |
| ICPT@2012-10-11 | ICPT | -0.033% | -39.3% | 2014 |
| VSTO@2015-02-10 | VSTO | 0.031% | 37.6% | 1491 |
| QDEL@2004-01-02 | QDEL | -0.030% | -35.6% | 2517 |
| STMP@2004-01-02 |  | 0.028% | 34.1% | 2475 |
| ARWR@2004-09-03 | ARWR | -0.028% | -33.4% | 1429 |
| ZGNX@2010-11-23 | ZGNX | 0.028% | 33.0% | 1574 |
| APPN@2017-05-25 | APPN | -0.028% | -33.0% | 861 |
| AERI@2013-10-25 | AERI | -0.027% | -32.2% | 1723 |
| EROS@2013-11-13 | EROS | 0.027% | 32.0% | 963 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00107 | 281.1% | -0.3020% | -36.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00090 | 199.7% | -0.1795% | -21.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00091 | 193.5% | 0.1757% | 21.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00100 | 172.2% | 0.1718% | 20.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00135 | 109.7% | -0.1486% | -17.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00086 | 151.2% | -0.1305% | -15.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00075 | 171.6% | -0.1279% | -15.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00072 | 168.1% | -0.1208% | -14.5% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00126 | 92.4% | -0.1165% | -14.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00122 | 95.2% | -0.1158% | -13.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | -0.06 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **25,034**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
