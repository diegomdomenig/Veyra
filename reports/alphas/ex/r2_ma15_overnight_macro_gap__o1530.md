# r2_ma15_overnight_macro_gap__o1530

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: IMPon orthogonal to the stock's residual move from the close to 15:30 (what it has done by the decision).

Family MA, catalogue idea MA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.10** |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.11 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.13 / 0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 13% / -8% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.11 |
| IC t-stat (Newey-West, 10 lags) | -0.36 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.07 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.90 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.90 |
| Sharpe, net, traded one session later | -0.87 |
| Sharpe, net of the cost model ($100M) | -2.22 |
| annual return, net of 5 bps | -1.84% |
| daily turnover | 14.2% |
| cost-model cost a year | 4.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.59% / -0.40% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.10 | 0.01 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.02 | 0.01 |
| residual Sharpe after momentum and reversal | -0.11 | 0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.13 | 0.00 |
| rank IC x 100 | -0.04 | -0.07 |
| IC t-stat | -0.36 | -0.48 |
| P&L t-stat, gross, unsmoothed | 0.07 | 0.04 |
| Sharpe, gross, best-net half-life | 0.10 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.90 | -0.72 |
| best-net half-life | 60 | 60 |
| style R² | 0.32 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.10 | **-0.11** | 0.22 | 0.01 | 0.24 |
| unsmoothed (h0) | 0.02 | 0.01 | 0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.22 | 0.12 | -0.01 | 0.06 | 0.02 | 0.41 | -0.03 | 0.33 | -0.00 | -0.29 | -0.33 | -0.26 | -0.26 | 0.29 | 0.32 | -1.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.85 | 0.02 | -15.99% | 15.78% | 125.2% |
| 2 | -5.36 | -0.22 | -10.76% | 10.07% | 79.9% |
| 5 | -3.51 | -0.10 | -7.19% | 6.73% | 53.4% |
| 10 | -2.52 | -0.04 | -5.06% | 4.73% | 37.6% |
| 20 | -1.82 | -0.06 | -3.63% | 3.26% | 25.9% |
| 40 | -1.22 | 0.00 | -2.45% | 2.21% | 17.6% |
| 60 | -0.90 | 0.10 | -1.84% | 1.79% | 14.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.06 | 0.01 | 0.03 | -0.02 | 0.00 | 0.19 | 0.01 | 0.12 | -0.01 | -0.05 | -0.05 | 0.07 | -0.08 | 0.06 | 0.13 | -0.10 | -0.03 | -0.11 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 0.43 | -1.46 | 1.77 | -12.92 | 0.43 | -1.46 |
| 2013 | -0.05 | 0.56 | -1.09 | 0.26 | -17.03 | 0.56 | -1.09 |
| 2014 | -0.07 | 1.38 | -0.42 | -0.30 | -16.63 | 1.38 | -0.42 |
| 2015 | -0.28 | 1.61 | 0.91 | -0.31 | -6.66 | 1.61 | 0.91 |
| 2016 | -0.08 | -1.05 | -1.74 | 0.16 | -5.87 | -1.05 | -1.74 |
| 2017 | -0.44 | -2.60 | -4.40 | -1.09 | -12.24 | -2.60 | -4.40 |
| 2018 | -0.24 | 0.27 | -1.28 | -1.82 | -12.42 | 0.27 | -1.28 |
| 2019 | 0.06 | 0.03 | -0.90 | -0.44 | -8.68 | 0.03 | -0.90 |
| 2020 | 0.49 | 1.32 | 0.91 | 1.03 | -3.75 | 1.32 | 0.91 |
| 2021 | -0.08 | -1.11 | -2.46 | 0.19 | -5.96 | -1.11 | -2.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.10

