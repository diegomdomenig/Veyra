# r2_ma15_overnight_macro_gap__rel_f1530_small

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: ``__rel_f1530`` in half S only (the less liquid half).

Family MA, catalogue idea MA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.66 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.65 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 72% / 14% / 46% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.59 |
| IC t-stat (Newey-West, 10 lags) | 0.97 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 1.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.45 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.89 |
| annual return, net of 5 bps | 0.37% |
| daily turnover | 5.1% |
| cost-model cost a year | 2.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.44% / -0.18% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 23% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.57 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.49 | 0.57 |
| residual Sharpe after momentum and reversal | 0.66 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.58 |
| rank IC x 100 | 0.12 | 0.21 |
| IC t-stat | 0.97 | 1.34 |
| P&L t-stat, gross, unsmoothed | 1.45 | 1.69 |
| Sharpe, gross, best-net half-life | 0.69 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.00 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.69 | **0.66** | 0.08 | -0.01 | 0.04 |
| unsmoothed (h0) | 0.49 | 0.53 | -0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.09 | 0.05 | 0.02 | 0.02 | 0.06 | 0.15 | 0.02 | 0.17 | 0.01 | -0.10 | -0.19 | -0.18 | -0.17 | 0.11 | 0.08 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.30 | 0.49 | -4.90% | 5.36% | 42.5% |
| 2 | -2.34 | -0.23 | -4.41% | 3.79% | 30.1% |
| 5 | -1.07 | -0.10 | -2.22% | 1.77% | 14.0% |
| 10 | -0.52 | 0.22 | -1.07% | 1.27% | 10.1% |
| 20 | -0.08 | 0.52 | -0.16% | 0.95% | 7.5% |
| 40 | 0.15 | 0.67 | 0.28% | 0.73% | 5.8% |
| 60 | 0.20 | 0.69 | 0.37% | 0.65% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.02 | -0.20 | -0.03 | -0.01 | -0.02 | 0.07 | -0.01 | 0.03 | 0.20 | 0.06 | -0.03 | 0.08 | -0.22 | 0.14 | 0.08 | -0.14 | -0.12 | 0.09 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.44 | 1.38 | 0.64 | 0.24 | -7.01 | 1.38 | 0.64 |
| 2013 | 0.17 | 2.05 | 1.40 | -0.28 | -7.47 | 2.05 | 1.40 |
| 2014 | 0.14 | 0.88 | 0.31 | 0.83 | -7.70 | 0.88 | 0.31 |
| 2015 | 0.93 | 1.13 | 0.76 | 2.28 | -2.93 | 1.13 | 0.76 |
| 2016 | -0.07 | -0.92 | -1.25 | 0.00 | -3.33 | -0.92 | -1.25 |
| 2017 | -0.42 | 1.30 | 0.80 | -1.19 | -6.57 | 1.30 | 0.80 |
| 2018 | -0.22 | 1.13 | 0.56 | -0.32 | -7.49 | 1.13 | 0.56 |
| 2019 | 0.17 | 0.38 | -0.20 | 0.47 | -4.16 | 0.38 | -0.20 |
| 2020 | 0.33 | 1.60 | 1.21 | 1.61 | -1.18 | 1.60 | 1.21 |
| 2021 | -0.24 | -1.06 | -1.71 | -0.21 | -5.40 | -1.06 | -1.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.69

