# r2_ma15_overnight_macro_gap__plain

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: IMPon, not orthogonalised (benchmark).

Family MA, catalogue idea MA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.09** |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.10 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.11 / 0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 72% / 13% / 3% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.16 |
| IC t-stat (Newey-West, 10 lags) | -0.54 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.03 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.90 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.90 |
| Sharpe, net, traded one session later | -0.88 |
| Sharpe, net of the cost model ($100M) | -2.22 |
| annual return, net of 5 bps | -1.85% |
| daily turnover | 14.2% |
| cost-model cost a year | 4.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / -0.41% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.09 | -0.00 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.01 | -0.00 |
| residual Sharpe after momentum and reversal | -0.10 | 0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.11 | -0.01 |
| rank IC x 100 | -0.06 | -0.09 |
| IC t-stat | -0.54 | -0.64 |
| P&L t-stat, gross, unsmoothed | 0.03 | -0.01 |
| Sharpe, gross, best-net half-life | 0.09 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.90 | -0.72 |
| best-net half-life | 60 | 60 |
| style R² | 0.34 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.09 | **-0.10** | 0.23 | -0.01 | 0.25 |
| unsmoothed (h0) | 0.01 | 0.02 | 0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.23 | 0.12 | -0.00 | 0.06 | 0.01 | 0.43 | 0.00 | 0.33 | 0.01 | -0.29 | -0.35 | -0.27 | -0.27 | 0.29 | 0.34 | -1.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.65 | 0.01 | -15.98% | 15.75% | 125.0% |
| 2 | -5.36 | -0.29 | -10.91% | 10.08% | 80.0% |
| 5 | -3.61 | -0.19 | -7.36% | 6.73% | 53.4% |
| 10 | -2.56 | -0.10 | -5.20% | 4.74% | 37.6% |
| 20 | -1.86 | -0.11 | -3.74% | 3.27% | 25.9% |
| 40 | -1.24 | -0.01 | -2.49% | 2.21% | 17.5% |
| 60 | -0.90 | 0.09 | -1.85% | 1.79% | 14.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.06 | 0.01 | 0.02 | -0.01 | 0.02 | 0.18 | -0.00 | 0.11 | -0.01 | -0.05 | -0.04 | 0.06 | -0.07 | 0.07 | 0.13 | -0.10 | -0.03 | -0.12 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 0.30 | -1.57 | 1.73 | -12.87 | 0.30 | -1.57 |
| 2013 | -0.02 | 0.66 | -1.02 | 0.41 | -16.79 | 0.66 | -1.02 |
| 2014 | -0.08 | 1.33 | -0.45 | -0.21 | -16.62 | 1.33 | -0.45 |
| 2015 | -0.31 | 1.64 | 0.97 | -0.41 | -6.52 | 1.64 | 0.97 |
| 2016 | -0.16 | -1.05 | -1.73 | 0.02 | -5.84 | -1.05 | -1.73 |
| 2017 | -0.47 | -2.52 | -4.36 | -0.93 | -11.90 | -2.52 | -4.36 |
| 2018 | -0.27 | 0.35 | -1.23 | -1.89 | -12.30 | 0.35 | -1.23 |
| 2019 | 0.08 | -0.00 | -0.93 | -0.28 | -8.19 | -0.00 | -0.93 |
| 2020 | 0.41 | 1.11 | 0.71 | 0.74 | -3.85 | 1.11 | 0.71 |
| 2021 | -0.04 | -1.00 | -2.40 | 0.46 | -5.62 | -1.00 | -2.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.09

