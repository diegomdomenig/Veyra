# r2_ma15_overnight_macro_gap__nocrd

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: IMPon without the CRD term (HYG's opening print), orthogonal to e_on.

Family MA, catalogue idea MA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.05** |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.15 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.05 / 0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 141% / 13% / -124% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.11 |
| IC t-stat (Newey-West, 10 lags) | -0.38 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.03 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.03 |
| Sharpe, net, traded one session later | -1.02 |
| Sharpe, net of the cost model ($100M) | -2.47 |
| annual return, net of 5 bps | -1.99% |
| daily turnover | 14.6% |
| cost-model cost a year | 4.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / -0.46% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.05 | 0.08 |
| best-gross half-life | 60 | 10 |
| Sharpe, gross, unsmoothed | 0.01 | -0.01 |
| residual Sharpe after momentum and reversal | -0.15 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.05 | 0.07 |
| rank IC x 100 | -0.04 | -0.06 |
| IC t-stat | -0.38 | -0.42 |
| P&L t-stat, gross, unsmoothed | 0.03 | -0.05 |
| Sharpe, gross, best-net half-life | 0.05 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.03 | -0.79 |
| best-net half-life | 60 | 60 |
| style R² | 0.29 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.05 | **-0.15** | 0.19 | 0.01 | 0.21 |
| unsmoothed (h0) | 0.01 | 0.01 | 0.01 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.21 | 0.13 | -0.01 | 0.06 | 0.04 | 0.39 | -0.03 | 0.31 | -0.01 | -0.27 | -0.32 | -0.25 | -0.25 | 0.28 | 0.29 | -1.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.92 | 0.01 | -15.94% | 15.71% | 124.6% |
| 2 | -5.45 | -0.21 | -10.74% | 10.09% | 80.1% |
| 5 | -3.53 | -0.03 | -7.05% | 6.75% | 53.5% |
| 10 | -2.50 | 0.03 | -4.95% | 4.76% | 37.8% |
| 20 | -1.85 | -0.04 | -3.60% | 3.28% | 26.0% |
| 40 | -1.33 | -0.02 | -2.55% | 2.26% | 17.9% |
| 60 | -1.03 | 0.05 | -1.99% | 1.84% | 14.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.05 | 0.02 | 0.08 | -0.03 | -0.02 | 0.21 | -0.01 | 0.07 | 0.01 | -0.09 | 0.00 | 0.05 | -0.10 | 0.03 | 0.16 | -0.09 | -0.05 | -0.11 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 0.61 | -1.40 | 1.32 | -13.41 | 0.61 | -1.40 |
| 2013 | 0.02 | 0.47 | -1.22 | 0.74 | -16.09 | 0.47 | -1.22 |
| 2014 | -0.09 | 0.67 | -1.59 | -0.42 | -16.91 | 0.67 | -1.59 |
| 2015 | -0.29 | 1.65 | 0.93 | -0.59 | -6.99 | 1.65 | 0.93 |
| 2016 | -0.03 | -1.03 | -1.75 | 0.14 | -5.90 | -1.03 | -1.75 |
| 2017 | -0.36 | -2.82 | -4.71 | -0.58 | -11.60 | -2.82 | -4.71 |
| 2018 | -0.31 | 0.43 | -1.19 | -1.81 | -12.50 | 0.43 | -1.19 |
| 2019 | 0.08 | -0.14 | -1.07 | -0.16 | -7.97 | -0.14 | -1.07 |
| 2020 | 0.43 | 1.17 | 0.75 | 0.70 | -4.11 | 1.17 | 0.75 |
| 2021 | -0.10 | -0.85 | -2.25 | 0.40 | -6.11 | -0.85 | -2.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.05

- Top 1% of name-days: 141% of the gross P&L (13% of the absolute contributions); top 10 names: -124%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.10% against 0.10%).
- Against the market: long side 0.54% a year (Sharpe 0.48), short side -0.46% (Sharpe -0.33; positive = its names lagged the market); long share 665%. Raw: long 8.41%, short -8.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -442% | -0.45% | -0.52 | 0.31 |
| mid | 186% | 0.19% | 0.21 | 0.32 |
| high | 356% | 0.36% | 0.34 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZAGG@2009-11-10 | ZAGG | -0.037% | -36.9% | 1003 |
| REGI@2012-01-19 | REGI | -0.035% | -34.8% | 1782 |
| TLRY@2018-07-19 | TLRY | 0.032% | 31.9% | 291 |
| TSRO@2012-06-28 |  | 0.032% | 31.5% | 1089 |
| IRWD@2010-02-03 | IRWD | -0.030% | -29.9% | 2265 |
| TSE@2014-06-12 | TSE | -0.030% | -29.9% | 1152 |
| SLCA@2012-02-01 | SLCA | -0.030% | -29.4% | 1424 |
| INCY@2004-01-02 | INCY | 0.029% | 29.3% | 2517 |
| SCH@2004-01-02 | SCHW | -0.028% | -28.2% | 2517 |
| CPS@2013-10-17 | CPS | -0.028% | -27.5% | 1110 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-02 | ZAGG@2009-11-10 | ZAGG | -0.02096 | 20.1% | -0.4205% | -41.8% |  |
| 2020-06-08 | RRC@2004-01-02 | RRC | 0.01193 | 21.9% | 0.2607% | 25.9% |  |
| 2018-02-06 | LTRPA@2014-08-28 | LTRPA | -0.01242 | 20.0% | -0.2484% | -24.7% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.00396 | -41.2% | 0.1630% | 16.2% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | 0.00207 | -73.9% | -0.1526% | -15.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00088 | 171.6% | 0.1514% | 15.1% |  |
| 2020-11-05 | TLRY@2018-07-19 | TLRY | 0.00495 | 30.3% | 0.1503% | 14.9% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | 0.00235 | -62.9% | -0.1477% | -14.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00173 | -84.5% | -0.1460% | -14.5% | yes |
| 2017-05-04 | OSUR@2004-01-02 | OSUR | -0.00778 | 18.4% | -0.1431% | -14.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.01

