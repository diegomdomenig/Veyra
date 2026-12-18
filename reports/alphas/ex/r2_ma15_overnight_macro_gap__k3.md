# r2_ma15_overnight_macro_gap__k3

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: sum of the last three sessions' IMPon (today's exposures), orthogonal to the stock's residual move from the close of t-3 to the open of t.

Family MA, catalogue idea MA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.29** |
| Sharpe, gross, unsmoothed | -0.28 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.14 / -0.27 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.29 / -0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 39% / 13% / -7% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.10 |
| IC t-stat (Newey-West, 10 lags) | -0.30 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.87 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.43 |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -1.25 |
| annual return, net of 5 bps | -0.87% |
| daily turnover | 9.5% |
| cost-model cost a year | 2.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / -0.28% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.15 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.28 | -0.24 |
| residual Sharpe after momentum and reversal | 0.14 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.17 |
| rank IC x 100 | -0.03 | -0.08 |
| IC t-stat | -0.30 | -0.56 |
| P&L t-stat, gross, unsmoothed | -0.87 | -0.79 |
| Sharpe, gross, best-net half-life | 0.29 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.36 |
| best-net half-life | 60 | 60 |
| style R² | 0.28 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.29 | **0.14** | 0.21 | -0.01 | 0.22 |
| unsmoothed (h0) | -0.28 | -0.27 | 0.05 | -0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.22 | 0.08 | -0.01 | 0.08 | -0.01 | 0.38 | 0.00 | 0.28 | 0.02 | -0.27 | -0.33 | -0.24 | -0.25 | 0.24 | 0.28 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.91 | -0.28 | -9.76% | 8.97% | 71.2% |
| 2 | -3.22 | -0.05 | -6.22% | 5.87% | 46.6% |
| 5 | -2.14 | 0.16 | -4.10% | 4.15% | 33.0% |
| 10 | -1.51 | 0.16 | -2.90% | 2.96% | 23.5% |
| 20 | -1.03 | 0.17 | -1.99% | 2.07% | 16.4% |
| 40 | -0.66 | 0.21 | -1.30% | 1.46% | 11.6% |
| 60 | -0.43 | 0.29 | -0.87% | 1.20% | 9.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | 0.08 | 0.08 | -0.04 | 0.10 | 0.14 | 0.13 | -0.06 | 0.06 | 0.01 | 0.04 | 0.00 | 0.03 | 0.11 | 0.09 | -0.05 | -0.16 | -0.13 | -0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 0.18 | -1.13 | 0.95 | -7.55 | 0.18 | -1.13 |
| 2013 | 0.36 | 0.43 | -0.67 | 1.52 | -7.64 | 0.43 | -0.67 |
| 2014 | 0.08 | 1.52 | 0.26 | 0.05 | -8.42 | 1.52 | 0.26 |
| 2015 | 0.31 | 1.60 | 1.20 | 1.05 | -2.99 | 1.60 | 1.20 |
| 2016 | -0.44 | -0.86 | -1.37 | -1.31 | -4.57 | -0.86 | -1.37 |
| 2017 | -0.23 | -3.09 | -4.47 | -0.52 | -7.40 | -3.09 | -4.47 |
| 2018 | -0.08 | 0.71 | -0.37 | -0.90 | -7.48 | 0.71 | -0.37 |
| 2019 | -0.23 | 0.36 | -0.36 | -0.90 | -5.63 | 0.36 | -0.36 |
| 2020 | -0.32 | 1.17 | 0.86 | -1.18 | -3.94 | 1.17 | 0.86 |
| 2021 | 0.05 | 0.21 | -0.88 | 0.23 | -3.96 | 0.21 | -0.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.29

