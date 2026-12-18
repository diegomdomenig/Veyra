# r2_fq49_owner_earnings_yield__pos

The main score among firms with positive owner earnings only (others at 0).

Family FU-Q, catalogue idea FQ49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.06** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.29 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.07 / 0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -84% / 12% / -64% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.04 |
| IC t-stat (Newey-West, 10 lags) | -0.12 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.18 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -0.60% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.45% / -0.28% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.06 | 0.23 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.06 | 0.23 |
| residual Sharpe after momentum and reversal | 0.29 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.07 | 0.23 |
| rank IC x 100 | -0.02 | -0.02 |
| IC t-stat | -0.12 | -0.14 |
| P&L t-stat, gross, unsmoothed | 0.18 | 0.71 |
| Sharpe, gross, best-net half-life | 0.06 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | 0.01 |
| best-net half-life | 0 | 0 |
| style R² | 0.66 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.06 | **0.29** | -0.37 | 0.07 | 0.41 |
| unsmoothed (h0) | 0.06 | 0.29 | -0.37 | 0.07 | 0.41 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.15 | -0.27 | -0.08 | 0.05 | 0.01 | -0.60 | -0.08 | -0.52 | -0.03 | 0.44 | 0.42 | 0.49 | 0.37 | -0.33 | 0.66 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.22 | 0.06 | -0.60% | 0.51% | 4.1% |
| 2 | -0.31 | -0.08 | -0.82% | 0.36% | 2.8% |
| 5 | -0.39 | -0.17 | -1.04% | 0.32% | 2.5% |
| 10 | -0.45 | -0.25 | -1.22% | 0.30% | 2.4% |
| 20 | -0.52 | -0.32 | -1.39% | 0.28% | 2.2% |
| 40 | -0.57 | -0.38 | -1.54% | 0.26% | 2.1% |
| 60 | -0.59 | -0.40 | -1.61% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.06 | -0.08 | -0.10 | -0.11 | -0.13 | -0.13 | -0.14 | -0.16 | -0.16 | -0.16 | -0.17 | -0.17 | -0.18 | -0.18 | -0.19 | -0.20 | -0.21 | -0.21 | -0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 0.73 | 0.20 | 0.73 | 0.20 | 0.73 | 0.20 |
| 2013 | 0.84 | 2.20 | 1.69 | 2.20 | 1.69 | 2.20 | 1.69 |
| 2014 | 0.63 | 0.66 | 0.22 | 0.66 | 0.22 | 0.66 | 0.22 |
| 2015 | -0.29 | -0.73 | -1.05 | -0.73 | -1.05 | -0.73 | -1.05 |
| 2016 | 0.72 | 2.21 | 1.80 | 2.21 | 1.80 | 2.21 | 1.80 |
| 2017 | -0.29 | -1.70 | -2.09 | -1.70 | -2.09 | -1.70 | -2.09 |
| 2018 | -0.42 | -1.00 | -1.34 | -1.00 | -1.34 | -1.00 | -1.34 |
| 2019 | -0.72 | -0.48 | -0.75 | -0.48 | -0.75 | -0.48 | -0.75 |
| 2020 | -1.19 | -0.99 | -1.17 | -0.99 | -1.17 | -0.99 | -1.17 |
| 2021 | 0.42 | 1.46 | 1.26 | 1.46 | 1.26 | 1.46 | 1.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.06

- Top 1% of name-days: -84% of the gross P&L (12% of the absolute contributions); top 10 names: -64%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.18% against 0.17%).
- Against the market: long side 0.45% a year (Sharpe 0.24), short side -0.28% (Sharpe -0.20; positive = its names lagged the market); long share 269%. Raw: long 8.33%, short -8.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 94% | 0.16% | 0.16 | 0.32 |
| mid | -182% | -0.30% | -0.23 | 0.32 |
| high | 188% | 0.31% | 0.22 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | -0.057% | -34.3% | 859 |
| HEES@2006-01-31 | HEES | 0.054% | 32.5% | 2412 |
| MPWR@2004-11-19 | MPWR | -0.054% | -32.4% | 2361 |
| RGEN@2004-01-02 | RGEN | -0.050% | -30.2% | 1772 |
| OLG@2004-01-02 | BRS | 0.050% | 30.1% | 516 |
| TSLA@2010-06-29 | TSLA | -0.050% | -30.0% | 861 |
| BOOT@2014-10-30 | BOOT | -0.049% | -29.7% | 1318 |
| MOV@2004-01-02 | MOV | 0.049% | 29.6% | 2372 |
| CD@2004-01-02 | CAR | 0.048% | 28.9% | 2517 |
| AMZN@2004-01-02 | AMZN | -0.046% | -28.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.00231 | 124.5% | -0.2881% | -17.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00201 | 87.7% | 0.1763% | 10.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00123 | 134.8% | -0.1661% | -10.1% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00149 | 91.1% | 0.1360% | 8.2% |  |
| 2019-09-16 | SEMG@2010-11-11 | SEMG | -0.00220 | 60.5% | -0.1334% | -8.1% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | -0.00227 | -57.2% | 0.1296% | 7.9% |  |
| 2020-03-19 | IMAX@2004-01-02 | IMAX | 0.00218 | 59.3% | 0.1291% | 7.8% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00150 | 84.2% | -0.1262% | -7.7% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | -0.00187 | -67.2% | 0.1258% | 7.6% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00109 | 108.3% | 0.1184% | 7.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | -0.06 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **59,138**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
