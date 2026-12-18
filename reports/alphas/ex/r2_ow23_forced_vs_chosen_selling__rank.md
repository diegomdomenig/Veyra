# r2_ow23_forced_vs_chosen_selling__rank

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); rank transform.

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.07** |
| Sharpe, gross, unsmoothed | -0.12 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.19 / -0.20 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.01 / -0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 401% / 12% / -68% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.21 |
| IC t-stat (Newey-West, 10 lags) | -0.65 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.41 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.66 |
| Sharpe, net, traded one session later | -0.62 |
| Sharpe, net of the cost model ($100M) | -1.01 |
| annual return, net of 5 bps | -0.82% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.15% / -0.08% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.70.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.07 | 0.11 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.12 | 0.02 |
| residual Sharpe after momentum and reversal | -0.19 | -0.03 |
| Sharpe, gross, returns clipped at ±30% | -0.01 | 0.12 |
| rank IC x 100 | -0.04 | -0.13 |
| IC t-stat | -0.65 | -1.76 |
| P&L t-stat, gross, unsmoothed | -0.41 | 0.06 |
| Sharpe, gross, best-net half-life | -0.17 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 | -0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.07 | **-0.19** | 0.04 | 0.02 | 0.03 |
| unsmoothed (h0) | -0.12 | -0.20 | 0.04 | 0.00 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.05 | -0.04 | 0.08 | -0.10 | 0.22 | 0.13 | -0.12 | 0.03 | 0.08 | -0.05 | 0.06 | 0.09 | 0.19 | 0.03 | 0.16 | -1.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.01 | -0.12 | -1.19% | 0.80% | 6.3% |
| 2 | -0.86 | -0.14 | -1.01% | 0.60% | 4.7% |
| 5 | -0.75 | -0.10 | -0.88% | 0.52% | 4.1% |
| 10 | -0.66 | -0.07 | -0.79% | 0.46% | 3.7% |
| 20 | -0.62 | -0.09 | -0.77% | 0.41% | 3.2% |
| 40 | -0.61 | -0.14 | -0.80% | 0.36% | 2.9% |
| 60 | -0.60 | -0.17 | -0.82% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.03 | -0.04 | -0.04 | -0.03 | -0.04 | -0.03 | -0.03 | -0.01 | 0.01 | 0.02 | 0.01 | 0.02 | 0.02 | 0.03 | 0.02 | 0.01 | -0.00 | 0.01 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | -0.62 | -1.31 | -0.71 | -1.75 | -0.86 | -1.35 |
| 2013 | 0.09 | 1.14 | 0.35 | 1.87 | 0.60 | 0.61 | 0.02 |
| 2014 | -0.04 | 0.51 | -0.19 | 0.46 | -0.57 | -0.58 | -1.06 |
| 2015 | 0.05 | 0.38 | -0.29 | 0.12 | -0.85 | -0.58 | -1.06 |
| 2016 | -0.29 | -1.78 | -2.37 | -1.64 | -2.54 | -1.22 | -1.67 |
| 2017 | 0.20 | 0.06 | -0.53 | -0.13 | -1.04 | 0.69 | 0.24 |
| 2018 | -0.24 | -0.58 | -1.31 | -0.11 | -1.22 | -0.60 | -1.14 |
| 2019 | 0.11 | 0.61 | 0.01 | 0.59 | -0.28 | 0.60 | 0.14 |
| 2020 | -0.08 | 0.12 | -0.31 | -0.61 | -1.23 | -0.02 | -0.33 |
| 2021 | -0.04 | -0.25 | -0.80 | -0.22 | -1.02 | 0.12 | -0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.07

- Top 1% of name-days: 401% of the gross P&L (12% of the absolute contributions); top 10 names: -68%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.01% against -0.08%).
- Against the market: long side -0.12% a year (Sharpe -0.15), short side 0.04% (Sharpe 0.05; positive = its names lagged the market); long share 143%. Raw: long 7.74%, short -7.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 570% | -0.46% | -0.46 | 0.32 |
| mid | -525% | 0.42% | 0.45 | 0.35 |
| high | 55% | -0.04% | -0.07 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ATI@2004-01-02 | ATI | -0.036% | 44.3% | 2517 |
| ZGNX@2010-11-23 | ZGNX | 0.034% | -42.4% | 1574 |
| X@2004-01-02 | X | 0.031% | -38.5% | 2517 |
| OSTK@2004-01-02 | OSTK | 0.029% | -36.3% | 2181 |
| TROX@2012-06-18 | TROX | -0.029% | 35.7% | 1658 |
| CCXI@2012-02-08 | CCXI | -0.027% | 33.9% | 483 |
| LCC@2005-09-27 | AAL | 0.026% | -32.6% | 2516 |
| SLCA@2012-02-01 | SLCA | 0.026% | -32.5% | 1740 |
| PLAY@2014-10-10 | PLAY | -0.025% | 31.3% | 1574 |
| PLCE@2004-01-02 | PLCE | 0.025% | -31.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00103 | 281.1% | -0.2909% | 36.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00103 | 172.2% | 0.1779% | -22.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00085 | 193.5% | 0.1646% | -20.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00107 | 119.6% | -0.1279% | 15.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00071 | 171.6% | -0.1212% | 15.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00088 | 130.4% | -0.1147% | 14.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00079 | 134.8% | -0.1069% | 13.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00078 | 130.0% | -0.1020% | 12.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00100 | 99.8% | 0.1000% | -12.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00103 | 96.0% | -0.0993% | 12.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.12

- Top 1% of name-days: 151% of the gross P&L (12% of the absolute contributions); top 10 names: -86%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.09% against -0.15%).
- Against the market: long side -0.20% a year (Sharpe -0.25), short side 0.05% (Sharpe 0.07; positive = its names lagged the market); long share 132%. Raw: long 7.66%, short -7.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 262% | -0.38% | -0.41 | 0.32 |
| mid | -251% | 0.37% | 0.43 | 0.35 |
| high | 89% | -0.13% | -0.21 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | 0.045% | -30.6% | 2181 |
| ZGNX@2010-11-23 | ZGNX | 0.029% | -19.8% | 1574 |
| X@2004-01-02 | X | 0.028% | -19.1% | 2517 |
| ATRA@2014-10-16 | ATRA | 0.027% | -18.7% | 1574 |
| CCXI@2012-02-08 | CCXI | -0.027% | 18.5% | 483 |
| ATI@2004-01-02 | ATI | -0.025% | 17.4% | 2517 |
| CROX@2006-02-08 | CROX | 0.025% | -17.2% | 2517 |
| REGI@2012-01-19 | REGI | 0.024% | -16.5% | 2098 |
| VSTO@2015-02-10 | VSTO | 0.024% | -16.4% | 1491 |
| PLAY@2014-10-10 | PLAY | -0.024% | 16.4% | 1574 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00097 | 281.1% | -0.2736% | 18.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00097 | 171.6% | -0.1664% | 11.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00095 | 172.2% | 0.1628% | -11.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00081 | 193.5% | 0.1562% | -10.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00084 | 130.4% | -0.1095% | 7.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00088 | 121.7% | 0.1067% | -7.3% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00097 | 106.0% | 0.1024% | -7.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00102 | 99.8% | 0.1017% | -7.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00103 | 96.0% | -0.0984% | 6.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00082 | 119.6% | -0.0980% | 6.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | -0.07 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **24,978**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
