# r2_ma16_foreign_overnight_gap__k2

Foreign overnight gap: the move a stock's within-industry exposures to market-purged country ETF returns imply from today's overnight country-ETF moves (the foreign sessions), the part not in its own open: the foreign move from the close of t-2 to the open of t, orthogonal to the stock's residual move over the same span.

Family MA, catalogue idea MA16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.75 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.93 / 0.79 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.84 / 0.74 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 18% / 11% / 18% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.94 |
| IC t-stat (Newey-West, 10 lags) | 2.99 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 2.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.48 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.76 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.42 |
| Sharpe, net, traded one session later | -0.92 |
| Sharpe, net of the cost model ($100M) | -2.11 |
| annual return, net of 5 bps | -1.35% |
| daily turnover | 13.0% |
| cost-model cost a year | 4.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / -0.29% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.72 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.75 | 0.72 |
| residual Sharpe after momentum and reversal | 0.93 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.71 |
| rank IC x 100 | 0.26 | 0.29 |
| IC t-stat | 2.99 | 2.35 |
| P&L t-stat, gross, unsmoothed | 2.48 | 2.29 |
| Sharpe, gross, best-net half-life | 0.30 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.76 | -0.71 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.82 | **0.93** | 0.02 | -0.07 | 0.03 |
| unsmoothed (h0) | 0.75 | 0.79 | 0.01 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.18 | 0.10 | -0.01 | 0.02 | -0.04 | 0.33 | 0.16 | 0.17 | 0.08 | -0.17 | -0.25 | -0.23 | -0.22 | 0.13 | 0.20 | -0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.49 | 0.75 | -11.77% | 12.67% | 100.5% |
| 2 | -4.42 | 0.82 | -7.05% | 8.09% | 64.2% |
| 5 | -2.77 | 0.76 | -4.52% | 5.51% | 43.7% |
| 10 | -1.94 | 0.59 | -3.22% | 3.95% | 31.4% |
| 20 | -1.48 | 0.33 | -2.48% | 2.79% | 22.1% |
| 40 | -1.04 | 0.25 | -1.80% | 1.98% | 15.7% |
| 60 | -0.76 | 0.30 | -1.35% | 1.64% | 13.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.22 | -0.03 | 0.03 | 0.01 | 0.02 | 0.17 | 0.02 | 0.18 | 0.08 | 0.01 | 0.09 | -0.10 | -0.15 | 0.10 | 0.07 | 0.04 | -0.04 | 0.06 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | -0.08 | -7.75 | 0.25 | -12.00 | -0.45 | -1.85 |
| 2013 | 0.17 | -0.64 | -9.01 | 0.61 | -12.73 | -0.00 | -1.60 |
| 2014 | 0.03 | 0.63 | -6.65 | 0.50 | -10.76 | 0.16 | -1.24 |
| 2015 | -0.12 | 0.71 | -4.72 | -0.41 | -8.93 | 1.92 | 0.99 |
| 2016 | 0.20 | -0.37 | -5.15 | 0.53 | -6.49 | -1.84 | -3.36 |
| 2017 | 0.28 | 1.04 | -5.54 | 0.92 | -9.05 | -2.38 | -4.10 |
| 2018 | 0.48 | 1.74 | -4.41 | 1.55 | -8.34 | 1.46 | 0.10 |
| 2019 | 1.41 | 2.14 | -3.06 | 3.49 | -4.80 | -1.25 | -2.74 |
| 2020 | -0.02 | 0.83 | -2.40 | 0.06 | -5.00 | 1.92 | 1.32 |
| 2021 | -0.00 | 1.77 | -2.72 | 0.64 | -6.28 | 0.73 | -0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.82

- Top 1% of name-days: 18% of the gross P&L (11% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 1.32% against 1.30%).
- Against the market: long side 1.31% a year (Sharpe 1.09), short side -0.02% (Sharpe -0.02; positive = its names lagged the market); long share 102%. Raw: long 9.19%, short -7.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.28% | 0.33 | 0.30 |
| mid | 45% | 0.59% | 0.68 | 0.32 |
| high | 33% | 0.43% | 0.50 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DAN@2008-02-01 | DAN | 0.036% | 2.7% | 2517 |
| CVI@2007-10-23 | CVI | 0.033% | 2.5% | 2517 |
| LAZ@2005-05-05 | LAZ | 0.030% | 2.3% | 2517 |
| WLL@2004-01-02 | WLL | -0.030% | -2.3% | 2077 |
| MGNX@2013-10-10 | MGNX | 0.028% | 2.2% | 1425 |
| HUN@2005-02-11 | HUN | 0.028% | 2.2% | 2517 |
| MTDR@2012-02-02 | MTDR | 0.028% | 2.1% | 1677 |
| NBL@2004-01-02 |  | 0.028% | 2.1% | 2209 |
| GCO@2004-01-02 | GCO | 0.027% | 2.1% | 2517 |
| AL@2011-04-19 | AL | 0.027% | 2.1% | 2139 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00092 | 230.9% | 0.2131% | 1.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00122 | 171.6% | -0.2091% | -1.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00092 | 172.2% | 0.1578% | 1.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00096 | 120.1% | -0.1149% | -0.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00077 | 146.0% | 0.1129% | 0.9% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | -0.00158 | 69.6% | -0.1097% | -0.8% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00170 | -64.1% | 0.1089% | 0.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00088 | 112.4% | -0.0992% | -0.8% |  |
| 2020-03-09 | TRGP@2010-12-07 | TRGP | -0.00172 | -52.9% | 0.0912% | 0.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00096 | 92.7% | -0.0886% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.75

- Top 1% of name-days: 6% of the gross P&L (11% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 1.11% against 1.14%).
- Against the market: long side 1.03% a year (Sharpe 0.88), short side 0.12% (Sharpe 0.10; positive = its names lagged the market); long share 90%. Raw: long 8.91%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.08% | 0.09 | 0.30 |
| mid | 47% | 0.54% | 0.66 | 0.32 |
| high | 46% | 0.52% | 0.61 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LAZ@2005-05-05 | LAZ | 0.035% | 3.1% | 2517 |
| HUN@2005-02-11 | HUN | 0.035% | 3.0% | 2517 |
| DAN@2008-02-01 | DAN | 0.033% | 2.9% | 2517 |
| VRTV@2014-07-02 | VRTV | -0.032% | -2.8% | 624 |
| REGI@2012-01-19 | REGI | -0.031% | -2.7% | 1782 |
| CVLT@2006-09-22 | CVLT | 0.029% | 2.6% | 2517 |
| RCL@2004-01-02 | RCL | 0.028% | 2.5% | 1652 |
| GCO@2004-01-02 | GCO | 0.028% | 2.4% | 2517 |
| AL@2011-04-19 | AL | 0.027% | 2.4% | 2139 |
| IMAX@2004-01-02 | IMAX | 0.026% | 2.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00111 | 171.6% | -0.1905% | -1.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00148 | 92.7% | -0.1376% | -1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00053 | 230.9% | 0.1221% | 1.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00069 | 172.2% | 0.1195% | 1.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00099 | 119.6% | 0.1190% | 1.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00082 | 120.1% | -0.0983% | -0.9% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00107 | -89.9% | 0.0964% | 0.8% | yes |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00095 | 95.2% | 0.0907% | 0.8% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00139 | -64.1% | 0.0893% | 0.8% |  |
| 2020-03-24 | CHEF@2011-07-28 | CHEF | -0.00159 | 55.2% | -0.0880% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.27 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **34,624**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
