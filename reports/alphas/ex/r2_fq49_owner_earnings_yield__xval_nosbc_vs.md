# r2_fq49_owner_earnings_yield__xval_nosbc_vs

__xval_nosbc sized by inverse volatility.

Family FU-Q, catalogue idea FQ49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.91 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.72 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -16% / 11% / 7% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 1.12 |
| IC t-stat (Newey-West, 10 lags) | 3.19 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 3.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.91 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.20 |
| annual return, net of 5 bps | 0.40% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.86% / 0.34% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 69% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.62 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.66 | 0.62 |
| residual Sharpe after momentum and reversal | 0.91 | 0.80 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.68 |
| rank IC x 100 | 0.36 | 0.46 |
| IC t-stat | 3.19 | 3.57 |
| P&L t-stat, gross, unsmoothed | 1.91 | 1.78 |
| Sharpe, gross, best-net half-life | 0.66 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.25 |
| best-net half-life | 0 | 0 |
| style R² | 0.48 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.66 | **0.91** | -0.16 | -0.01 | 0.16 |
| unsmoothed (h0) | 0.66 | 0.91 | -0.16 | -0.01 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.00 | -0.33 | -0.02 | 0.06 | -0.09 | -0.40 | 0.02 | -0.49 | 0.10 | 0.31 | 0.28 | 0.50 | 0.33 | -0.29 | 0.48 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.22 | 0.66 | 0.40% | 0.55% | 4.4% |
| 2 | 0.13 | 0.50 | 0.24% | 0.41% | 3.2% |
| 5 | 0.06 | 0.41 | 0.11% | 0.38% | 3.0% |
| 10 | 0.01 | 0.35 | 0.02% | 0.36% | 2.9% |
| 20 | -0.03 | 0.30 | -0.05% | 0.35% | 2.7% |
| 40 | -0.08 | 0.24 | -0.14% | 0.33% | 2.6% |
| 60 | -0.09 | 0.23 | -0.17% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.31 | 0.28 | 0.26 | 0.25 | 0.24 | 0.22 | 0.22 | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 | 0.19 | 0.18 | 0.18 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 0.33 | -0.36 | 0.33 | -0.36 | 0.33 | -0.36 |
| 2013 | 0.82 | 2.97 | 2.23 | 2.97 | 2.23 | 2.97 | 2.23 |
| 2014 | 1.13 | 2.66 | 1.99 | 2.66 | 1.99 | 2.66 | 1.99 |
| 2015 | 0.15 | 0.58 | 0.03 | 0.58 | 0.03 | 0.58 | 0.03 |
| 2016 | 1.04 | 3.20 | 2.70 | 3.20 | 2.70 | 3.20 | 2.70 |
| 2017 | 0.28 | -0.63 | -1.23 | -0.63 | -1.23 | -0.63 | -1.23 |
| 2018 | 0.41 | 0.96 | 0.44 | 0.96 | 0.44 | 0.96 | 0.44 |
| 2019 | -0.70 | -2.11 | -2.59 | -2.11 | -2.59 | -2.11 | -2.59 |
| 2020 | -0.88 | -1.38 | -1.67 | -1.38 | -1.67 | -1.38 | -1.67 |
| 2021 | 1.09 | 2.44 | 2.14 | 2.44 | 2.14 | 2.44 | 2.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.66

- Top 1% of name-days: -16% of the gross P&L (11% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.28% against 1.20%).
- Against the market: long side 0.86% a year (Sharpe 0.62), short side 0.34% (Sharpe 0.23; positive = its names lagged the market); long share 72%. Raw: long 8.74%, short -7.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.44% | 0.51 | 0.34 |
| mid | 24% | 0.29% | 0.31 | 0.31 |
| high | 40% | 0.48% | 0.59 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FTNT@2009-11-18 | FTNT | 0.043% | 3.6% | 2456 |
| WST@2004-01-02 | WST | -0.039% | -3.2% | 2517 |
| CWT@2004-01-02 | CWT | 0.039% | 3.2% | 2517 |
| LYV@2005-12-22 | LYV | 0.037% | 3.1% | 2479 |
| MOV@2004-01-02 | MOV | 0.037% | 3.1% | 2454 |
| CSGP@2004-01-02 | CSGP | -0.035% | -2.9% | 2480 |
| MED@2004-01-02 | MED | 0.035% | 2.9% | 2465 |
| FPL@2004-01-02 | NEE | 0.034% | 2.8% | 2064 |
| PCS@2007-04-19 | TMUS | -0.034% | -2.8% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.034% | -2.8% | 1471 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00076 | 230.9% | -0.1756% | -1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00092 | 171.6% | -0.1573% | -1.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00120 | 112.4% | -0.1350% | -1.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00102 | 124.5% | -0.1265% | -1.1% |  |
| 2018-10-22 | ARII@2006-01-20 | ARII | 0.00226 | 51.2% | 0.1157% | 1.0% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | -0.00155 | 71.5% | -0.1105% | -0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00051 | 193.5% | -0.0982% | -0.8% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00142 | 66.3% | 0.0939% | 0.8% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00147 | 62.9% | -0.0928% | -0.8% |  |
| 2014-02-10 | MGEE@2004-01-02 | MGEE | -0.00274 | -33.6% | 0.0921% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.31 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **60,048**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
