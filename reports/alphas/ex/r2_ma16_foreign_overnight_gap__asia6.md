# r2_ma16_foreign_overnight_gap__asia6

Foreign overnight gap: the move a stock's within-industry exposures to market-purged country ETF returns imply from today's overnight country-ETF moves (the foreign sessions), the part not in its own open: one composite Asian factor (mean of EWJ, FXI, EWY, EWT, EWH and EWA, purged), OLS exposure, times its overnight shock, orthogonal to e_on.

Family MA, catalogue idea MA16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.64 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.47 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 44% / 11% / 45% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.35 |
| IC t-stat (Newey-West, 10 lags) | 1.16 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 1.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.91 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.68 |
| Sharpe, net, traded one session later | -1.19 |
| Sharpe, net of the cost model ($100M) | -3.51 |
| annual return, net of 5 bps | -1.90% |
| daily turnover | 14.3% |
| cost-model cost a year | 5.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / -0.91% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.65.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.19 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.28 | 0.02 |
| residual Sharpe after momentum and reversal | 0.64 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.15 |
| rank IC x 100 | 0.10 | 0.13 |
| IC t-stat | 1.16 | 0.95 |
| P&L t-stat, gross, unsmoothed | 0.91 | 0.06 |
| Sharpe, gross, best-net half-life | 0.10 | -0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.22 | -1.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.53 | **0.64** | -0.00 | -0.06 | 0.02 |
| unsmoothed (h0) | 0.28 | 0.35 | -0.01 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.14 | -0.06 | -0.07 | 0.06 | -0.15 | 0.08 | 0.08 | 0.06 | 0.08 | -0.04 | -0.13 | -0.03 | -0.07 | 0.01 | 0.07 | -1.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.65 | 0.28 | -12.84% | 13.01% | 103.2% |
| 2 | -4.68 | 0.53 | -8.52% | 9.16% | 72.7% |
| 5 | -3.57 | 0.16 | -6.21% | 6.23% | 49.4% |
| 10 | -2.93 | -0.08 | -4.81% | 4.43% | 35.2% |
| 20 | -2.31 | -0.09 | -3.54% | 3.16% | 25.1% |
| 40 | -1.52 | 0.11 | -2.34% | 2.26% | 17.9% |
| 60 | -1.22 | 0.10 | -1.90% | 1.80% | 14.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.23 | 0.07 | 0.04 | -0.08 | 0.01 | -0.02 | -0.01 | 0.04 | -0.00 | 0.13 | 0.06 | -0.04 | -0.03 | 0.04 | -0.05 | -0.08 | -0.03 | -0.08 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.17 | 0.93 | -2.90 | -0.88 | -10.61 | 0.62 | -1.86 |
| 2013 | -0.11 | -0.13 | -7.81 | -0.52 | -11.49 | 0.87 | -1.73 |
| 2014 | 0.00 | 0.55 | -5.44 | -0.08 | -8.95 | -0.18 | -1.76 |
| 2015 | 0.12 | 0.84 | -5.24 | 0.15 | -9.00 | 2.15 | 0.66 |
| 2016 | 0.07 | -0.10 | -4.50 | 0.57 | -5.88 | -0.48 | -1.48 |
| 2017 | 0.13 | 1.07 | -4.70 | -0.62 | -7.92 | -0.23 | -2.04 |
| 2018 | 0.15 | 0.45 | -5.90 | 0.65 | -7.60 | -0.24 | -1.33 |
| 2019 | 0.62 | 1.04 | -4.51 | 0.80 | -5.60 | -1.10 | -1.83 |
| 2020 | 0.38 | 0.35 | -4.31 | 1.62 | -5.03 | 1.20 | 0.44 |
| 2021 | -0.19 | 0.24 | -5.31 | -0.29 | -9.17 | -1.04 | -1.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.53

