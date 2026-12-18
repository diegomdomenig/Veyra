# r2_ma16_foreign_overnight_gap__gap_ctrl

Foreign overnight gap: the move a stock's within-industry exposures to market-purged country ETF returns imply from today's overnight country-ETF moves (the foreign sessions), the part not in its own open: control: the raw gap IMPon minus the stock's residual move to 15:30 (mostly own-move reversal).

Family MA, catalogue idea MA16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.01** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.68 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.07 / 0.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 59% / 14% / 0% |
| rank IC (1 session ahead), mean | 0.0054 |
| IC information ratio, annualised | 1.41 |
| IC t-stat (Newey-West, 10 lags) | 3.25 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0054 / 3.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.83 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.83 |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -2.29 |
| annual return, net of 5 bps | -1.12% |
| daily turnover | 29.2% |
| cost-model cost a year | 11.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.13% / 0.69% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.01 | 0.81 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.69 | 0.48 |
| residual Sharpe after momentum and reversal | 0.68 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 1.07 | 0.84 |
| rank IC x 100 | 0.54 | 0.49 |
| IC t-stat | 3.25 | 2.70 |
| P&L t-stat, gross, unsmoothed | 1.83 | 1.31 |
| Sharpe, gross, best-net half-life | 0.76 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.12 |
| best-net half-life | 20 | 60 |
| style R² | 0.70 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.01 | **0.68** | -0.03 | 0.85 | 0.67 |
| unsmoothed (h0) | 0.69 | 0.41 | 0.04 | 0.28 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.38 | 0.35 | 0.06 | -0.10 | 0.07 | 0.24 | -0.29 | -0.72 | -0.03 | -0.31 | 0.13 | 0.27 | 0.13 | 0.17 | -0.01 | 0.70 | -1.98 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.08 | 0.69 | -14.83% | 16.59% | 131.7% |
| 2 | -1.78 | 0.98 | -6.69% | 10.11% | 80.2% |
| 5 | -0.83 | 1.01 | -3.23% | 6.93% | 55.0% |
| 10 | -0.43 | 0.96 | -1.66% | 5.06% | 40.2% |
| 20 | -0.30 | 0.76 | -1.12% | 3.68% | 29.2% |
| 40 | -0.30 | 0.50 | -1.12% | 2.71% | 21.5% |
| 60 | -0.34 | 0.35 | -1.27% | 2.31% | 18.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.54 | -0.13 | -0.08 | 0.10 | -0.14 | -0.19 | -0.05 | -0.04 | -0.07 | -0.20 | -0.06 | 0.10 | 0.06 | 0.10 | -0.14 | -0.06 | 0.04 | -0.01 | -0.06 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 2.70 | -1.37 | 0.59 | -9.99 | 2.80 | 0.92 |
| 2013 | 0.44 | 1.57 | -3.18 | 0.48 | -11.02 | 0.76 | -1.50 |
| 2014 | 0.68 | 0.80 | -2.28 | 1.08 | -8.23 | 0.01 | -1.66 |
| 2015 | 0.81 | 0.36 | -2.59 | 1.11 | -7.22 | -0.77 | -2.06 |
| 2016 | 1.43 | 1.94 | -0.88 | 3.24 | -4.16 | 1.95 | 0.51 |
| 2017 | 0.70 | 1.10 | -2.85 | 1.33 | -8.59 | 0.18 | -1.58 |
| 2018 | 0.13 | 1.31 | -2.18 | 0.65 | -8.09 | -0.08 | -1.72 |
| 2019 | 0.29 | 0.08 | -2.86 | -0.30 | -8.37 | 1.16 | -0.37 |
| 2020 | 0.65 | 1.84 | 1.06 | 0.53 | -2.04 | 1.30 | 0.82 |
| 2021 | 0.29 | 0.47 | -0.96 | 0.09 | -4.54 | 0.76 | -0.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.01

- Top 1% of name-days: 59% of the gross P&L (14% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 3.98% against 3.95%).
- Against the market: long side 2.39% a year (Sharpe 1.06), short side 1.56% (Sharpe 0.82; positive = its names lagged the market); long share 60%. Raw: long 10.26%, short -6.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 1.26% | 0.83 | 0.32 |
| mid | 39% | 1.54% | 1.04 | 0.34 |
| high | 29% | 1.15% | 0.68 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.045% | 1.1% | 1740 |
| BZH@2004-01-02 | BZH | 0.042% | 1.1% | 1992 |
| SGMS@2004-01-02 | SGMS | -0.040% | -1.0% | 2517 |
| CWEI@2004-01-02 |  | -0.039% | -1.0% | 1340 |
| MBI@2004-01-02 | MBI | -0.038% | -1.0% | 2517 |
| SUPN@2012-05-01 | SUPN | 0.037% | 0.9% | 1320 |
| SPPI@2004-01-02 | SPPI | 0.035% | 0.9% | 1592 |
| ITCI@2014-01-31 | ITCI | -0.035% | -0.9% | 1278 |
| OMI@2004-01-02 | OMI | 0.035% | 0.9% | 2367 |
| STRP@2013-08-01 |  | -0.035% | -0.9% | 248 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00279 | 119.6% | 0.3333% | 0.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00212 | 146.0% | 0.3098% | 0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00151 | 193.5% | -0.2921% | -0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00211 | 134.8% | -0.2839% | -0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00195 | 130.4% | 0.2544% | 0.6% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00246 | 96.0% | -0.2359% | -0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00134 | 170.8% | 0.2292% | 0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00142 | 151.2% | -0.2150% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00140 | 145.0% | 0.2023% | 0.5% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00178 | 106.0% | 0.1883% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.69

- Top 1% of name-days: -8% of the gross P&L (12% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 2.09% against 2.00%).
- Against the market: long side 1.23% a year (Sharpe 0.71), short side 0.77% (Sharpe 0.50; positive = its names lagged the market); long share 61%. Raw: long 9.11%, short -7.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 96% | 1.92% | 1.53 | 0.32 |
| mid | 15% | 0.30% | 0.22 | 0.34 |
| high | -10% | -0.21% | -0.17 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAS@2005-12-09 | BAS | -0.074% | -3.7% | 1383 |
| ASPS@2009-08-10 | ASPS | -0.064% | -3.2% | 1871 |
| GES@2004-01-02 | GES | 0.049% | 2.5% | 2517 |
| MBI@2004-01-02 | MBI | -0.048% | -2.4% | 2517 |
| AMC@2013-12-18 | AMC | -0.043% | -2.2% | 1173 |
| Z@2011-07-20 | Z | -0.043% | -2.1% | 2076 |
| PCG@2004-01-02 | PCG | -0.039% | -1.9% | 2517 |
| OCN@2004-01-02 | OCN | -0.037% | -1.8% | 1125 |
| NKTR@2004-01-02 | NKTR | 0.037% | 1.8% | 2515 |
| CHUY@2012-07-24 | CHUY | 0.035% | 1.8% | 1766 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00134 | 171.6% | -0.2304% | -1.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00169 | 134.8% | -0.2284% | -1.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00127 | 151.2% | -0.1916% | -1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00077 | 230.9% | -0.1773% | -0.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00116 | 146.0% | 0.1696% | 0.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00132 | 124.5% | 0.1638% | 0.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00149 | 108.0% | 0.1612% | 0.8% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00158 | 92.4% | -0.1465% | -0.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00154 | 95.2% | -0.1462% | -0.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00112 | 130.0% | -0.1453% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.79 | 0.25 | 0.64 |

## Trials

Trials in this window, every evaluation counted: **33,504**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
