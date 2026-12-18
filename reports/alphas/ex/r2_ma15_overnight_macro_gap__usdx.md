# r2_ma15_overnight_macro_gap__usdx

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: the dollar as minus the euro trust's (FXE) overnight return, joint exposures with FXE in place of UUP, orthogonal to e_on.

Family MA, catalogue idea MA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.61 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.44 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 11% / 25% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.11 |
| IC t-stat (Newey-West, 10 lags) | 0.38 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.90 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.35 |
| Sharpe, net, traded one session later | -1.28 |
| Sharpe, net of the cost model ($100M) | -3.75 |
| annual return, net of 5 bps | -1.99% |
| daily turnover | 14.6% |
| cost-model cost a year | 5.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / -0.50% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.39 |
| best-gross half-life | 2 | 20 |
| Sharpe, gross, unsmoothed | 0.29 | 0.22 |
| residual Sharpe after momentum and reversal | 0.61 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.39 |
| rank IC x 100 | 0.03 | 0.05 |
| IC t-stat | 0.38 | 0.49 |
| P&L t-stat, gross, unsmoothed | 0.90 | 0.70 |
| Sharpe, gross, best-net half-life | 0.08 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.50 | -0.94 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.54 | **0.61** | -0.03 | -0.02 | 0.01 |
| unsmoothed (h0) | 0.29 | 0.36 | -0.03 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.03 | -0.01 | 0.06 | -0.03 | 0.06 | -0.02 | -0.08 | 0.09 | -0.01 | 0.02 | -0.05 | -0.05 | -0.04 | -0.01 | 0.04 | -1.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.47 | 0.29 | -13.03% | 13.16% | 104.4% |
| 2 | -5.35 | 0.54 | -8.37% | 8.89% | 70.5% |
| 5 | -4.20 | 0.16 | -6.11% | 6.08% | 48.3% |
| 10 | -3.18 | 0.29 | -4.40% | 4.53% | 36.0% |
| 20 | -2.30 | 0.26 | -3.09% | 3.18% | 25.3% |
| 40 | -1.79 | 0.11 | -2.37% | 2.26% | 17.9% |
| 60 | -1.50 | 0.08 | -1.99% | 1.84% | 14.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.05 | -0.08 | 0.06 | -0.11 | -0.06 | 0.06 | 0.09 | 0.08 | -0.04 | -0.18 | 0.01 | 0.02 | 0.05 | 0.01 | 0.06 | 0.04 | -0.07 | -0.05 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | -0.02 | -7.56 | -0.21 | -10.94 | 0.27 | -0.59 |
| 2013 | -0.34 | -1.18 | -8.74 | -1.39 | -11.86 | -0.64 | -2.78 |
| 2014 | 0.12 | 0.51 | -8.01 | 0.88 | -10.97 | 0.38 | -1.50 |
| 2015 | 0.20 | 1.20 | -5.96 | 0.73 | -9.84 | 1.41 | 0.32 |
| 2016 | -0.24 | 0.01 | -6.25 | 0.76 | -9.14 | -0.38 | -2.21 |
| 2017 | -0.07 | -0.01 | -9.13 | -0.29 | -12.04 | -1.06 | -2.94 |
| 2018 | 0.17 | 0.18 | -5.65 | -0.09 | -9.03 | -0.80 | -3.97 |
| 2019 | 0.56 | 1.81 | -3.83 | 2.37 | -5.50 | 0.50 | -1.12 |
| 2020 | -0.05 | 0.78 | -2.42 | -0.11 | -4.80 | 0.29 | -0.32 |
| 2021 | -0.05 | 1.09 | -3.26 | -0.06 | -8.92 | 0.76 | -0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.54

