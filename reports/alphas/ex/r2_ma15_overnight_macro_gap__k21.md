# r2_ma15_overnight_macro_gap__k21

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: sum of the last 21 sessions' IMPon, orthogonal to the own residual move over the same span.

Family MA, catalogue idea MA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.21** |
| Sharpe, gross, unsmoothed | -0.12 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.01 / -0.12 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.26 / -0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 12% / 7% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.07 |
| IC t-stat (Newey-West, 10 lags) | -0.21 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.38 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -0.34% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / -0.29% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | 0.17 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.12 | -0.07 |
| residual Sharpe after momentum and reversal | 0.01 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.26 | 0.21 |
| rank IC x 100 | -0.02 | 0.01 |
| IC t-stat | -0.21 | 0.05 |
| P&L t-stat, gross, unsmoothed | -0.38 | -0.23 |
| Sharpe, gross, best-net half-life | 0.21 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | -0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.29 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.21 | **0.01** | 0.22 | 0.01 | 0.24 |
| unsmoothed (h0) | -0.12 | -0.12 | 0.10 | -0.06 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.22 | 0.09 | -0.01 | 0.07 | 0.01 | 0.40 | -0.02 | 0.29 | 0.01 | -0.27 | -0.32 | -0.24 | -0.25 | 0.26 | 0.29 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.01 | -0.12 | -4.07% | 3.57% | 28.4% |
| 2 | -1.12 | -0.08 | -2.22% | 1.82% | 14.4% |
| 5 | -0.76 | 0.04 | -1.49% | 1.32% | 10.5% |
| 10 | -0.54 | 0.12 | -1.07% | 1.04% | 8.3% |
| 20 | -0.37 | 0.16 | -0.74% | 0.80% | 6.4% |
| 40 | -0.23 | 0.20 | -0.46% | 0.60% | 4.8% |
| 60 | -0.17 | 0.21 | -0.34% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.00 | 0.03 | 0.04 | 0.01 | 0.00 | 0.02 | 0.04 | 0.02 | 0.04 | 0.07 | 0.10 | 0.12 | 0.06 | 0.10 | 0.11 | 0.04 | 0.07 | 0.10 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | 0.39 | -0.30 | -0.55 | -4.03 | 0.39 | -0.30 |
| 2013 | -0.09 | 0.74 | 0.09 | -0.41 | -4.10 | 0.74 | 0.09 |
| 2014 | 0.40 | 1.51 | 0.80 | 0.93 | -2.29 | 1.51 | 0.80 |
| 2015 | 0.35 | 1.12 | 0.84 | 0.27 | -1.12 | 1.12 | 0.84 |
| 2016 | -0.52 | -0.71 | -0.97 | -0.85 | -2.49 | -0.71 | -0.97 |
| 2017 | -0.77 | -2.96 | -3.60 | -2.78 | -5.81 | -2.96 | -3.60 |
| 2018 | 0.30 | 0.44 | -0.14 | 1.31 | -1.48 | 0.44 | -0.14 |
| 2019 | -0.62 | 0.48 | 0.11 | -1.80 | -4.00 | 0.48 | 0.11 |
| 2020 | 0.49 | 1.21 | 1.01 | 0.59 | -0.37 | 1.21 | 1.01 |
| 2021 | 0.35 | -0.35 | -0.83 | 1.10 | -0.67 | -0.35 | -0.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.21

- Top 1% of name-days: 52% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.53% against 0.43%).
- Against the market: long side 0.71% a year (Sharpe 0.62), short side -0.29% (Sharpe -0.21; positive = its names lagged the market); long share 170%. Raw: long 8.58%, short -8.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -41% | -0.18% | -0.21 | 0.31 |
| mid | 71% | 0.30% | 0.33 | 0.33 |
| high | 71% | 0.30% | 0.27 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVTA@2015-02-12 | NVTA | 0.042% | 10.0% | 501 |
| LPI@2011-12-15 | LPI | 0.038% | 9.0% | 1281 |
| TROX@2012-06-18 | TROX | 0.038% | 8.9% | 1340 |
| STRP@2013-08-01 |  | -0.037% | -8.7% | 248 |
| MSTR@2004-01-02 | MSTR | 0.037% | 8.6% | 2517 |
| AR@2013-10-10 | AR | 0.037% | 8.6% | 1150 |
| NVAX@2004-01-02 | NVAX | -0.032% | -7.5% | 985 |
| TUP@2004-01-02 | TUP | -0.032% | -7.4% | 2368 |
| GERN@2004-01-02 | GERN | -0.030% | -7.2% | 81 |
| CTRN@2005-05-18 | CTRN | -0.029% | -6.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-09-27 | GERN@2004-01-02 | GERN | 0.00359 | -62.9% | -0.2257% | -5.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00149 | 151.2% | -0.2257% | -5.3% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | 0.00299 | -73.9% | -0.2212% | -5.2% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.00240 | 71.6% | 0.1717% | 4.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00170 | 96.0% | -0.1629% | -3.8% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00193 | -84.5% | -0.1628% | -3.8% | yes |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | 0.00417 | 37.8% | 0.1577% | 3.7% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.00312 | 47.8% | -0.1493% | -3.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00138 | 108.0% | 0.1488% | 3.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00134 | 103.9% | -0.1395% | -3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.12

- Top 1% of name-days: 89% of the gross P&L (11% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe -0.12 (return a year -0.23% against -0.24%).
- Against the market: long side 0.40% a year (Sharpe 0.32), short side -0.64% (Sharpe -0.48; positive = its names lagged the market); long share -163%. Raw: long 8.28%, short -8.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 179% | -0.44% | -0.52 | 0.31 |
| mid | -65% | 0.16% | 0.17 | 0.33 |
| high | -14% | 0.03% | 0.03 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | -0.044% | 17.9% | 2307 |
| OMER@2009-10-08 | OMER | 0.033% | -13.7% | 1425 |
| DXPE@2004-01-02 | DXPE | -0.030% | 12.4% | 2161 |
| REGI@2012-01-19 | REGI | -0.030% | 12.3% | 1782 |
| PBF@2012-12-13 | PBF | 0.030% | -12.2% | 1658 |
| MTDR@2012-02-02 | MTDR | -0.029% | 11.7% | 1677 |
| PTCT@2013-06-20 | PTCT | 0.028% | -11.6% | 1488 |
| ATI@2004-01-02 | ATI | 0.028% | -11.4% | 2517 |
| UAUA@2006-02-02 | UAL | 0.028% | -11.3% | 2517 |
| APPN@2017-05-25 | APPN | 0.027% | -11.3% | 543 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00127 | 112.2% | -0.1425% | 5.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00119 | 108.0% | 0.1290% | -5.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00072 | 171.6% | 0.1238% | -5.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00072 | 170.8% | -0.1230% | 5.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00092 | 130.0% | -0.1202% | 4.9% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00180 | -61.3% | -0.1105% | 4.5% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00128 | -86.4% | 0.1101% | -4.5% | yes |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00081 | 134.8% | -0.1089% | 4.5% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00156 | -64.1% | -0.1002% | 4.1% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00112 | 84.2% | -0.0946% | 3.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | -0.08 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **24,796**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
