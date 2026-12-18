# r2_ma16_foreign_overnight_gap__c2

Foreign overnight gap: the move a stock's within-industry exposures to market-purged country ETF returns imply from today's overnight country-ETF moves (the foreign sessions), the part not in its own open: close form over t-2 .. t-1, orthogonal to the stock's residual return over the same sessions.

Family MA, catalogue idea MA16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.11** |
| Sharpe, gross, unsmoothed | 1.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.12 / 1.12 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.11 / 1.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 37% / 11% / 17% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 1.01 |
| IC t-stat (Newey-West, 10 lags) | 3.18 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 3.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.32 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.65 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.55 |
| Sharpe, net, traded one session later | -0.78 |
| Sharpe, net of the cost model ($100M) | -2.02 |
| annual return, net of 5 bps | -1.18% |
| daily turnover | 13.5% |
| cost-model cost a year | 4.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.92% / -0.14% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.11 | 0.47 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.11 | 0.47 |
| residual Sharpe after momentum and reversal | 1.12 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 1.11 | 0.46 |
| rank IC x 100 | 0.27 | 0.18 |
| IC t-stat | 3.18 | 1.49 |
| P&L t-stat, gross, unsmoothed | 3.32 | 1.38 |
| Sharpe, gross, best-net half-life | 0.43 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.65 | -0.55 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.11 | **1.12** | 0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 1.11 | 1.12 | 0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.19 | 0.10 | -0.01 | 0.01 | -0.04 | 0.37 | 0.13 | 0.22 | 0.06 | -0.17 | -0.27 | -0.22 | -0.23 | 0.14 | 0.21 | -0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.55 | 1.11 | -10.06% | 11.47% | 91.1% |
| 2 | -4.33 | 0.70 | -6.78% | 7.61% | 60.4% |
| 5 | -2.69 | 0.74 | -4.31% | 5.24% | 41.6% |
| 10 | -1.89 | 0.59 | -3.08% | 3.79% | 30.1% |
| 20 | -1.33 | 0.44 | -2.25% | 2.74% | 21.8% |
| 40 | -0.89 | 0.40 | -1.55% | 2.01% | 16.0% |
| 60 | -0.65 | 0.43 | -1.18% | 1.70% | 13.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.04 | 0.01 | 0.04 | -0.01 | 0.10 | 0.11 | 0.19 | 0.19 | -0.01 | 0.02 | -0.05 | -0.15 | 0.11 | 0.12 | 0.02 | -0.02 | -0.01 | 0.04 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 0.49 | -10.52 | 0.49 | -10.52 | -0.16 | -1.51 |
| 2013 | -0.06 | -0.51 | -12.94 | -0.51 | -12.94 | -0.15 | -1.37 |
| 2014 | 0.28 | 1.18 | -9.62 | 1.18 | -9.62 | -0.12 | -1.55 |
| 2015 | 0.23 | 0.57 | -7.27 | 0.57 | -7.27 | 2.41 | 1.57 |
| 2016 | 0.05 | -0.05 | -6.38 | -0.05 | -6.38 | -1.30 | -2.56 |
| 2017 | 0.38 | 1.43 | -7.51 | 1.43 | -7.51 | -1.95 | -4.13 |
| 2018 | 0.17 | 0.84 | -8.06 | 0.84 | -8.06 | 1.36 | -0.07 |
| 2019 | 0.68 | 2.07 | -5.93 | 2.07 | -5.93 | -1.55 | -3.30 |
| 2020 | 0.58 | 2.63 | -2.22 | 2.63 | -2.22 | 2.15 | 1.56 |
| 2021 | 0.13 | 1.41 | -5.25 | 1.41 | -5.25 | 0.70 | -0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.11

- Top 1% of name-days: 37% of the gross P&L (11% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 1.11 (return a year 1.63% against 1.66%).
- Against the market: long side 1.54% a year (Sharpe 1.33), short side 0.12% (Sharpe 0.10; positive = its names lagged the market); long share 93%. Raw: long 9.42%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.57% | 0.67 | 0.30 |
| mid | 49% | 0.82% | 1.06 | 0.32 |
| high | 16% | 0.27% | 0.32 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DY@2004-01-02 | DY | 0.035% | 2.1% | 2517 |
| NBL@2004-01-02 |  | 0.034% | 2.0% | 2206 |
| CVI@2007-10-23 | CVI | 0.031% | 1.9% | 2517 |
| SGMO@2004-01-02 | SGMO | 0.030% | 1.8% | 1890 |
| MGNX@2013-10-10 | MGNX | 0.030% | 1.8% | 1425 |
| LE@2014-04-07 | LE | 0.028% | 1.7% | 1383 |
| CCw@2015-06-19 | CC | 0.027% | 1.6% | 1068 |
| PBF@2012-12-13 | PBF | 0.025% | 1.5% | 1658 |
| GCO@2004-01-02 | GCO | 0.022% | 1.3% | 2517 |
| CCL@2004-01-02 | CCL | 0.021% | 1.3% | 1653 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00117 | 171.6% | -0.2011% | -1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00080 | 230.9% | 0.1836% | 1.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00093 | 172.2% | 0.1609% | 1.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00119 | 134.8% | -0.1600% | -1.0% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00104 | -89.9% | 0.0938% | 0.6% | yes |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | -0.00128 | 69.6% | -0.0894% | -0.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00077 | 112.4% | -0.0866% | -0.5% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00095 | 89.7% | 0.0851% | 0.5% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | 0.00123 | 69.1% | 0.0848% | 0.5% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.00121 | -69.2% | -0.0834% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.35 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **34,456**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
