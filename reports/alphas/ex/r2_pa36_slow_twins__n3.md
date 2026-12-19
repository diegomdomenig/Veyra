# r2_pa36_slow_twins__n3

PA36 with the gap summed over 3 sessions.

Family PX-A, catalogue idea PA36; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.27** |
| Sharpe, gross, unsmoothed | 1.27 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.07 / 1.07 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.31 / 1.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 46% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 0.87 |
| IC t-stat (Newey-West, 10 lags) | 2.43 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0030 / 2.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.15 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.89 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -1.07 |
| annual return, net of 5 bps | 0.09% |
| daily turnover | 13.1% |
| cost-model cost a year | 4.47% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / 1.21% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 45% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.27 | 1.00 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.27 | 1.00 |
| residual Sharpe after momentum and reversal | 1.07 | 0.77 |
| Sharpe, gross, returns clipped at ±30% | 1.31 | 1.03 |
| rank IC x 100 | 0.30 | 0.32 |
| IC t-stat | 2.43 | 2.18 |
| P&L t-stat, gross, unsmoothed | 3.15 | 2.75 |
| Sharpe, gross, best-net half-life | 0.78 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.04 |
| best-net half-life | 40 | 40 |
| style R² | 0.56 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.27 | **1.07** | -0.01 | 0.53 | 0.63 |
| unsmoothed (h0) | 1.27 | 1.07 | -0.01 | 0.53 | 0.63 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.25 | -0.05 | -0.08 | 0.07 | 0.15 | -0.59 | -0.34 | -0.18 | -0.29 | 0.26 | 0.31 | 0.21 | 0.21 | -0.14 | 0.56 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.89 | 1.27 | -7.14% | 10.04% | 79.6% |
| 2 | -1.07 | 1.23 | -2.85% | 5.86% | 46.5% |
| 5 | -0.49 | 1.23 | -1.25% | 4.18% | 33.2% |
| 10 | -0.29 | 1.09 | -0.74% | 3.20% | 25.4% |
| 20 | -0.09 | 0.96 | -0.22% | 2.35% | 18.6% |
| 40 | 0.04 | 0.78 | 0.09% | 1.65% | 13.1% |
| 60 | 0.01 | 0.62 | 0.04% | 1.35% | 10.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.21 | 0.10 | 0.03 | 0.12 | 0.20 | 0.01 | -0.04 | -0.05 | 0.12 | 0.16 | 0.02 | -0.03 | -0.08 | -0.06 | 0.04 | -0.01 | -0.09 | -0.20 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.99 | 3.43 | -3.58 | 3.43 | -3.58 | 2.81 | 1.76 |
| 2013 | 0.54 | 2.47 | -6.33 | 2.47 | -6.33 | 0.12 | -1.03 |
| 2014 | 0.06 | -0.11 | -6.23 | -0.11 | -6.23 | 0.30 | -0.73 |
| 2015 | 0.58 | 0.97 | -4.54 | 0.97 | -4.54 | -1.05 | -1.75 |
| 2016 | -0.24 | -0.13 | -5.13 | -0.13 | -5.13 | 0.91 | -0.02 |
| 2017 | 0.43 | 2.43 | -5.09 | 2.43 | -5.09 | 1.58 | 0.54 |
| 2018 | 0.10 | 1.14 | -5.14 | 1.14 | -5.14 | -0.64 | -1.48 |
| 2019 | -0.18 | -0.25 | -7.02 | -0.25 | -7.02 | 2.11 | 1.17 |
| 2020 | 0.95 | 2.80 | 0.92 | 2.80 | 0.92 | 1.83 | 1.40 |
| 2021 | -0.19 | 0.56 | -2.98 | 0.56 | -2.98 | 0.12 | -0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.27

- Top 1% of name-days: 46% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.31 (return a year 3.16% against 3.14%).
- Against the market: long side 0.83% a year (Sharpe 0.41), short side 2.33% (Sharpe 1.13; positive = its names lagged the market); long share 26%. Raw: long 8.70%, short -5.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.94% | 0.96 | 0.22 |
| mid | 37% | 1.18% | 1.04 | 0.31 |
| high | 33% | 1.03% | 0.71 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SLCA@2012-02-01 | SLCA | 0.067% | 2.1% | 1232 |
| CVI@2007-10-23 | CVI | -0.059% | -1.9% | 2262 |
| FSLR@2006-11-17 | FSLR | -0.058% | -1.8% | 2139 |
| CWEI@2004-01-02 |  | -0.056% | -1.8% | 897 |
| BZH@2004-01-02 | BZH | 0.051% | 1.6% | 2199 |
| ERF@2004-01-02 | ERF | -0.048% | -1.5% | 1545 |
| BTE@2006-03-27 | BTE | -0.046% | -1.4% | 835 |
| PDC@2004-01-05 | PES | 0.043% | 1.4% | 695 |
| PTEN@2004-01-02 | PTEN | 0.043% | 1.4% | 2062 |
| BAS@2005-12-09 | BAS | 0.043% | 1.4% | 1191 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00206 | 146.0% | 0.3013% | 1.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00209 | 119.6% | 0.2496% | 0.8% |  |
| 2020-04-06 | SSP@2004-01-02 | SSP | 0.00544 | 35.1% | 0.1910% | 0.6% |  |
| 2020-03-19 | BYD@2004-01-02 | BYD | -0.00426 | 43.0% | -0.1831% | -0.6% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00238 | 71.5% | 0.1704% | 0.5% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00333 | 47.2% | -0.1573% | -0.5% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | -0.00192 | -78.8% | 0.1512% | 0.5% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | -0.00270 | 55.9% | -0.1512% | -0.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00162 | 92.6% | 0.1500% | 0.5% |  |
| 2019-09-16 | SEMG@2010-11-11 | SEMG | -0.00237 | 60.5% | -0.1435% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.25 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **77,520**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
