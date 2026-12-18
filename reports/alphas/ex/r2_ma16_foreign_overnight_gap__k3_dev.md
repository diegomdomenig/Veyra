# r2_ma16_foreign_overnight_gap__k3_dev

Foreign overnight gap: the move a stock's within-industry exposures to market-purged country ETF returns imply from today's overnight country-ETF moves (the foreign sessions), the part not in its own open: ``__k3`` with the EFA and EEM terms only (six-country joint exposures).

Family MA, catalogue idea MA16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.89 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.87 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 12% / 11% / 10% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 2.11 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 2.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.03 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.85 |
| Sharpe, net, traded one session later | -1.40 |
| Sharpe, net of the cost model ($100M) | -2.78 |
| annual return, net of 5 bps | -2.14% |
| daily turnover | 10.8% |
| cost-model cost a year | 3.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / -1.05% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.44 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.31 | 0.07 |
| residual Sharpe after momentum and reversal | 0.89 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.47 |
| rank IC x 100 | 0.16 | 0.13 |
| IC t-stat | 2.11 | 1.24 |
| P&L t-stat, gross, unsmoothed | 1.03 | 0.22 |
| Sharpe, gross, best-net half-life | -0.35 | -0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.42 | -1.37 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.82 | **0.89** | 0.00 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.31 | 0.34 | 0.02 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.11 | 0.03 | 0.00 | 0.01 | 0.05 | 0.24 | 0.01 | 0.13 | 0.06 | -0.11 | -0.13 | -0.08 | -0.08 | 0.19 | 0.09 | -1.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.94 | 0.31 | -8.98% | 9.16% | 72.7% |
| 2 | -3.85 | 0.82 | -5.58% | 6.48% | 51.4% |
| 5 | -2.72 | 0.66 | -4.00% | 4.70% | 37.3% |
| 10 | -2.30 | 0.16 | -3.41% | 3.39% | 26.9% |
| 20 | -1.86 | -0.12 | -2.74% | 2.31% | 18.3% |
| 40 | -1.54 | -0.26 | -2.32% | 1.67% | 13.3% |
| 60 | -1.42 | -0.35 | -2.14% | 1.36% | 10.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.21 | 0.11 | 0.01 | 0.17 | 0.14 | 0.08 | 0.09 | 0.04 | 0.01 | 0.02 | -0.10 | -0.19 | -0.07 | -0.06 | -0.15 | -0.08 | 0.01 | 0.08 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | -0.07 | -6.33 | -0.27 | -8.65 | -0.31 | -1.57 |
| 2013 | 0.15 | 0.09 | -6.60 | 0.12 | -9.62 | 0.85 | -0.39 |
| 2014 | 0.23 | -0.09 | -7.24 | 0.31 | -10.06 | -0.43 | -1.59 |
| 2015 | 0.40 | 2.02 | -2.82 | 0.88 | -5.49 | 0.46 | -0.48 |
| 2016 | 0.20 | 0.38 | -3.49 | 0.54 | -4.66 | -1.36 | -2.27 |
| 2017 | 0.52 | 1.84 | -3.52 | 2.07 | -5.05 | -0.32 | -2.23 |
| 2018 | 0.06 | 1.03 | -3.89 | 0.09 | -6.08 | -0.61 | -1.76 |
| 2019 | 0.46 | 0.53 | -5.38 | 1.78 | -6.03 | -0.85 | -2.63 |
| 2020 | -0.16 | 1.28 | -2.09 | -0.44 | -4.40 | -0.31 | -1.18 |
| 2021 | -0.23 | 0.82 | -2.61 | -0.87 | -6.15 | -0.24 | -0.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.82

- Top 1% of name-days: 12% of the gross P&L (11% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 1.20% against 1.15%).
- Against the market: long side 1.01% a year (Sharpe 0.85), short side 0.14% (Sharpe 0.12; positive = its names lagged the market); long share 88%. Raw: long 8.89%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -13% | -0.15% | -0.19 | 0.30 |
| mid | 64% | 0.74% | 0.91 | 0.33 |
| high | 49% | 0.56% | 0.67 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLF@2004-01-02 | CLF | -0.033% | -2.8% | 2223 |
| CDIS@2004-01-02 | HLX | 0.031% | 2.7% | 1968 |
| OIS@2004-01-02 | OIS | 0.030% | 2.6% | 2075 |
| OKE@2004-01-02 | OKE | 0.029% | 2.5% | 2517 |
| GTLS@2006-07-26 | GTLS | 0.029% | 2.5% | 2517 |
| SAVE@2011-05-26 | SAVE | -0.028% | -2.5% | 2097 |
| CENX@2004-01-02 | CENX | 0.028% | 2.4% | 1972 |
| CHK@2004-01-02 | CHK | 0.028% | 2.4% | 1281 |
| TDSC@2004-01-02 | DDD | -0.027% | -2.4% | 2287 |
| TROX@2012-06-18 | TROX | 0.027% | 2.3% | 1340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-05-03 | CLF@2004-01-02 | CLF | 0.01620 | -11.9% | -0.1933% | -1.7% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | 0.00310 | -49.7% | -0.1541% | -1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00090 | 171.6% | -0.1537% | -1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00086 | 170.8% | -0.1474% | -1.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00148 | 95.2% | -0.1407% | -1.2% |  |
| 2016-05-03 | CHK@2004-01-02 | CHK | -0.01148 | -12.0% | 0.1376% | 1.2% |  |
| 2018-06-05 | TXMD@2013-04-23 | TXMD | -0.01036 | 13.2% | -0.1370% | -1.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00074 | 172.2% | 0.1282% | 1.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00130 | 98.0% | -0.1277% | -1.1% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00143 | 71.5% | 0.1025% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.31

- Top 1% of name-days: -0% of the gross P&L (10% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.47% against 0.43%).
- Against the market: long side 0.72% a year (Sharpe 0.60), short side -0.29% (Sharpe -0.24; positive = its names lagged the market); long share 167%. Raw: long 8.61%, short -8.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -91% | -0.40% | -0.51 | 0.30 |
| mid | 163% | 0.70% | 0.88 | 0.32 |
| high | 29% | 0.12% | 0.15 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.038% | -8.9% | 2285 |
| CNX@2004-01-02 | CNX | 0.030% | 6.9% | 1152 |
| VVI@2004-01-02 | VVI | 0.026% | 6.1% | 2517 |
| CIR@2004-01-02 | CIR | 0.026% | 6.0% | 2454 |
| CENX@2004-01-02 | CENX | 0.024% | 5.5% | 1972 |
| DY@2004-01-02 | DY | 0.023% | 5.4% | 2517 |
| CCw@2015-06-19 | CC | 0.023% | 5.4% | 1068 |
| IMMU@2004-01-02 |  | -0.023% | -5.2% | 602 |
| SPWRA@2008-09-30 | SPWR | -0.022% | -5.2% | 2331 |
| HPQ@2004-01-02 | HPQ | -0.022% | -5.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00101 | 171.6% | -0.1738% | -4.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00108 | 134.8% | -0.1457% | -3.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00135 | 98.0% | -0.1320% | -3.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00071 | 172.2% | 0.1217% | 2.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00107 | 92.7% | -0.0991% | -2.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00080 | 121.7% | -0.0968% | -2.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00054 | 170.8% | -0.0923% | -2.1% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00077 | 108.0% | 0.0828% | 1.9% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | 0.00102 | 80.4% | 0.0822% | 1.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00055 | 145.0% | 0.0794% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.28 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **35,366**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
