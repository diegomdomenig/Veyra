# r2_ma15_overnight_macro_gap__fin

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: the DUR, CRD and USD terms only (exposures the stock's investors do not watch), orthogonal to e_on.

Family MA, catalogue idea MA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.45 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.53 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 12% / 8% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.00 |
| IC t-stat (Newey-West, 10 lags) | -0.01 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.83 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.50 |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -1.83 |
| annual return, net of 5 bps | -0.89% |
| daily turnover | 12.7% |
| cost-model cost a year | 4.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.12% / -0.15% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.42 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.26 | 0.09 |
| residual Sharpe after momentum and reversal | 0.45 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.44 |
| rank IC x 100 | -0.00 | -0.06 |
| IC t-stat | -0.01 | -0.48 |
| P&L t-stat, gross, unsmoothed | 0.83 | 0.28 |
| Sharpe, gross, best-net half-life | 0.54 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 | -0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.54 | **0.45** | 0.17 | -0.02 | 0.19 |
| unsmoothed (h0) | 0.26 | 0.28 | -0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.21 | 0.07 | 0.04 | 0.03 | -0.00 | 0.34 | 0.01 | 0.24 | 0.06 | -0.25 | -0.29 | -0.26 | -0.25 | 0.24 | 0.24 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.32 | 0.26 | -15.34% | 15.55% | 123.4% |
| 2 | -5.81 | 0.08 | -10.33% | 10.22% | 81.1% |
| 5 | -3.93 | 0.15 | -6.82% | 6.83% | 54.2% |
| 10 | -2.59 | 0.23 | -4.51% | 4.66% | 37.0% |
| 20 | -1.51 | 0.37 | -2.63% | 3.01% | 23.9% |
| 40 | -0.75 | 0.51 | -1.32% | 1.97% | 15.6% |
| 60 | -0.50 | 0.54 | -0.89% | 1.60% | 12.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | -0.05 | -0.01 | -0.01 | -0.01 | 0.05 | -0.01 | -0.07 | 0.10 | 0.05 | 0.00 | 0.02 | -0.06 | -0.04 | 0.02 | 0.11 | 0.06 | 0.09 | 0.01 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 0.19 | -1.07 | 0.56 | -13.17 | 0.19 | -1.07 |
| 2013 | -0.10 | 0.37 | -1.88 | -0.19 | -16.15 | 0.37 | -1.88 |
| 2014 | 0.30 | 1.74 | 0.16 | 1.74 | -14.81 | 1.74 | 0.16 |
| 2015 | 0.21 | 2.11 | 1.11 | 0.69 | -10.01 | 2.11 | 1.11 |
| 2016 | -0.67 | -1.02 | -2.13 | -0.68 | -10.78 | -1.02 | -2.13 |
| 2017 | -0.55 | -0.66 | -2.91 | -1.74 | -15.15 | -0.66 | -2.91 |
| 2018 | -0.10 | 1.19 | -0.02 | -0.82 | -11.89 | 1.19 | -0.02 |
| 2019 | 0.23 | 0.33 | -0.30 | 0.22 | -7.32 | 0.33 | -0.30 |
| 2020 | 0.55 | 1.59 | 1.18 | 1.05 | -3.51 | 1.59 | 1.18 |
| 2021 | -0.02 | -0.28 | -1.51 | 0.64 | -5.32 | -0.28 | -1.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.54

- Top 1% of name-days: 51% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 0.93% against 0.96%).
- Against the market: long side 1.12% a year (Sharpe 1.03), short side -0.15% (Sharpe -0.12; positive = its names lagged the market); long share 116%. Raw: long 8.98%, short -8.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -29% | -0.28% | -0.32 | 0.31 |
| mid | 76% | 0.73% | 0.79 | 0.33 |
| high | 53% | 0.51% | 0.48 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WLL@2004-01-02 | WLL | -0.054% | -5.6% | 2077 |
| CLNE@2007-05-25 | CLNE | 0.047% | 4.8% | 1136 |
| AR@2013-10-10 | AR | 0.043% | 4.4% | 1150 |
| TLRY@2018-07-19 | TLRY | 0.039% | 4.1% | 291 |
| PTIE@2004-01-02 | SAVA | 0.031% | 3.3% | 212 |
| CRVL@2004-01-02 | CRVL | 0.031% | 3.2% | 2517 |
| REGI@2012-01-19 | REGI | -0.030% | -3.1% | 1782 |
| NTLA@2016-05-06 | NTLA | 0.030% | 3.1% | 732 |
| CTRN@2005-05-18 | CTRN | -0.029% | -3.0% | 2517 |
| RRGB@2004-01-02 | RRGB | -0.028% | -2.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-08 | CLNE@2007-05-25 | CLNE | 0.00991 | 37.8% | 0.3743% | 3.9% |  |
| 2021-02-03 | CLNE@2007-05-25 | CLNE | 0.01420 | 22.5% | 0.3200% | 3.3% |  |
| 2020-06-08 | RRC@2004-01-02 | RRC | 0.01157 | 21.9% | 0.2529% | 2.6% |  |
| 2018-02-06 | LTRPA@2014-08-28 | LTRPA | -0.01254 | 20.0% | -0.2507% | -2.6% |  |
| 2021-08-04 | LPI@2011-12-15 | LPI | -0.01840 | -10.8% | 0.1992% | 2.1% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | 0.00264 | -73.9% | -0.1949% | -2.0% |  |
| 2020-11-05 | TLRY@2018-07-19 | TLRY | 0.00634 | 30.3% | 0.1924% | 2.0% |  |
| 2017-08-02 | CZN@2004-01-02 | FTR | -0.02345 | 7.3% | -0.1712% | -1.8% |  |
| 2021-11-10 | CRK@2004-01-02 | CRK | -0.01771 | -9.6% | 0.1692% | 1.8% |  |
| 2021-02-05 | GPRO@2014-06-26 | GPRO | 0.00772 | -19.1% | -0.1478% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.26

