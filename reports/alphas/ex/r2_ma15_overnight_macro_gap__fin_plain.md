# r2_ma15_overnight_macro_gap__fin_plain

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: the DUR, CRD and USD terms, not orthogonalised.

Family MA, catalogue idea MA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.47 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.54 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 12% / 8% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.00 |
| IC t-stat (Newey-West, 10 lags) | -0.01 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.80 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.49 |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -1.81 |
| annual return, net of 5 bps | -0.87% |
| daily turnover | 12.7% |
| cost-model cost a year | 3.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.12% / -0.14% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.44 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.25 | 0.10 |
| residual Sharpe after momentum and reversal | 0.47 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.46 |
| rank IC x 100 | -0.00 | -0.06 |
| IC t-stat | -0.01 | -0.46 |
| P&L t-stat, gross, unsmoothed | 0.80 | 0.32 |
| Sharpe, gross, best-net half-life | 0.55 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 | -0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.55 | **0.47** | 0.17 | -0.02 | 0.19 |
| unsmoothed (h0) | 0.25 | 0.28 | -0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.21 | 0.07 | 0.04 | 0.03 | 0.00 | 0.34 | 0.02 | 0.24 | 0.07 | -0.25 | -0.29 | -0.26 | -0.25 | 0.23 | 0.24 | -0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.25 | 0.25 | -15.34% | 15.54% | 123.4% |
| 2 | -5.83 | 0.02 | -10.43% | 10.22% | 81.1% |
| 5 | -4.00 | 0.07 | -6.96% | 6.83% | 54.2% |
| 10 | -2.62 | 0.19 | -4.59% | 4.67% | 37.0% |
| 20 | -1.53 | 0.33 | -2.69% | 3.02% | 23.9% |
| 40 | -0.75 | 0.50 | -1.33% | 1.97% | 15.6% |
| 60 | -0.49 | 0.55 | -0.87% | 1.60% | 12.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | -0.05 | -0.01 | -0.01 | -0.01 | 0.06 | -0.00 | -0.06 | 0.11 | 0.05 | 0.01 | 0.02 | -0.07 | -0.04 | 0.02 | 0.11 | 0.06 | 0.08 | 0.01 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 0.22 | -1.04 | 0.67 | -13.01 | 0.22 | -1.04 |
| 2013 | -0.11 | 0.31 | -1.95 | -0.19 | -16.27 | 0.31 | -1.95 |
| 2014 | 0.29 | 1.72 | 0.14 | 1.76 | -14.80 | 1.72 | 0.14 |
| 2015 | 0.21 | 2.10 | 1.12 | 0.71 | -9.96 | 2.10 | 1.12 |
| 2016 | -0.69 | -1.01 | -2.10 | -0.70 | -10.80 | -1.01 | -2.10 |
| 2017 | -0.56 | -0.65 | -2.93 | -1.80 | -15.29 | -0.65 | -2.93 |
| 2018 | -0.09 | 1.16 | -0.04 | -0.89 | -12.00 | 1.16 | -0.04 |
| 2019 | 0.23 | 0.32 | -0.31 | 0.19 | -7.28 | 0.32 | -0.31 |
| 2020 | 0.57 | 1.57 | 1.16 | 1.03 | -3.46 | 1.57 | 1.16 |
| 2021 | -0.01 | -0.15 | -1.40 | 0.63 | -5.25 | -0.15 | -1.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.55