- Top 1% of name-days: 44% of the gross P&L (11% of the absolute contributions); top 10 names: 45%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 0.71% against 0.89%).
- Against the market: long side 1.18% a year (Sharpe 0.86), short side -0.30% (Sharpe -0.26; positive = its names lagged the market); long share 134%. Raw: long 9.05%, short -8.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 0.54% | 0.66 | 0.30 |
| mid | 41% | 0.36% | 0.33 | 0.33 |
| high | -1% | -0.01% | -0.01 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VVUS@2004-01-02 | VVUS | 0.244% | 27.3% | 628 |
| ITCI@2014-01-31 | ITCI | -0.047% | -5.2% | 1278 |
| NVAX@2004-01-02 | NVAX | -0.042% | -4.7% | 985 |
| RRR@2016-04-27 | RRR | 0.040% | 4.5% | 858 |
| GME@2004-01-02 | GME | 0.040% | 4.5% | 2285 |
| ERI@2014-09-22 | CZR | 0.038% | 4.2% | 858 |
| MTDR@2012-02-02 | MTDR | 0.034% | 3.8% | 1677 |
| BYD@2004-01-02 | BYD | 0.034% | 3.8% | 2517 |
| PENN@2004-01-02 | PENN | 0.033% | 3.7% | 2517 |
| CNS@2004-08-13 | CNS | 0.033% | 3.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.03165 | 77.5% | 2.4540% | 27.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00324 | 134.8% | 0.4372% | 4.9% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | 0.00538 | -55.0% | -0.2960% | -3.3% |  |
| 2020-09-14 | ITCI@2014-01-31 | ITCI | -0.02703 | 10.3% | -0.2786% | -3.1% |  |
| 2020-03-23 | CHEF@2011-07-28 | CHEF | -0.01116 | 21.3% | -0.2377% | -2.7% |  |
| 2019-08-02 | KPTI@2013-11-06 | KPTI | -0.03490 | -5.9% | 0.2060% | 2.3% |  |
| 2019-08-02 | AAVL@2014-07-31 | ADVM | -0.01632 | -12.6% | 0.2057% | 2.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00111 | 171.6% | 0.1909% | 2.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00186 | 99.8% | -0.1861% | -2.1% |  |
| 2021-08-30 | PTIE@2004-01-02 | SAVA | -0.02076 | -8.7% | 0.1808% | 2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.28

- Top 1% of name-days: 32% of the gross P&L (11% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.38% against 0.41%).
- Against the market: long side 0.83% a year (Sharpe 0.72), short side -0.42% (Sharpe -0.38; positive = its names lagged the market); long share 201%. Raw: long 8.71%, short -8.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 96% | 0.40% | 0.51 | 0.30 |
| mid | 49% | 0.20% | 0.28 | 0.33 |
| high | -45% | -0.19% | -0.22 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CNS@2004-08-13 | CNS | 0.030% | 7.2% | 2517 |
| HUN@2005-02-11 | HUN | 0.029% | 7.0% | 2517 |
| SINA@2004-01-02 |  | 0.027% | 6.5% | 2321 |
| INFN@2007-06-07 | INFN | -0.027% | -6.5% | 1909 |
| RARE@2014-01-31 | RARE | -0.026% | -6.4% | 1425 |
| FLEX@2004-01-02 | FLEX | 0.024% | 5.9% | 2517 |
| VPRT@2005-09-30 | CMPR | 0.024% | 5.8% | 2517 |
| CRUS@2004-01-02 | CRUS | 0.024% | 5.8% | 2517 |
| MWD@2004-01-02 | MS | -0.024% | -5.7% | 2517 |
| BWA@2004-01-02 | BWA | 0.023% | 5.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00112 | 171.6% | 0.1924% | 4.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00054 | 230.9% | 0.1245% | 3.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00064 | 193.5% | -0.1230% | -3.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00107 | 92.7% | 0.0988% | 2.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00072 | 130.4% | -0.0941% | -2.3% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00141 | -64.1% | 0.0905% | 2.2% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00138 | 65.2% | -0.0901% | -2.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00053 | 170.8% | -0.0901% | -2.2% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00145 | -61.3% | 0.0889% | 2.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00067 | 130.0% | -0.0869% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.13 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **33,378**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