- Top 1% of name-days: 73% of the gross P&L (11% of the absolute contributions); top 10 names: 54%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.44% against 0.46%).
- Against the market: long side 0.88% a year (Sharpe 0.70), short side -0.42% (Sharpe -0.34; positive = its names lagged the market); long share 190%. Raw: long 8.76%, short -8.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -76% | -0.35% | -0.43 | 0.30 |
| mid | 65% | 0.30% | 0.36 | 0.33 |
| high | 111% | 0.51% | 0.50 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FD@2004-01-02 | M | 0.034% | 7.3% | 2496 |
| LCC@2005-09-27 | AAL | 0.033% | 7.1% | 2516 |
| JWN@2004-01-02 | JWN | 0.033% | 7.1% | 2517 |
| EQT@2004-01-02 | EQT | 0.031% | 6.7% | 2517 |
| CAKE@2004-01-02 | CAKE | 0.030% | 6.6% | 2517 |
| BBBY@2004-01-02 | BBBY | 0.030% | 6.6% | 2496 |
| GCO@2004-01-02 | GCO | 0.029% | 6.4% | 2517 |
| CRS@2004-01-02 | CRS | -0.029% | -6.4% | 2517 |
| GT@2004-01-02 | GT | 0.029% | 6.3% | 2517 |
| STT@2004-01-02 | STT | 0.029% | 6.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00150 | 95.2% | 0.1431% | 3.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00055 | 230.9% | -0.1269% | -2.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00066 | 171.6% | 0.1127% | 2.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00079 | 130.0% | 0.1028% | 2.2% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00167 | -61.3% | -0.1025% | -2.2% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00107 | 88.3% | 0.0948% | 2.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00094 | 98.0% | -0.0922% | -2.0% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00115 | 78.7% | -0.0902% | -2.0% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00095 | 92.5% | 0.0882% | 1.9% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00136 | -64.1% | -0.0872% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | 0.13 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **24,544**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
