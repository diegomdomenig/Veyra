# r2_ma15_overnight_macro_gap__k10

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: sum of the last 10 sessions' IMPon, orthogonal to the own residual move over the same span.

Family MA, catalogue idea MA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.26** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.29 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.26 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 60% / 11% / -3% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.55 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.27 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.35 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | -0.50% |
| daily turnover | 5.7% |
| cost-model cost a year | 1.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.77% / -0.31% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.41 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.09 | 0.15 |
| residual Sharpe after momentum and reversal | 0.29 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.26 | 0.42 |
| rank IC x 100 | 0.06 | 0.08 |
| IC t-stat | 0.55 | 0.55 |
| P&L t-stat, gross, unsmoothed | 0.27 | 0.44 |
| Sharpe, gross, best-net half-life | 0.23 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.28 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.26 | **0.29** | 0.07 | -0.05 | 0.03 |
| unsmoothed (h0) | 0.09 | 0.11 | 0.06 | -0.05 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.21 | 0.10 | -0.00 | 0.06 | 0.01 | 0.39 | -0.01 | 0.28 | 0.02 | -0.27 | -0.32 | -0.24 | -0.24 | 0.25 | 0.28 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.64 | 0.09 | -5.14% | 5.07% | 40.2% |
| 2 | -1.35 | 0.26 | -2.59% | 2.84% | 22.5% |
| 5 | -1.07 | 0.16 | -2.05% | 2.11% | 16.7% |
| 10 | -0.89 | 0.10 | -1.69% | 1.62% | 12.9% |
| 20 | -0.62 | 0.14 | -1.18% | 1.21% | 9.6% |
| 40 | -0.38 | 0.19 | -0.75% | 0.86% | 6.8% |
| 60 | -0.25 | 0.23 | -0.50% | 0.71% | 5.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.12 | 0.11 | 0.11 | 0.13 | 0.10 | 0.12 | 0.04 | -0.05 | -0.00 | 0.05 | 0.09 | -0.07 | -0.10 | -0.05 | -0.02 | -0.09 | -0.03 | 0.06 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | -0.56 | -3.12 | 0.29 | -4.44 | 0.31 | -0.54 |
| 2013 | -0.11 | -1.20 | -4.12 | -0.55 | -5.89 | 0.14 | -0.68 |
| 2014 | 0.07 | 0.46 | -2.24 | -0.58 | -5.38 | 1.50 | 0.64 |
| 2015 | 1.21 | 2.50 | 1.31 | 2.44 | 0.37 | 1.30 | 0.97 |
| 2016 | -0.05 | -0.12 | -1.48 | -0.11 | -2.25 | -0.90 | -1.23 |
| 2017 | -0.22 | -1.94 | -4.38 | -0.65 | -4.51 | -2.66 | -3.45 |
| 2018 | 0.10 | 0.60 | -1.73 | 0.04 | -3.82 | 0.74 | -0.03 |
| 2019 | -0.58 | -1.29 | -2.85 | -1.59 | -4.32 | 0.53 | 0.02 |
| 2020 | 0.19 | 0.96 | 0.04 | 0.11 | -1.47 | 1.12 | 0.89 |
| 2021 | 0.03 | 1.11 | -0.60 | 0.29 | -2.53 | -0.01 | -0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.26

- Top 1% of name-days: 60% of the gross P&L (11% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.50% against 0.50%).
- Against the market: long side 0.68% a year (Sharpe 0.54), short side -0.19% (Sharpe -0.15; positive = its names lagged the market); long share 138%. Raw: long 8.56%, short -8.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -74% | -0.37% | -0.45 | 0.31 |
| mid | 83% | 0.41% | 0.45 | 0.33 |
| high | 91% | 0.45% | 0.45 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.038% | 7.7% | 1929 |
| MTDR@2012-02-02 | MTDR | -0.034% | -6.9% | 1677 |
| CTRN@2005-05-18 | CTRN | -0.033% | -6.7% | 2517 |
| GES@2004-01-02 | GES | -0.032% | -6.5% | 2517 |
| IGT@2004-01-02 | IGT | -0.032% | -6.4% | 2517 |
| PBF@2012-12-13 | PBF | 0.031% | 6.2% | 1658 |
| OMER@2009-10-08 | OMER | 0.026% | 5.3% | 1425 |
| PETD@2004-01-02 | PDCE | -0.026% | -5.3% | 2517 |
| DAR@2004-01-02 | DAR | 0.025% | 5.0% | 2517 |
| ATI@2004-01-02 | ATI | 0.024% | 4.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00088 | 171.6% | 0.1502% | 3.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00125 | 108.0% | 0.1350% | 2.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00098 | 134.8% | -0.1327% | -2.7% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00147 | 87.0% | 0.1275% | 2.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00091 | 130.0% | -0.1181% | -2.4% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00184 | -61.3% | -0.1128% | -2.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00099 | 112.2% | -0.1114% | -2.2% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00129 | -86.4% | 0.1114% | 2.2% | yes |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00120 | 84.2% | -0.1013% | -2.0% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | -0.00142 | 69.2% | -0.0979% | -2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.09

- Top 1% of name-days: -68% of the gross P&L (11% of the absolute contributions); top 10 names: -26%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.22% against 0.17%).
- Against the market: long side 0.61% a year (Sharpe 0.49), short side -0.44% (Sharpe -0.34; positive = its names lagged the market); long share 348%. Raw: long 8.49%, short -8.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -204% | -0.35% | -0.43 | 0.31 |
| mid | 132% | 0.23% | 0.25 | 0.33 |
| high | 171% | 0.29% | 0.29 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.040% | 23.1% | 1929 |
| IGT@2004-01-02 | IGT | -0.033% | -19.4% | 2517 |
| PBF@2012-12-13 | PBF | 0.029% | 16.9% | 1658 |
| WLL@2004-01-02 | WLL | -0.028% | -16.3% | 2077 |
| CTRN@2005-05-18 | CTRN | -0.027% | -15.6% | 2517 |
| MTDR@2012-02-02 | MTDR | -0.027% | -15.6% | 1677 |
| UAUA@2006-02-02 | UAL | 0.027% | 15.4% | 2517 |
| AXK@2004-01-02 | AXDX | -0.026% | -14.9% | 983 |
| OMER@2009-10-08 | OMER | 0.024% | 14.0% | 1425 |
| GES@2004-01-02 | GES | -0.023% | -13.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00088 | 230.9% | -0.2034% | -11.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00083 | 171.6% | 0.1429% | 8.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00097 | 130.0% | -0.1259% | -7.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00110 | 112.2% | -0.1229% | -7.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00128 | 92.7% | -0.1188% | -6.9% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00137 | -86.4% | 0.1185% | 6.9% | yes |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00087 | 134.8% | -0.1170% | -6.8% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00179 | -61.3% | -0.1094% | -6.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00116 | 87.0% | 0.1006% | 5.9% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00119 | 84.2% | -0.1006% | -5.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.08 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **24,754**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
