# r2_fc82_early_reporter_nowcast__ctrl_rx_pmom126

Control: rx_fund_pmom126_k25 (fundamental kNN peers' 126-session residual return) delayed one session.

Family FU-C, catalogue idea FC82; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.31 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.29 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -24% / 13% / 15% |
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 1.04 |
| IC t-stat (Newey-West, 10 lags) | 3.31 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0045 / 3.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.01 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.20 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / 0.04% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.03 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.31 | 0.03 |
| residual Sharpe after momentum and reversal | 0.31 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.05 |
| rank IC x 100 | 0.45 | 0.66 |
| IC t-stat | 3.31 | 3.10 |
| P&L t-stat, gross, unsmoothed | 1.01 | 0.08 |
| Sharpe, gross, best-net half-life | 0.26 | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | -0.14 |
| best-net half-life | 10 | 10 |
| style R² | 0.56 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.31 | **0.31** | 0.45 | -0.17 | 0.47 |
| unsmoothed (h0) | 0.31 | 0.31 | 0.45 | -0.17 | 0.47 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.20 | 0.15 | 0.08 | -0.08 | 0.06 | 0.65 | 0.09 | 0.30 | 0.20 | -0.33 | -0.41 | -0.30 | -0.27 | 0.27 | 0.56 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | 0.31 | -0.98% | 1.70% | 13.5% |
| 2 | -0.05 | 0.30 | -0.15% | 0.82% | 6.5% |
| 5 | 0.01 | 0.28 | 0.04% | 0.59% | 4.7% |
| 10 | 0.03 | 0.26 | 0.08% | 0.48% | 3.8% |
| 20 | 0.02 | 0.23 | 0.06% | 0.40% | 3.2% |
| 40 | 0.02 | 0.22 | 0.07% | 0.35% | 2.8% |
| 60 | 0.02 | 0.21 | 0.08% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.46 | 0.45 | 0.44 | 0.43 | 0.43 | 0.45 | 0.46 | 0.46 | 0.44 | 0.44 | 0.45 | 0.44 | 0.42 | 0.39 | 0.36 | 0.37 | 0.36 | 0.40 | 0.42 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | -0.28 | -1.62 | -0.28 | -1.62 | -0.21 | -0.68 |
| 2013 | 0.23 | -0.14 | -1.49 | -0.14 | -1.49 | 0.22 | -0.28 |
| 2014 | 0.31 | 1.22 | 0.16 | 1.22 | 0.16 | 0.07 | -0.32 |
| 2015 | 0.89 | 0.31 | -0.26 | 0.31 | -0.26 | 0.54 | 0.34 |
| 2016 | -0.03 | 0.03 | -0.95 | 0.03 | -0.95 | -0.88 | -1.26 |
| 2017 | 0.41 | -0.33 | -1.09 | -0.33 | -1.09 | -0.39 | -0.69 |
| 2018 | 1.30 | 2.21 | 1.47 | 2.21 | 1.47 | 2.08 | 1.82 |
| 2019 | 0.25 | -0.21 | -1.05 | -0.21 | -1.05 | -0.06 | -0.35 |
| 2020 | 0.69 | 0.41 | 0.12 | 0.41 | 0.12 | 0.36 | 0.24 |
| 2021 | 0.13 | -0.05 | -0.83 | -0.05 | -0.83 | 0.33 | 0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.31

- Top 1% of name-days: -24% of the gross P&L (13% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.88% against 0.97%).
- Against the market: long side 0.55% a year (Sharpe 0.27), short side 0.41% (Sharpe 0.27; positive = its names lagged the market); long share 57%. Raw: long 8.42%, short -7.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -17% | -0.17% | -0.11 | 0.33 |
| mid | 45% | 0.44% | 0.30 | 0.34 |
| high | 72% | 0.70% | 0.57 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 |  | 0.051% | 5.2% | 905 |
| AMHC@2004-01-02 | TVTY | -0.041% | -4.2% | 2458 |
| AXSM@2015-11-19 | AXSM | 0.037% | 3.9% | 694 |
| KMRT@2004-01-02 | SHLD | -0.035% | -3.6% | 1490 |
| ROKU@2017-09-28 | ROKU | 0.035% | 3.6% | 799 |
| BLNK@2018-02-14 | BLNK | 0.034% | 3.5% | 316 |
| W@2014-10-02 | W | 0.034% | 3.5% | 1555 |
| NKTR@2004-01-02 | NKTR | -0.033% | -3.4% | 2458 |
| ENPH@2012-03-30 | ENPH | 0.033% | 3.4% | 931 |
| GME@2004-01-02 | GME | 0.032% | 3.3% | 2245 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00169 | 193.5% | 0.3273% | 3.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00097 | 230.9% | 0.2250% | 2.3% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00230 | 83.9% | 0.1933% | 2.0% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00174 | 103.9% | 0.1810% | 1.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00057 | 295.4% | -0.1693% | -1.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00134 | 119.6% | 0.1600% | 1.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00107 | 145.0% | 0.1557% | 1.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00133 | 112.4% | -0.1497% | -1.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00150 | 98.0% | 0.1473% | 1.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00117 | 120.1% | -0.1399% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.45 | 0.32 | 0.62 |

## Trials

Trials in this window, every evaluation counted: **90,631**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
