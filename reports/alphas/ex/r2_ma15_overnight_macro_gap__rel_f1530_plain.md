# r2_ma15_overnight_macro_gap__rel_f1530_plain

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: ``__rel_f1530`` not orthogonalised to the move to 15:30.

Family MA, catalogue idea MA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.72 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.72 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 13% / 17% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 1.11 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 1.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.48 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | 0.50% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.15% / 0.21% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 23% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.58 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.48 | 0.58 |
| residual Sharpe after momentum and reversal | 0.72 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.59 |
| rank IC x 100 | 0.23 | 0.40 |
| IC t-stat | 1.11 | 1.48 |
| P&L t-stat, gross, unsmoothed | 1.48 | 1.80 |
| Sharpe, gross, best-net half-life | 0.74 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | -0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.74 | **0.72** | 0.13 | -0.04 | 0.12 |
| unsmoothed (h0) | 0.48 | 0.51 | -0.02 | 0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.17 | 0.09 | 0.00 | 0.06 | -0.01 | 0.27 | 0.07 | 0.27 | 0.02 | -0.20 | -0.30 | -0.27 | -0.26 | 0.17 | 0.21 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.42 | 0.48 | -4.91% | 5.35% | 42.5% |
| 2 | -2.30 | -0.09 | -4.14% | 3.79% | 30.1% |
| 5 | -0.81 | 0.17 | -1.68% | 1.78% | 14.1% |
| 10 | -0.27 | 0.47 | -0.56% | 1.27% | 10.1% |
| 20 | 0.06 | 0.65 | 0.12% | 0.93% | 7.4% |
| 40 | 0.22 | 0.72 | 0.42% | 0.70% | 5.6% |
| 60 | 0.27 | 0.74 | 0.50% | 0.61% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | -0.09 | -0.16 | -0.07 | 0.08 | -0.01 | -0.00 | 0.02 | 0.17 | 0.21 | -0.04 | -0.05 | 0.30 | -0.36 | 0.18 | 0.24 | -0.31 | -0.04 | 0.13 | 0.46 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.54 | -0.06 | -0.99 | 0.76 | -6.86 | -0.06 | -0.99 |
| 2013 | 0.43 | 1.34 | 0.53 | 0.54 | -8.25 | 1.34 | 0.53 |
| 2014 | 0.12 | 1.53 | 0.87 | 0.26 | -8.99 | 1.53 | 0.87 |
| 2015 | 2.06 | 1.76 | 1.43 | 2.60 | -2.26 | 1.76 | 1.43 |
| 2016 | -0.50 | -0.93 | -1.20 | -0.35 | -3.70 | -0.93 | -1.20 |
| 2017 | -0.40 | 0.89 | 0.33 | -1.24 | -7.74 | 0.89 | 0.33 |
| 2018 | -0.29 | 1.38 | 0.72 | -0.89 | -8.15 | 1.38 | 0.72 |
| 2019 | -0.09 | 0.59 | 0.13 | -0.19 | -4.95 | 0.59 | 0.13 |
| 2020 | 0.42 | 1.69 | 1.34 | 1.39 | -1.42 | 1.69 | 1.34 |
| 2021 | -0.07 | 0.28 | -0.35 | 0.43 | -4.72 | 0.28 | -0.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.74