- Top 1% of name-days: 72% of the gross P&L (14% of the absolute contributions); top 10 names: 46%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 1.15% against 1.27%).
- Against the market: long side 1.44% a year (Sharpe 0.74), short side -0.18% (Sharpe -0.09; positive = its names lagged the market); long share 114%. Raw: long 9.31%, short -8.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.62% | 0.43 | 0.60 |
| mid | 47% | 0.59% | 0.50 | 0.38 |
| high | 4% | 0.05% | 0.26 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TROX@2012-06-18 | TROX | 0.094% | 7.4% | 1332 |
| SM@2004-01-02 | SM | -0.088% | -6.9% | 246 |
| WLL@2004-01-02 | WLL | 0.079% | 6.3% | 102 |
| KEM@2010-06-22 |  | 0.077% | 6.1% | 794 |
| MCRI@2004-01-02 | MCRI | 0.077% | 6.0% | 440 |
| PTIE@2004-01-02 | SAVA | 0.072% | 5.6% | 18 |
| NTLA@2016-05-06 | NTLA | 0.069% | 5.5% | 729 |
| BRKS@2004-01-02 | AZTA | 0.066% | 5.2% | 2517 |
| BAS@2005-12-09 | BAS | 0.066% | 5.2% | 1379 |
| MWA@2006-05-26 | MWA | 0.065% | 5.1% | 2306 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00899 | 76.3% | 0.6861% | 5.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00330 | 145.0% | 0.4788% | 3.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00224 | 171.6% | -0.3847% | -3.0% |  |
| 2021-05-10 | LC@2014-12-11 | LC | 0.03206 | -11.1% | -0.3559% | -2.8% |  |
| 2020-04-06 | AGYS@2004-01-02 | AGYS | -0.02148 | 15.7% | -0.3375% | -2.7% |  |
| 2020-03-09 | PTIE@2004-01-02 | SAVA | -0.01723 | -19.5% | 0.3366% | 2.7% |  |
| 2014-03-26 | EXEL@2004-01-02 | EXEL | -0.00833 | -39.4% | 0.3279% | 2.6% |  |
| 2021-11-10 | CRK@2004-01-02 | CRK | -0.03319 | -9.6% | 0.3171% | 2.5% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00310 | 95.9% | -0.2974% | -2.3% |  |
| 2020-04-06 | MCRI@2004-01-02 | MCRI | 0.01652 | 16.8% | 0.2772% | 2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.49

- Top 1% of name-days: 56% of the gross P&L (12% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 0.53% against 0.52%).
- Against the market: long side -0.06% a year (Sharpe -0.05), short side 0.58% (Sharpe 0.51; positive = its names lagged the market); long share -12%. Raw: long 1.31%, short -0.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.18% | 0.21 | 0.15 |
| mid | 66% | 0.35% | 0.67 | 0.08 |
| high | -0% | -0.00% | -0.31 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOKF@2004-01-02 | BOKF | 0.035% | 6.7% | 589 |
| CMTL@2004-01-02 | CMTL | 0.029% | 5.6% | 589 |
| UCO@2004-01-02 | AROC | 0.028% | 5.3% | 403 |
| DRQ@2004-01-02 | DRQ | 0.028% | 5.3% | 322 |
| INSP@2004-01-02 | BCOR | -0.027% | -5.3% | 589 |
| STRP@2013-08-01 | STRP | 0.027% | 5.2% | 37 |
| MIC@2004-12-16 | MIC | 0.026% | 5.1% | 269 |
| SM@2004-01-02 | SM | -0.025% | -4.8% | 9 |
| BMI@2004-01-02 | BMI | -0.025% | -4.7% | 589 |
| TCBI@2004-01-02 | TCBI | 0.024% | 4.7% | 294 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00163 | 151.2% | 0.2460% | 4.7% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00315 | -61.3% | -0.1929% | -3.7% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | 0.00251 | -62.3% | -0.1562% | -3.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00104 | 145.0% | 0.1501% | 2.9% |  |
| 2015-06-01 | IMGN@2004-01-02 | IMGN | 0.00199 | 71.9% | 0.1429% | 2.7% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00230 | 60.8% | 0.1398% | 2.7% |  |
| 2018-12-24 | MB@2015-06-19 | MB | -0.00204 | 65.0% | -0.1327% | -2.5% |  |
| 2020-08-10 | OMER@2009-10-08 | OMER | -0.00259 | 50.9% | -0.1319% | -2.5% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00152 | 83.9% | -0.1278% | -2.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00105 | 119.6% | -0.1252% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.20 | -1.63 |

## Trials

Trials in this window, every evaluation counted: **26,070**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