- Top 1% of name-days: 2258% of the gross P&L (11% of the absolute contributions); top 10 names: 708%.
- Returns clipped at ±30%: gross Sharpe 0.00 (return a year 0.00% against 0.02%).
- Against the market: long side 0.75% a year (Sharpe 0.57), short side -0.72% (Sharpe -0.55; positive = its names lagged the market); long share 2910%. Raw: long 8.62%, short -8.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1883% | -0.36% | -0.42 | 0.31 |
| mid | 70% | 0.01% | 0.01 | 0.33 |
| high | 1913% | 0.37% | 0.37 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LCC@2005-09-27 | AAL | 0.042% | 219.8% | 2516 |
| CAKE@2004-01-02 | CAKE | 0.036% | 190.8% | 2517 |
| SM@2004-01-02 | SM | -0.035% | -182.6% | 2307 |
| CCw@2015-06-19 | CC | 0.033% | 171.0% | 1068 |
| NVAX@2004-01-02 | NVAX | 0.030% | 157.5% | 985 |
| ROG@2004-01-02 | ROG | 0.030% | 155.0% | 2517 |
| CYBX@2004-01-02 | LIVN | -0.029% | -149.7% | 2517 |
| BBBY@2004-01-02 | BBBY | 0.028% | 148.2% | 2496 |
| CRS@2004-01-02 | CRS | -0.028% | -148.2% | 2517 |
| FOLD@2007-05-31 | FOLD | 0.028% | 146.1% | 1468 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00102 | 171.6% | 0.1756% | 92.0% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00174 | -84.5% | 0.1472% | 77.1% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00054 | 230.9% | -0.1254% | -65.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00130 | 95.2% | 0.1233% | 64.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00108 | 108.0% | -0.1167% | -61.2% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00113 | 99.8% | 0.1128% | 59.1% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00124 | -86.4% | 0.1069% | 56.0% | yes |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00080 | 130.0% | 0.1041% | 54.5% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00116 | 84.2% | 0.0977% | 51.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00084 | 112.4% | 0.0939% | 49.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | 0.01 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **23,410**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
