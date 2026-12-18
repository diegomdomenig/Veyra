# r2_fl28_rare_item_reaction_drift__level_any

FL28 rarity level with the filing effect: u - 1 summed over non-earnings 8-Ks (every filer short, a routine filing most, a rare one hardly), u the rank of the filing's item surprisal for the firm among the prior 231 sessions' filings; held sessions t0+1 .. t0+10.

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **1.40** |
| Sharpe, gross, unsmoothed | 1.01 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 1.40 / 0.93 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 1.33 / 1.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 13% / -9% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.86 |
| IC t-stat (Newey-West, 10 lags) | 3.02 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 76% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.42 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.55 |
| Sharpe, net, traded one session later | 0.73 |
| Sharpe, net of the cost model ($100M) | 0.25 |
| annual return, net of 5 bps | 1.08% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.48% / 1.30% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.40 | 1.23 |
| best-gross half-life | 20 | 10 |
| Sharpe, gross, unsmoothed | 1.01 | 0.93 |
| residual Sharpe after momentum and reversal | 1.40 | 1.30 |
| Sharpe, gross, returns clipped at ±30% | 1.33 | 1.16 |
| rank IC x 100 | 0.20 | 0.22 |
| IC t-stat | 3.02 | 3.14 |
| P&L t-stat, gross, unsmoothed | 3.42 | 3.25 |
| Sharpe, gross, best-net half-life | 1.24 | 1.06 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.74 | 0.52 |
| best-net half-life | 60 | 40 |
| style R² | 0.31 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 1.40 | **1.40** | 0.09 | -0.02 | 0.10 |
| unsmoothed (h0) | 1.01 | 0.93 | 0.03 | 0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.06 | 0.20 | 0.10 | -0.09 | -0.09 | 0.37 | 0.06 | 0.32 | -0.02 | -0.25 | -0.27 | -0.20 | -0.37 | 0.20 | 0.31 | 1.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.34 | 1.01 | -1.44% | 2.27% | 18.0% |
| 2 | -0.75 | 1.10 | -0.82% | 1.76% | 14.0% |
| 5 | -0.26 | 1.26 | -0.29% | 1.45% | 11.5% |
| 10 | 0.19 | 1.36 | 0.23% | 1.14% | 9.1% |
| 20 | 0.55 | 1.40 | 0.72% | 0.84% | 6.7% |
| 40 | 0.72 | 1.32 | 1.01% | 0.59% | 4.7% |
| 60 | 0.74 | 1.24 | 1.08% | 0.49% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.17 | 0.14 | 0.11 | 0.05 | 0.09 | 0.05 | 0.08 | 0.10 | 0.06 | 0.08 | 0.06 | 0.10 | 0.14 | 0.17 | 0.13 | 0.14 | 0.13 | 0.12 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | 0.58 | -0.41 | -0.22 | -2.85 | 0.41 | -0.18 |
| 2013 | 0.03 | 1.98 | 0.81 | 1.62 | -1.33 | 1.21 | 0.51 |
| 2014 | 0.41 | 1.13 | 0.15 | 0.91 | -1.92 | 1.07 | 0.50 |
| 2015 | 0.44 | 2.09 | 1.15 | 1.38 | -1.13 | 1.90 | 1.35 |
| 2016 | 0.14 | 0.74 | -0.13 | 0.85 | -1.75 | 0.64 | 0.10 |
| 2017 | -0.10 | 2.57 | 1.51 | 0.63 | -2.21 | 3.00 | 2.31 |
| 2018 | 0.48 | 2.92 | 2.03 | 1.84 | -0.77 | 2.75 | 2.21 |
| 2019 | 0.09 | 1.38 | 0.44 | 1.51 | -0.96 | 0.80 | 0.24 |
| 2020 | 0.16 | 1.61 | 1.01 | 1.61 | 0.04 | 1.64 | 1.27 |
| 2021 | 0.48 | 0.11 | -0.54 | 0.04 | -1.96 | 0.05 | -0.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 1.40