- Top 1% of name-days: 67% of the gross P&L (13% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.27% against 0.21%).
- Against the market: long side 0.59% a year (Sharpe 0.52), short side -0.40% (Sharpe -0.28; positive = its names lagged the market); long share 299%. Raw: long 8.47%, short -8.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -250% | -0.52% | -0.59 | 0.30 |
| mid | 190% | 0.39% | 0.42 | 0.33 |
| high | 160% | 0.33% | 0.29 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.059% | -28.6% | 2285 |
| TLRY@2018-07-19 | TLRY | 0.042% | 20.2% | 291 |
| REGI@2012-01-19 | REGI | -0.041% | -19.9% | 1782 |
| AR@2013-10-10 | AR | 0.037% | 18.0% | 1150 |
| CYH@2004-01-02 | CYH | 0.035% | 16.8% | 1699 |
| TROX@2012-06-18 | TROX | 0.034% | 16.5% | 1340 |
| ZAGG@2009-11-10 | ZAGG | -0.032% | -15.5% | 1003 |
| EXEL@2004-01-02 | EXEL | -0.031% | -14.9% | 1659 |
| LTRPA@2014-08-28 | LTRPA | -0.031% | -14.8% | 520 |
| TSRO@2012-06-28 |  | 0.030% | 14.7% | 1089 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-02 | ZAGG@2009-11-10 | ZAGG | -0.01875 | 20.1% | -0.3761% | -18.2% |  |
| 2018-02-06 | LTRPA@2014-08-28 | LTRPA | -0.01469 | 20.0% | -0.2938% | -14.2% |  |
| 2020-06-08 | RRC@2004-01-02 | RRC | 0.01212 | 21.9% | 0.2648% | 12.8% |  |
| 2020-11-05 | TLRY@2018-07-19 | TLRY | 0.00688 | 30.3% | 0.2088% | 10.1% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | 0.00318 | -62.9% | -0.2002% | -9.7% |  |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | 0.00524 | 37.8% | 0.1981% | 9.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00169 | 103.9% | -0.1756% | -8.5% |  |
| 2021-02-03 | CLNE@2007-05-25 | CLNE | 0.00725 | 22.5% | 0.1635% | 7.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00121 | 134.8% | -0.1627% | -7.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00142 | 108.0% | 0.1537% | 7.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.02

- Top 1% of name-days: 857% of the gross P&L (11% of the absolute contributions); top 10 names: 349%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.03% against 0.04%).
- Against the market: long side 0.72% a year (Sharpe 0.55), short side -0.68% (Sharpe -0.52; positive = its names lagged the market); long share 1744%. Raw: long 8.60%, short -8.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1134% | -0.46% | -0.53 | 0.30 |
| mid | 337% | 0.14% | 0.14 | 0.33 |
| high | 898% | 0.36% | 0.35 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CAKE@2004-01-02 | CAKE | 0.041% | 101.5% | 2517 |
| LCC@2005-09-27 | AAL | 0.037% | 91.2% | 2516 |
| SM@2004-01-02 | SM | -0.032% | -80.7% | 2307 |
| NVAX@2004-01-02 | NVAX | 0.032% | 79.7% | 985 |
| ROG@2004-01-02 | ROG | 0.032% | 79.6% | 2517 |
| CCw@2015-06-19 | CC | 0.032% | 78.7% | 1068 |
| CRS@2004-01-02 | CRS | -0.030% | -75.8% | 2517 |
| NAV@2004-01-02 |  | 0.030% | 74.9% | 2390 |
| GME@2004-01-02 | GME | -0.029% | -71.1% | 2285 |
| BBBY@2004-01-02 | BBBY | 0.029% | 71.1% | 2496 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00192 | -84.5% | 0.1623% | 40.5% | yes |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00091 | 171.6% | 0.1554% | 38.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00066 | 230.9% | -0.1517% | -37.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00097 | 134.8% | -0.1305% | -32.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00098 | 130.0% | 0.1280% | 31.9% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00121 | -86.4% | 0.1041% | 26.0% | yes |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00117 | 84.2% | 0.0987% | 24.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00067 | 146.0% | 0.0984% | 24.5% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00121 | 78.7% | -0.0953% | -23.8% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00150 | -61.3% | -0.0917% | -22.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | 0.07 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **23,298**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
