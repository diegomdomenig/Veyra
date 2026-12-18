# r2_ma15_overnight_macro_gap__comm

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: the OIL and GLD terms only (exposures the stock's investors watch), orthogonal to e_on.

Family MA, catalogue idea MA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.30** |
| Sharpe, gross, unsmoothed | -0.45 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.53 / -0.50 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.28 / -0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 65% / 12% / 35% |
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.52 |
| IC t-stat (Newey-West, 10 lags) | -1.65 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0017 / -1.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.54 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.43 |
| Sharpe, net, traded one session later | -1.37 |
| Sharpe, net of the cost model ($100M) | -2.97 |
| annual return, net of 5 bps | -2.63% |
| daily turnover | 14.5% |
| cost-model cost a year | 4.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.19% / -0.77% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.30 | -0.29 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.45 | -0.41 |
| residual Sharpe after momentum and reversal | -0.53 | -0.34 |
| Sharpe, gross, returns clipped at ±30% | -0.28 | -0.28 |
| rank IC x 100 | -0.17 | -0.17 |
| IC t-stat | -1.65 | -1.29 |
| P&L t-stat, gross, unsmoothed | -1.54 | -1.36 |
| Sharpe, gross, best-net half-life | -0.30 | -0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.43 | -1.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.28 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.30 | **-0.53** | 0.16 | 0.02 | 0.17 |
| unsmoothed (h0) | -0.45 | -0.50 | 0.06 | -0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.18 | 0.16 | -0.06 | 0.05 | 0.07 | 0.39 | -0.01 | 0.32 | -0.08 | -0.23 | -0.31 | -0.19 | -0.21 | 0.25 | 0.28 | -1.80 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.14 | -0.45 | -16.03% | 14.91% | 118.3% |
| 2 | -5.65 | -0.46 | -10.98% | 9.86% | 78.2% |
| 5 | -3.99 | -0.41 | -7.73% | 6.69% | 53.1% |
| 10 | -3.14 | -0.45 | -6.01% | 4.91% | 39.0% |
| 20 | -2.49 | -0.52 | -4.66% | 3.44% | 27.3% |
| 40 | -1.78 | -0.40 | -3.29% | 2.32% | 18.4% |
| 60 | -1.43 | -0.30 | -2.63% | 1.82% | 14.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.09 | 0.07 | 0.01 | -0.02 | 0.00 | 0.25 | 0.03 | 0.02 | 0.03 | -0.10 | -0.06 | 0.10 | -0.04 | -0.00 | 0.14 | -0.18 | 0.02 | -0.15 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 0.20 | -1.93 | 1.38 | -12.39 | 0.20 | -1.93 |
| 2013 | -0.03 | 0.68 | -0.89 | 0.40 | -15.36 | 0.68 | -0.89 |
| 2014 | -0.23 | -0.40 | -2.42 | -1.01 | -15.49 | -0.40 | -2.42 |
| 2015 | -0.39 | 1.57 | 0.95 | -0.49 | -5.83 | 1.57 | 0.95 |
| 2016 | 0.12 | -1.09 | -1.78 | 0.20 | -5.51 | -1.09 | -1.78 |
| 2017 | -0.36 | -2.30 | -4.11 | -0.80 | -11.19 | -2.30 | -4.11 |
| 2018 | -0.29 | -0.11 | -2.08 | -1.78 | -12.99 | -0.11 | -2.08 |
| 2019 | 0.00 | -0.37 | -1.67 | -0.73 | -10.95 | -0.37 | -1.67 |
| 2020 | -0.07 | 0.19 | -0.27 | -0.07 | -4.34 | 0.19 | -0.27 |
| 2021 | -0.59 | -1.24 | -2.37 | -2.12 | -9.51 | -1.24 | -2.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.30

- Top 1% of name-days: 65% of the gross P&L (12% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe -0.28 (return a year -0.52% against -0.55%).
- Against the market: long side 0.19% a year (Sharpe 0.17), short side -0.77% (Sharpe -0.57; positive = its names lagged the market); long share -32%. Raw: long 8.06%, short -8.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 77% | -0.43% | -0.43 | 0.31 |
| mid | 56% | -0.31% | -0.34 | 0.33 |
| high | -33% | 0.18% | 0.22 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALEC@2019-02-07 | ALEC | 0.069% | -12.4% | 144 |
| ZAGG@2009-11-10 | ZAGG | -0.064% | 11.6% | 1003 |
| TROX@2012-06-18 | TROX | 0.046% | -8.2% | 1340 |
| GME@2004-01-02 | GME | -0.040% | 7.3% | 2285 |
| BNNY@2012-03-28 |  | -0.039% | 7.0% | 42 |
| NTLA@2016-05-06 | NTLA | -0.036% | 6.5% | 732 |
| EXEL@2004-01-02 | EXEL | -0.033% | 5.9% | 1659 |
| ACMR@2017-11-03 | ACMR | -0.032% | 5.9% | 144 |
| EPAM@2012-02-08 | EPAM | -0.031% | 5.6% | 1782 |
| SIG@2004-11-16 | SIG | -0.030% | 5.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-02 | ZAGG@2009-11-10 | ZAGG | -0.03536 | 20.1% | -0.7094% | 12.8% |  |
| 2014-09-09 | BNNY@2012-03-28 | BNNY | -0.01073 | 37.6% | -0.4033% | 7.3% |  |
| 2021-07-02 | ALEC@2019-02-07 | ALEC | 0.00433 | 57.1% | 0.2472% | -4.5% |  |
| 2021-08-04 | LPI@2011-12-15 | LPI | 0.02156 | -10.8% | -0.2334% | 4.2% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.00528 | -41.2% | 0.2177% | -3.9% |  |
| 2021-06-17 | ACMR@2017-11-03 | ACMR | -0.01621 | 13.4% | -0.2165% | 3.9% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | 0.00338 | -62.9% | -0.2125% | 3.8% |  |
| 2017-11-09 | OSTK@2004-01-02 | OSTK | 0.00683 | 30.7% | 0.2096% | -3.8% |  |
| 2017-05-04 | OSUR@2004-01-02 | OSUR | -0.01109 | 18.4% | -0.2039% | 3.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00113 | 171.6% | 0.1934% | -3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.45

- Top 1% of name-days: 9% of the gross P&L (11% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe -0.50 (return a year -0.94% against -0.87%).
- Against the market: long side 0.11% a year (Sharpe 0.09), short side -0.98% (Sharpe -0.75; positive = its names lagged the market); long share -13%. Raw: long 7.99%, short -8.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | -0.24% | -0.26 | 0.30 |
| mid | 38% | -0.33% | -0.34 | 0.33 |
| high | 34% | -0.30% | -0.34 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.031% | -3.6% | 985 |
| LCC@2005-09-27 | AAL | 0.027% | -3.1% | 2516 |
| MTDR@2012-02-02 | MTDR | 0.025% | -2.8% | 1677 |
| NAV@2004-01-02 |  | 0.024% | -2.8% | 2391 |
| ETSY@2015-04-16 | ETSY | -0.024% | 2.7% | 1131 |
| IMO@2004-01-02 | IMO | -0.023% | 2.7% | 2517 |
| AHC@2004-01-02 | HES | -0.023% | 2.6% | 2517 |
| PETD@2004-01-02 | PDCE | 0.022% | -2.6% | 2517 |
| CYBX@2004-01-02 | LIVN | -0.021% | 2.4% | 2517 |
| MUR@2004-01-02 | MUR | -0.021% | 2.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00102 | 171.6% | 0.1747% | -2.0% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00170 | -84.5% | 0.1438% | -1.7% | yes |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00120 | 108.0% | -0.1301% | 1.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00098 | 124.5% | -0.1222% | 1.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00111 | 99.8% | 0.1110% | -1.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00117 | 92.7% | -0.1082% | 1.2% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00124 | 84.2% | 0.1043% | -1.2% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00114 | -86.4% | 0.0988% | -1.1% | yes |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00073 | 130.0% | 0.0951% | -1.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00096 | 98.0% | 0.0943% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | -0.17 | -0.21 |

## Trials

Trials in this window, every evaluation counted: **24,586**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