- Top 1% of name-days: 36% of the gross P&L (13% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 1.33 (return a year 1.67% against 1.81%).
- Against the market: long side 0.59% a year (Sharpe 0.96), short side 1.17% (Sharpe 1.26; positive = its names lagged the market); long share 33%. Raw: long 8.47%, short -6.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 1.11% | 1.56 | 0.31 |
| mid | 42% | 0.76% | 1.00 | 0.33 |
| high | -3% | -0.06% | -0.07 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CYTK@2004-04-29 | CYTK | -0.044% | -2.5% | 1155 |
| PCYC@2004-01-02 |  | -0.044% | -2.4% | 857 |
| PATK@2004-01-02 | PATK | -0.041% | -2.3% | 1491 |
| OSTK@2004-01-02 | OSTK | 0.041% | 2.3% | 2181 |
| ABFS@2004-01-02 | ARCB | -0.041% | -2.2% | 2517 |
| APPY@2007-08-28 | RIOT | 0.039% | 2.2% | 439 |
| DW@2004-01-02 | LCII | -0.039% | -2.2% | 2517 |
| TDW@2004-01-02 | TDW | 0.034% | 1.9% | 1465 |
| MU@2004-01-02 | MU | -0.034% | -1.9% | 2517 |
| IMMU@2004-01-02 |  | -0.033% | -1.8% | 926 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00234 | 92.6% | -0.2170% | -1.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00070 | 281.1% | 0.1966% | 1.1% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00211 | 86.9% | -0.1830% | -1.0% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00183 | 81.4% | -0.1493% | -0.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00102 | 140.1% | 0.1424% | 0.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00091 | 145.0% | 0.1325% | 0.7% |  |
| 2021-01-27 | SRNE@2013-10-25 | SRNE | -0.00285 | 46.2% | -0.1314% | -0.7% |  |
| 2021-11-05 | BLUE@2013-06-19 | BLUE | -0.00271 | -47.8% | 0.1295% | 0.7% |  |
| 2014-11-07 | ZONA@2004-01-02 | RPRX | -0.00210 | 56.9% | -0.1198% | -0.7% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00152 | 77.5% | -0.1175% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.01

- Top 1% of name-days: -59% of the gross P&L (13% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 1.03% against 1.08%).
- Against the market: long side 0.36% a year (Sharpe 0.72), short side 0.69% (Sharpe 0.74; positive = its names lagged the market); long share 34%. Raw: long 8.24%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.28% | 0.43 | 0.31 |
| mid | 66% | 0.71% | 1.01 | 0.33 |
| high | 8% | 0.09% | 0.14 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLUE@2013-06-19 | BLUE | 0.046% | 4.2% | 1868 |
| PATK@2004-01-02 | PATK | -0.038% | -3.5% | 1491 |
| NAV@2004-01-02 |  | -0.037% | -3.4% | 2411 |
| MGNX@2013-10-10 | MGNX | -0.036% | -3.3% | 1742 |
| AAOI@2013-09-26 | AAOI | 0.032% | 3.0% | 1553 |
| ACTG@2004-01-02 | ACTG | 0.032% | 2.9% | 1007 |
| PBYI@2012-10-19 | PBYI | 0.032% | 2.9% | 1951 |
| AXSM@2015-11-19 | AXSM | -0.030% | -2.8% | 695 |
| FOLD@2007-05-31 | FOLD | -0.029% | -2.7% | 1783 |
| DW@2004-01-02 | LCII | -0.029% | -2.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00119 | 230.9% | -0.2745% | -2.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00120 | 130.4% | -0.1569% | -1.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00050 | 295.4% | 0.1488% | 1.4% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00174 | 81.4% | -0.1419% | -1.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00075 | 172.2% | -0.1283% | -1.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00089 | 134.8% | -0.1198% | -1.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00146 | -81.2% | 0.1189% | 1.1% | yes |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | -0.00170 | -69.4% | 0.1181% | 1.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00041 | 281.1% | 0.1142% | 1.1% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00118 | 96.0% | -0.1135% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.22 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **24,222**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