- Top 1% of name-days: 72% of the gross P&L (13% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.23% against 0.19%).
- Against the market: long side 0.60% a year (Sharpe 0.52), short side -0.41% (Sharpe -0.29; positive = its names lagged the market); long share 320%. Raw: long 8.47%, short -8.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -264% | -0.51% | -0.58 | 0.31 |
| mid | 195% | 0.37% | 0.40 | 0.33 |
| high | 169% | 0.32% | 0.29 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGI@2012-01-19 | REGI | -0.040% | -20.9% | 1782 |
| AR@2013-10-10 | AR | 0.036% | 18.9% | 1150 |
| TLRY@2018-07-19 | TLRY | 0.036% | 18.7% | 291 |
| ZAGG@2009-11-10 | ZAGG | -0.035% | -18.0% | 1003 |
| TSRO@2012-06-28 |  | 0.033% | 17.2% | 1089 |
| TROX@2012-06-18 | TROX | 0.033% | 17.0% | 1340 |
| EXEL@2004-01-02 | EXEL | -0.029% | -14.9% | 1659 |
| GME@2004-01-02 | GME | -0.028% | -14.6% | 2285 |
| HA@2004-01-02 | HA | 0.028% | 14.4% | 2370 |
| CPS@2013-10-17 | CPS | -0.027% | -14.3% | 1110 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-02 | ZAGG@2009-11-10 | ZAGG | -0.01874 | 20.1% | -0.3761% | -19.6% |  |
| 2020-06-08 | RRC@2004-01-02 | RRC | 0.01177 | 21.9% | 0.2571% | 13.4% |  |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | 0.00529 | 37.8% | 0.1998% | 10.4% |  |
| 2018-02-06 | LTRPA@2014-08-28 | LTRPA | -0.00991 | 20.0% | -0.1983% | -10.3% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | 0.00283 | -62.9% | -0.1782% | -9.3% |  |
| 2020-11-05 | TLRY@2018-07-19 | TLRY | 0.00576 | 30.3% | 0.1747% | 9.1% |  |
| 2021-02-03 | CLNE@2007-05-25 | CLNE | 0.00724 | 22.5% | 0.1632% | 8.5% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | 0.00212 | -73.9% | -0.1567% | -8.2% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00138 | 108.0% | 0.1489% | 7.8% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00172 | -84.5% | -0.1453% | -7.6% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.01

- Top 1% of name-days: 2519% of the gross P&L (11% of the absolute contributions); top 10 names: 1144%.
- Returns clipped at ±30%: gross Sharpe 0.00 (return a year 0.01% against 0.02%).
- Against the market: long side 0.67% a year (Sharpe 0.50), short side -0.65% (Sharpe -0.49; positive = its names lagged the market); long share 3448%. Raw: long 8.54%, short -8.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2646% | -0.44% | -0.51 | 0.30 |
| mid | 451% | 0.08% | 0.08 | 0.33 |
| high | 2295% | 0.38% | 0.37 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CAKE@2004-01-02 | CAKE | 0.040% | 237.5% | 2517 |
| LCC@2005-09-27 | AAL | 0.038% | 227.7% | 2516 |
| NVAX@2004-01-02 | NVAX | 0.034% | 200.0% | 985 |
| SM@2004-01-02 | SM | -0.033% | -199.8% | 2307 |
| CCw@2015-06-19 | CC | 0.031% | 184.3% | 1068 |
| CRS@2004-01-02 | CRS | -0.030% | -179.4% | 2517 |
| ROG@2004-01-02 | ROG | 0.030% | 178.1% | 2517 |
| GT@2004-01-02 | GT | 0.028% | 165.3% | 2517 |
| BBBY@2004-01-02 | BBBY | 0.028% | 165.2% | 2496 |
| FD@2004-01-02 | M | 0.028% | 165.2% | 2496 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00092 | 171.6% | 0.1587% | 94.8% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00185 | -84.5% | 0.1563% | 93.4% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00064 | 230.9% | -0.1486% | -88.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00089 | 130.0% | 0.1154% | 69.0% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00117 | -86.4% | 0.1009% | 60.3% | yes |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00092 | 108.0% | -0.0996% | -59.5% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00147 | 65.2% | 0.0958% | 57.2% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00153 | -61.3% | -0.0938% | -56.0% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00111 | 84.2% | 0.0937% | 56.0% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00119 | 78.7% | -0.0936% | -55.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | 0.04 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **23,354**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