- Top 1% of name-days: 67% of the gross P&L (11% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 0.60% against 0.77%).
- Against the market: long side 0.91% a year (Sharpe 0.75), short side -0.16% (Sharpe -0.13; positive = its names lagged the market); long share 121%. Raw: long 8.78%, short -8.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.10% | 0.11 | 0.31 |
| mid | 67% | 0.52% | 0.64 | 0.32 |
| high | 20% | 0.16% | 0.18 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | 0.112% | 14.6% | 1173 |
| PTCT@2013-06-20 | PTCT | 0.059% | 7.6% | 1509 |
| X@2004-01-02 | X | -0.040% | -5.2% | 2517 |
| FXCM@2010-12-02 | FXCM | -0.036% | -4.7% | 40 |
| RETA@2016-05-26 | RETA | 0.026% | 3.4% | 522 |
| CZR@2012-02-08 |  | -0.024% | -3.2% | 1505 |
| MRNA@2018-12-07 | MRNA | 0.024% | 3.1% | 207 |
| OCN@2004-01-02 | OCN | 0.023% | 3.0% | 1125 |
| CLR@2007-05-15 | CLR | 0.023% | 3.0% | 2517 |
| AEOS@2004-01-02 | AEO | 0.023% | 3.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.01019 | 95.2% | 0.9703% | 12.6% |  |
| 2018-06-19 | PTCT@2013-06-20 | PTCT | -0.02120 | -30.6% | 0.6483% | 8.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00252 | 134.8% | -0.3397% | -4.4% |  |
| 2015-01-22 | FXCM@2010-12-02 | FXCM | -0.00936 | 33.0% | -0.3093% | -4.0% |  |
| 2014-12-22 | ASPS@2009-08-10 | ASPS | 0.00662 | -33.8% | -0.2234% | -2.9% |  |
| 2018-04-23 | CLW@2008-12-17 | CLW | -0.02432 | -8.9% | 0.2174% | 2.8% |  |
| 2014-11-05 | CHUY@2012-07-24 | CHUY | -0.00603 | -31.5% | 0.1897% | 2.5% |  |
| 2021-01-22 | GME@2004-01-02 | GME | 0.00360 | 51.1% | 0.1838% | 2.4% |  |
| 2018-07-03 | ACXM@2004-01-02 | ACXM | -0.01055 | 15.3% | -0.1616% | -2.1% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.00387 | -41.2% | 0.1596% | 2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.29

- Top 1% of name-days: 11% of the gross P&L (10% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.32% against 0.38%).
- Against the market: long side 0.74% a year (Sharpe 0.62), short side -0.36% (Sharpe -0.32; positive = its names lagged the market); long share 194%. Raw: long 8.62%, short -8.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -20% | -0.08% | -0.09 | 0.31 |
| mid | 87% | 0.33% | 0.44 | 0.32 |
| high | 33% | 0.13% | 0.17 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AEOS@2004-01-02 | AEO | 0.028% | 7.5% | 2517 |
| GCI@2004-01-02 | TGNA | 0.028% | 7.3% | 2516 |
| NSIT@2004-01-02 | NSIT | -0.027% | -7.2% | 2517 |
| GES@2004-01-02 | GES | 0.026% | 6.8% | 2517 |
| LCC@2005-09-27 | AAL | 0.026% | 6.8% | 2516 |
| WLL@2004-01-02 | WLL | -0.026% | -6.8% | 2077 |
| FFIV@2004-01-02 | FFIV | -0.025% | -6.6% | 2517 |
| PNR@2004-01-02 | PNR | 0.024% | 6.5% | 2517 |
| GEB@2004-01-02 | INO | 0.023% | 6.1% | 987 |
| PDX@2004-01-02 | MD | 0.023% | 6.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00064 | 230.9% | 0.1480% | 3.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00134 | 92.7% | -0.1245% | -3.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00106 | 114.4% | 0.1213% | 3.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00116 | 95.2% | 0.1101% | 2.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00072 | 130.0% | 0.0932% | 2.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00077 | 112.4% | 0.0870% | 2.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00046 | 170.8% | -0.0787% | -2.1% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00072 | 108.0% | -0.0776% | -2.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00043 | 171.6% | 0.0738% | 2.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00082 | 87.7% | 0.0724% | 1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.05 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **24,698**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