- Top 1% of name-days: 54% of the gross P&L (13% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.32% against 1.36%).
- Against the market: long side 1.15% a year (Sharpe 0.95), short side 0.21% (Sharpe 0.15; positive = its names lagged the market); long share 85%. Raw: long 9.02%, short -7.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.25% | 0.23 | 0.31 |
| mid | 28% | 0.38% | 0.38 | 0.32 |
| high | 54% | 0.73% | 0.66 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TROX@2012-06-18 | TROX | 0.044% | 3.2% | 1332 |
| PLUG@2004-01-02 | PLUG | -0.043% | -3.2% | 378 |
| LPI@2011-12-15 | LPI | 0.041% | 3.0% | 1277 |
| KEM@2010-06-22 |  | 0.040% | 2.9% | 794 |
| NTLA@2016-05-06 | NTLA | 0.039% | 2.9% | 729 |
| ALGN@2004-01-02 | ALGN | 0.039% | 2.9% | 2517 |
| SM@2004-01-02 | SM | -0.039% | -2.8% | 2303 |
| ARWR@2004-09-03 | ARWR | 0.038% | 2.8% | 1107 |
| MCRI@2004-01-02 | MCRI | 0.038% | 2.8% | 440 |
| CLF@2004-01-02 | CLF | 0.035% | 2.6% | 2219 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-08 | CLNE@2007-05-25 | CLNE | 0.00969 | 37.8% | 0.3659% | 2.7% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00459 | 76.3% | 0.3502% | 2.6% |  |
| 2020-11-05 | ACTY@2004-02-05 | PEIX | 0.00912 | 26.4% | 0.2409% | 1.8% |  |
| 2012-11-07 | JRCC@2005-01-25 | JRCC | 0.00750 | -30.0% | -0.2250% | -1.7% |  |
| 2020-03-09 | NVAX@2004-01-02 | NVAX | -0.01085 | -19.7% | 0.2139% | 1.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00125 | 171.6% | -0.2139% | -1.6% |  |
| 2020-08-24 | NBR@2004-01-02 | NBR | 0.01125 | 17.8% | 0.2001% | 1.5% |  |
| 2020-08-18 | NBR@2004-01-02 | NBR | 0.01125 | -17.0% | -0.1914% | -1.4% |  |
| 2021-05-10 | LC@2014-12-11 | LC | 0.01671 | -11.1% | -0.1856% | -1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00121 | 145.0% | 0.1752% | 1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: 68% of the gross P&L (11% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 0.53% against 0.50%).
- Against the market: long side 0.07% a year (Sharpe 0.09), short side 0.44% (Sharpe 0.72; positive = its names lagged the market); long share 14%. Raw: long 1.43%, short -0.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.03% | 0.06 | 0.07 |
| mid | 42% | 0.21% | 0.45 | 0.08 |
| high | 53% | 0.26% | 0.45 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | -0.026% | -5.2% | 539 |
| NVAX@2004-01-02 | NVAX | -0.021% | -4.3% | 233 |
| DRQ@2004-01-02 | DRQ | 0.016% | 3.3% | 589 |
| TCBI@2004-01-02 | TCBI | 0.016% | 3.3% | 589 |
| NOI@2004-01-02 | NOV | 0.015% | 3.1% | 589 |
| PENN@2004-01-02 | PENN | 0.015% | 2.9% | 589 |
| UCO@2004-01-02 | AROC | 0.014% | 2.9% | 470 |
| CMTL@2004-01-02 | CMTL | 0.014% | 2.8% | 589 |
| BOKF@2004-01-02 | BOKF | 0.013% | 2.7% | 589 |
| TRGP@2010-12-07 | TRGP | 0.013% | 2.6% | 523 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00109 | 98.0% | -0.1067% | -2.1% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00156 | -61.3% | -0.0956% | -1.9% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00109 | -84.5% | -0.0926% | -1.9% | yes |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00085 | 108.0% | -0.0916% | -1.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00086 | 99.8% | 0.0857% | 1.7% |  |
| 2015-06-01 | IMGN@2004-01-02 | IMGN | 0.00106 | 71.9% | 0.0759% | 1.5% |  |
| 2020-03-13 | EQT@2004-01-02 | EQT | 0.00178 | 37.3% | 0.0666% | 1.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00038 | 172.2% | -0.0659% | -1.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00053 | 119.6% | -0.0636% | -1.3% |  |
| 2020-08-10 | OMER@2009-10-08 | OMER | -0.00123 | 50.9% | -0.0626% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.41 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **25,958**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