- Top 1% of name-days: 48% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 0.95% against 0.98%).
- Against the market: long side 1.12% a year (Sharpe 1.02), short side -0.14% (Sharpe -0.11; positive = its names lagged the market); long share 114%. Raw: long 8.99%, short -8.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -29% | -0.29% | -0.33 | 0.31 |
| mid | 77% | 0.75% | 0.81 | 0.33 |
| high | 53% | 0.52% | 0.49 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WLL@2004-01-02 | WLL | -0.053% | -5.4% | 2077 |
| CLNE@2007-05-25 | CLNE | 0.049% | 5.0% | 1136 |
| AR@2013-10-10 | AR | 0.043% | 4.4% | 1150 |
| TLRY@2018-07-19 | TLRY | 0.035% | 3.6% | 291 |
| CRVL@2004-01-02 | CRVL | 0.031% | 3.2% | 2517 |
| REGI@2012-01-19 | REGI | -0.029% | -3.0% | 1782 |
| NTLA@2016-05-06 | NTLA | 0.029% | 3.0% | 732 |
| CTRN@2005-05-18 | CTRN | -0.029% | -2.9% | 2517 |
| RRGB@2004-01-02 | RRGB | -0.028% | -2.9% | 2517 |
| PHM@2004-01-02 | PHM | 0.027% | 2.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-08 | CLNE@2007-05-25 | CLNE | 0.00978 | 37.8% | 0.3695% | 3.8% |  |
| 2021-02-03 | CLNE@2007-05-25 | CLNE | 0.01386 | 22.5% | 0.3125% | 3.2% |  |
| 2020-06-08 | RRC@2004-01-02 | RRC | 0.01142 | 21.9% | 0.2495% | 2.5% |  |
| 2018-02-06 | LTRPA@2014-08-28 | LTRPA | -0.01172 | 20.0% | -0.2344% | -2.4% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | 0.00277 | -73.9% | -0.2044% | -2.1% |  |
| 2021-08-04 | LPI@2011-12-15 | LPI | -0.01873 | -10.8% | 0.2027% | 2.1% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | 0.00460 | -41.2% | -0.1895% | -1.9% |  |
| 2017-08-02 | CZN@2004-01-02 | FTR | -0.02370 | 7.3% | -0.1730% | -1.8% |  |
| 2021-11-10 | CRK@2004-01-02 | CRK | -0.01807 | -9.6% | 0.1727% | 1.8% |  |
| 2020-11-05 | TLRY@2018-07-19 | TLRY | 0.00569 | 30.3% | 0.1725% | 1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.25

- Top 1% of name-days: 78% of the gross P&L (11% of the absolute contributions); top 10 names: 55%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.44% against 0.45%).
- Against the market: long side 0.87% a year (Sharpe 0.69), short side -0.42% (Sharpe -0.34; positive = its names lagged the market); long share 192%. Raw: long 8.73%, short -8.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -75% | -0.34% | -0.42 | 0.30 |
| mid | 61% | 0.27% | 0.32 | 0.33 |
| high | 114% | 0.51% | 0.50 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| JWN@2004-01-02 | JWN | 0.034% | 7.5% | 2517 |
| FD@2004-01-02 | M | 0.033% | 7.5% | 2496 |
| LCC@2005-09-27 | AAL | 0.033% | 7.3% | 2516 |
| CAKE@2004-01-02 | CAKE | 0.030% | 6.8% | 2517 |
| EQT@2004-01-02 | EQT | 0.030% | 6.7% | 2517 |
| BBBY@2004-01-02 | BBBY | 0.029% | 6.5% | 2496 |
| CRS@2004-01-02 | CRS | -0.029% | -6.5% | 2517 |
| GCO@2004-01-02 | GCO | 0.029% | 6.5% | 2517 |
| GLW@2004-01-02 | GLW | 0.029% | 6.4% | 2517 |
| STT@2004-01-02 | STT | 0.029% | 6.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00056 | 230.9% | -0.1288% | -2.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00065 | 171.6% | 0.1116% | 2.5% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00164 | -61.3% | -0.1005% | -2.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00077 | 130.0% | 0.1001% | 2.2% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00105 | 88.3% | 0.0926% | 2.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00094 | 98.0% | -0.0922% | -2.1% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00099 | 92.5% | 0.0920% | 2.1% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00141 | 65.2% | 0.0918% | 2.0% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00114 | 78.7% | -0.0901% | -2.0% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00138 | -64.1% | -0.0885% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | 0.12 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **25,566**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
