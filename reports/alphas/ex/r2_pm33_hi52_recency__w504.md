# r2_pm33_hi52_recency__w504

Recency of the 504-session closing high, as of t-6.

Family PM, catalogue idea PM33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.32 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.47 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -17% / 12% / 18% |
| rank IC (1 session ahead), mean | 0.0072 |
| IC information ratio, annualised | 1.42 |
| IC t-stat (Newey-West, 10 lags) | 4.47 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0073 / 4.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.48 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 0.84% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / 0.67% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.22 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.46 | 0.20 |
| residual Sharpe after momentum and reversal | 0.32 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.25 |
| rank IC x 100 | 0.72 | 0.99 |
| IC t-stat | 4.47 | 4.51 |
| P&L t-stat, gross, unsmoothed | 1.48 | 0.62 |
| Sharpe, gross, best-net half-life | 0.45 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.82 | 0.85 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.47 | **0.32** | 0.60 | 0.00 | 0.84 |
| unsmoothed (h0) | 0.46 | 0.25 | 0.59 | 0.01 | 0.83 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.09 | 0.15 | 0.03 | -0.03 | -0.02 | 0.83 | -0.04 | 0.57 | 0.12 | -0.38 | -0.38 | -0.28 | -0.33 | 0.31 | 0.82 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.11 | 0.46 | 0.31% | 0.78% | 6.2% |
| 2 | 0.21 | 0.47 | 0.62% | 0.50% | 3.9% |
| 5 | 0.25 | 0.47 | 0.74% | 0.41% | 3.2% |
| 10 | 0.27 | 0.47 | 0.80% | 0.36% | 2.8% |
| 20 | 0.26 | 0.45 | 0.78% | 0.32% | 2.6% |
| 40 | 0.26 | 0.44 | 0.78% | 0.30% | 2.4% |
| 60 | 0.28 | 0.45 | 0.84% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.72 | 0.72 | 0.72 | 0.73 | 0.73 | 0.74 | 0.74 | 0.75 | 0.75 | 0.74 | 0.74 | 0.75 | 0.75 | 0.75 | 0.76 | 0.76 | 0.76 | 0.75 | 0.75 | 0.74 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 0.15 | -0.13 | 0.07 | -0.32 | 0.29 | 0.04 |
| 2013 | 0.55 | 0.40 | 0.02 | 0.52 | -0.29 | 0.32 | 0.06 |
| 2014 | 0.47 | 0.18 | -0.18 | 0.32 | -0.28 | -0.11 | -0.37 |
| 2015 | 1.57 | 1.45 | 1.25 | 1.41 | 1.12 | 1.45 | 1.28 |
| 2016 | -0.22 | -1.01 | -1.23 | -0.99 | -1.30 | -1.39 | -1.57 |
| 2017 | 1.02 | 1.32 | 1.04 | 1.26 | 0.77 | 1.69 | 1.49 |
| 2018 | 0.91 | 0.72 | 0.50 | 0.73 | 0.39 | 0.31 | 0.14 |
| 2019 | 0.48 | -0.21 | -0.39 | -0.27 | -0.51 | -0.11 | -0.28 |
| 2020 | 0.91 | 0.63 | 0.47 | 0.67 | 0.44 | 0.89 | 0.75 |
| 2021 | 1.18 | 0.99 | 0.78 | 0.82 | 0.46 | 0.89 | 0.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.47

- Top 1% of name-days: -17% of the gross P&L (12% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 1.38% against 1.40%).
- Against the market: long side 0.91% a year (Sharpe 0.49), short side 0.49% (Sharpe 0.37; positive = its names lagged the market); long share 65%. Raw: long 8.77%, short -7.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.20% | 0.21 | 0.34 |
| mid | 55% | 0.77% | 0.56 | 0.34 |
| high | 31% | 0.44% | 0.32 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.040% | 2.8% | 695 |
| AEGR@2010-10-22 | AEGR | 0.034% | 2.4% | 817 |
| CD@2004-01-02 | CAR | 0.032% | 2.3% | 2517 |
| TREE@2008-08-21 | TREE | 0.030% | 2.1% | 1742 |
| WTW@2004-01-02 | WW | 0.029% | 2.1% | 2411 |
| IMMU@2004-01-02 |  | 0.029% | 2.1% | 926 |
| FSLR@2006-11-17 | FSLR | -0.029% | -2.0% | 2517 |
| SDRL@2010-04-15 | SDRL | 0.028% | 2.0% | 1151 |
| GME@2004-01-02 | GME | 0.028% | 2.0% | 2285 |
| STRP@2013-08-01 |  | 0.027% | 1.9% | 565 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00100 | 199.7% | 0.2004% | 1.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00124 | 140.1% | 0.1738% | 1.2% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00191 | 70.5% | 0.1345% | 1.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00116 | 97.6% | -0.1135% | -0.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00114 | 98.0% | 0.1121% | 0.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00062 | 172.2% | -0.1063% | -0.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00091 | 112.4% | -0.1024% | -0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00052 | 193.5% | -0.1012% | -0.7% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00152 | 65.2% | -0.0990% | -0.7% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00118 | 83.4% | 0.0982% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.46

- Top 1% of name-days: -20% of the gross P&L (12% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 1.31% against 1.33%).
- Against the market: long side 0.87% a year (Sharpe 0.47), short side 0.47% (Sharpe 0.35; positive = its names lagged the market); long share 65%. Raw: long 8.74%, short -7.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.17% | 0.18 | 0.34 |
| mid | 61% | 0.81% | 0.60 | 0.34 |
| high | 27% | 0.36% | 0.26 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.040% | 3.0% | 695 |
| AEGR@2010-10-22 | AEGR | 0.033% | 2.5% | 817 |
| CD@2004-01-02 | CAR | 0.032% | 2.4% | 2517 |
| IMMU@2004-01-02 |  | 0.029% | 2.2% | 926 |
| STRP@2013-08-01 |  | 0.028% | 2.1% | 565 |
| TREE@2008-08-21 | TREE | 0.028% | 2.1% | 1742 |
| FSLR@2006-11-17 | FSLR | -0.028% | -2.1% | 2517 |
| X@2004-01-02 | X | -0.027% | -2.0% | 2517 |
| FLGT@2016-09-29 | FLGT | 0.026% | 2.0% | 442 |
| WTW@2004-01-02 | WW | 0.026% | 2.0% | 2411 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00095 | 199.7% | 0.1905% | 1.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00119 | 140.1% | 0.1674% | 1.3% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00197 | 70.5% | 0.1387% | 1.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00119 | 97.6% | -0.1160% | -0.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00118 | 98.0% | 0.1160% | 0.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00064 | 172.2% | -0.1094% | -0.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00093 | 112.4% | -0.1050% | -0.8% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00118 | 87.3% | 0.1030% | 0.8% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00157 | 65.2% | -0.1020% | -0.8% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00164 | 61.9% | 0.1015% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.57 | 0.72 | 0.94 |

## Trials

Trials in this window, every evaluation counted: **27,190**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
