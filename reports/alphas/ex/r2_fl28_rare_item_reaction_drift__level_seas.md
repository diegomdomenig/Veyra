# r2_fl28_rare_item_reaction_drift__level_seas

FL28 rarity level: u - 0.5 summed over non-earnings 8-Ks (no reaction), u the rank of the filing's item surprisal for the firm among the prior 231 sessions' filings; items filed about one or two years before count as routine; held sessions t0+1 .. t0+10.

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.76 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.76 / 0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 134% / 19% / 12% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.07 |
| IC t-stat (Newey-West, 10 lags) | 0.21 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 76% |
| event IC (scored names only), mean / t-stat | 0.0026 / 2.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.48 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.80 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.72 |
| annual return, net of 5 bps | -0.16% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.01% / 0.61% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.83 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.76 | 0.83 |
| residual Sharpe after momentum and reversal | 0.76 | 0.88 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.82 |
| rank IC x 100 | 0.02 | -0.00 |
| IC t-stat | 0.21 | -0.05 |
| P&L t-stat, gross, unsmoothed | 2.48 | 2.76 |
| Sharpe, gross, best-net half-life | 0.48 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.76 | **0.76** | -0.00 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.76 | 0.76 | -0.00 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.12 | -0.07 | 0.06 | -0.01 | -0.08 | 0.12 | 0.06 | 0.15 | 0.06 | -0.09 | -0.13 | 0.02 | -0.11 | 0.05 | 0.07 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.80 | 0.76 | -2.37% | 3.12% | 24.8% |
| 2 | -1.57 | 0.41 | -1.99% | 2.26% | 18.0% |
| 5 | -1.52 | 0.12 | -1.83% | 1.72% | 13.7% |
| 10 | -1.33 | -0.03 | -1.53% | 1.24% | 9.8% |
| 20 | -0.95 | 0.02 | -1.08% | 0.84% | 6.7% |
| 40 | -0.44 | 0.28 | -0.51% | 0.58% | 4.6% |
| 60 | -0.14 | 0.48 | -0.16% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | -0.04 | -0.08 | -0.06 | -0.03 | 0.01 | 0.01 | -0.03 | -0.02 | -0.07 | -0.06 | -0.03 | 0.00 | -0.01 | 0.03 | 0.02 | 0.03 | -0.01 | -0.06 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.14 | -0.83 | -3.79 | -0.83 | -3.79 | -0.95 | -1.71 |
| 2013 | 0.11 | 1.25 | -1.79 | 1.25 | -1.79 | 0.35 | -0.43 |
| 2014 | 0.60 | 1.54 | -1.67 | 1.54 | -1.67 | 0.44 | -0.24 |
| 2015 | -0.24 | 0.60 | -2.21 | 0.60 | -2.21 | 2.12 | 1.57 |
| 2016 | -0.05 | 1.36 | -1.23 | 1.36 | -1.23 | -0.05 | -0.70 |
| 2017 | 0.02 | 0.62 | -2.15 | 0.62 | -2.15 | -0.69 | -1.41 |
| 2018 | -0.01 | 1.00 | -1.68 | 1.00 | -1.68 | 2.00 | 1.34 |
| 2019 | -0.11 | 0.94 | -1.64 | 0.94 | -1.64 | -0.26 | -0.88 |
| 2020 | -0.25 | 0.03 | -1.78 | 0.03 | -1.78 | 0.72 | 0.16 |
| 2021 | 0.26 | 1.42 | -0.81 | 1.42 | -0.81 | 0.48 | -0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.76

- Top 1% of name-days: 134% of the gross P&L (19% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 0.95% against 1.00%).
- Against the market: long side 0.22% a year (Sharpe 0.19), short side 0.84% (Sharpe 0.77; positive = its names lagged the market); long share 20%. Raw: long 8.03%, short -7.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.21% | 0.25 | 0.31 |
| mid | 30% | 0.30% | 0.33 | 0.32 |
| high | 48% | 0.49% | 0.61 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.080% | 7.9% | 2285 |
| BLUE@2013-06-19 | BLUE | 0.052% | 5.2% | 1868 |
| AXSM@2015-11-19 | AXSM | -0.052% | -5.2% | 695 |
| NAV@2004-01-02 |  | -0.051% | -5.1% | 2411 |
| PBYI@2012-10-19 | PBYI | 0.047% | 4.7% | 1951 |
| RUTH@2005-08-09 | RUTH | 0.047% | 4.7% | 756 |
| JBX@2004-01-02 | JACK | -0.044% | -4.4% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.041% | 4.1% | 1911 |
| PATK@2004-01-02 | PATK | -0.040% | -4.0% | 1491 |
| ACTG@2004-01-02 | ACTG | 0.039% | 3.9% | 1007 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00142 | 230.9% | -0.3269% | -3.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00179 | 172.2% | 0.3081% | 3.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00204 | 130.4% | 0.2655% | 2.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00186 | 134.8% | 0.2509% | 2.5% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00232 | 103.9% | 0.2415% | 2.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00218 | 92.7% | 0.2024% | 2.0% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | -0.00237 | -69.4% | 0.1642% | 1.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00186 | 87.7% | 0.1633% | 1.6% |  |
| 2021-01-13 | GME@2004-01-02 | GME | 0.00281 | 57.4% | 0.1611% | 1.6% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00197 | -81.2% | -0.1597% | -1.6% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | -0.06 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **24,306**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