- Top 1% of name-days: 39% of the gross P&L (13% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.57% against 0.58%).
- Against the market: long side 0.85% a year (Sharpe 0.73), short side -0.28% (Sharpe -0.20; positive = its names lagged the market); long share 150%. Raw: long 8.72%, short -8.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -41% | -0.24% | -0.27 | 0.31 |
| mid | 65% | 0.37% | 0.40 | 0.33 |
| high | 76% | 0.44% | 0.39 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TROX@2012-06-18 | TROX | 0.053% | 9.3% | 1340 |
| REGI@2012-01-19 | REGI | -0.037% | -6.4% | 1782 |
| NVTA@2015-02-12 | NVTA | 0.035% | 6.1% | 501 |
| ZAGG@2009-11-10 | ZAGG | -0.034% | -5.9% | 1003 |
| AR@2013-10-10 | AR | 0.034% | 5.8% | 1150 |
| LC@2014-12-11 | LC | -0.031% | -5.4% | 588 |
| TLRY@2018-07-19 | TLRY | 0.031% | 5.4% | 291 |
| ADPT@2014-06-25 | ADPT | -0.031% | -5.4% | 124 |
| OVAS@2013-04-30 | OVAS | -0.029% | -5.0% | 146 |
| RRGB@2004-01-02 | RRGB | -0.029% | -5.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-08 | CLNE@2007-05-25 | CLNE | 0.00975 | 37.8% | 0.3684% | 6.4% |  |
| 2017-11-02 | ZAGG@2009-11-10 | ZAGG | -0.01742 | 20.1% | -0.3496% | -6.1% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.00513 | -41.2% | 0.2113% | 3.7% |  |
| 2021-07-02 | ALEC@2019-02-07 | ALEC | 0.00360 | 57.1% | 0.2055% | 3.6% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00210 | 96.0% | -0.2014% | -3.5% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | 0.00232 | -73.9% | -0.1715% | -3.0% |  |
| 2021-07-13 | SLP@2004-03-17 | SLP | 0.00912 | -17.5% | -0.1601% | -2.8% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | 0.00241 | -62.9% | -0.1519% | -2.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00135 | 108.0% | 0.1459% | 2.5% |  |
| 2020-06-08 | RRC@2004-01-02 | RRC | 0.00659 | 21.9% | 0.1440% | 2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.28

- Top 1% of name-days: 31% of the gross P&L (11% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe -0.28 (return a year -0.55% against -0.54%).
- Against the market: long side 0.27% a year (Sharpe 0.21), short side -0.81% (Sharpe -0.63; positive = its names lagged the market); long share -51%. Raw: long 8.15%, short -8.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 139% | -0.75% | -0.87 | 0.31 |
| mid | -17% | 0.09% | 0.10 | 0.33 |
| high | -21% | 0.12% | 0.12 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WLL@2004-01-02 | WLL | -0.040% | 7.4% | 2077 |
| FEYE@2013-09-20 | MNDT | 0.027% | -5.1% | 1509 |
| IGT@2004-01-02 | IGT | -0.027% | 5.0% | 2517 |
| GME@2004-01-02 | GME | -0.027% | 4.9% | 2285 |
| TSRO@2012-06-28 |  | 0.027% | -4.9% | 1082 |
| MRO@2004-01-02 | MRO | -0.026% | 4.9% | 2454 |
| SLCA@2012-02-01 | SLCA | -0.025% | 4.6% | 1424 |
| DVN@2004-01-02 | DVN | -0.024% | 4.5% | 2517 |
| MOV@2004-01-02 | MOV | -0.024% | 4.5% | 2517 |
| KNL@2004-12-14 |  | -0.024% | 4.4% | 2403 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00086 | 171.6% | 0.1478% | -2.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00129 | 108.0% | 0.1392% | -2.6% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00164 | -61.3% | -0.1004% | 1.9% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00152 | 65.2% | 0.0991% | -1.8% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00114 | -86.4% | 0.0981% | -1.8% | yes |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00114 | 84.2% | -0.0963% | 1.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00074 | 130.0% | 0.0962% | -1.8% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00147 | -64.1% | -0.0943% | 1.7% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00121 | 76.2% | 0.0920% | -1.7% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00114 | 78.7% | -0.0894% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.32 | 0.13 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **23,564**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
