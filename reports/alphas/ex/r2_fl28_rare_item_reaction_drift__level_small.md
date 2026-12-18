# r2_fl28_rare_item_reaction_drift__level_small

FL28 rarity level: u - 0.5 summed over non-earnings 8-Ks (no reaction), u the rank of the filing's item surprisal for the firm among the prior 231 sessions' filings; held sessions t0+1 .. t0+10; the less liquid half only (63-session dollar-volume rank through t-1; names outside neutral).

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.48 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.47 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 18% / 32% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.24 |
| IC t-stat (Newey-West, 10 lags) | 0.85 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 78% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.55 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.36 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -1.06 |
| annual return, net of 5 bps | -0.35% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.26% / 0.20% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.49 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.47 | 0.49 |
| residual Sharpe after momentum and reversal | 0.48 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.50 |
| rank IC x 100 | 0.07 | 0.11 |
| IC t-stat | 0.85 | 1.29 |
| P&L t-stat, gross, unsmoothed | 1.55 | 1.63 |
| Sharpe, gross, best-net half-life | 0.25 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.47 | **0.48** | 0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.47 | 0.48 | 0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.09 | -0.10 | 0.01 | 0.05 | -0.15 | 0.03 | 0.05 | 0.05 | 0.08 | -0.06 | -0.01 | 0.08 | -0.05 | -0.01 | 0.05 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.36 | 0.47 | -2.71% | 3.39% | 26.9% |
| 2 | -1.27 | 0.12 | -2.42% | 2.39% | 19.0% |
| 5 | -1.23 | -0.07 | -2.19% | 1.81% | 14.4% |
| 10 | -1.02 | -0.11 | -1.74% | 1.31% | 10.4% |
| 20 | -0.73 | -0.04 | -1.21% | 0.90% | 7.1% |
| 40 | -0.40 | 0.13 | -0.66% | 0.62% | 5.0% |
| 60 | -0.21 | 0.25 | -0.35% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.08 | 0.01 | -0.01 | -0.01 | -0.05 | 0.02 | -0.06 | -0.07 | -0.06 | -0.03 | 0.00 | -0.00 | -0.06 | -0.08 | -0.06 | 0.03 | 0.07 | 0.04 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | -0.56 | -2.64 | -0.56 | -2.64 | -0.03 | -0.56 |
| 2013 | 0.03 | 1.29 | -0.95 | 1.29 | -0.95 | 1.15 | 0.56 |
| 2014 | 0.35 | 0.31 | -1.92 | 0.31 | -1.92 | -0.80 | -1.28 |
| 2015 | 0.11 | 1.64 | -0.35 | 1.64 | -0.35 | 1.84 | 1.44 |
| 2016 | -0.13 | -0.27 | -1.93 | -0.27 | -1.93 | -0.32 | -0.78 |
| 2017 | -0.43 | -0.38 | -2.30 | -0.38 | -2.30 | -1.10 | -1.62 |
| 2018 | 0.07 | 0.17 | -1.52 | 0.17 | -1.52 | 1.09 | 0.64 |
| 2019 | 0.25 | 0.87 | -0.77 | 0.87 | -0.77 | -0.78 | -1.20 |
| 2020 | 0.06 | 0.40 | -1.04 | 0.40 | -1.04 | 0.56 | 0.13 |
| 2021 | 0.44 | 1.51 | -0.51 | 1.51 | -0.51 | 0.64 | 0.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.47

- Top 1% of name-days: 66% of the gross P&L (18% of the absolute contributions); top 10 names: 32%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 0.88% against 0.94%).
- Against the market: long side 0.40% a year (Sharpe 0.17), short side 0.55% (Sharpe 0.23; positive = its names lagged the market); long share 42%. Raw: long 8.26%, short -7.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 103% | 0.96% | 0.57 | 0.65 |
| mid | -3% | -0.02% | -0.02 | 0.35 |
| high | -0% | -0.00% | -0.31 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ACTG@2004-01-02 | ACTG | 0.081% | 8.7% | 943 |
| VVI@2004-01-02 | VVI | 0.077% | 8.3% | 2517 |
| OLG@2004-01-02 | BRS | 0.075% | 8.1% | 1730 |
| NAV@2004-01-02 |  | -0.075% | -8.0% | 1461 |
| RUTH@2005-08-09 | RUTH | 0.073% | 7.8% | 755 |
| DVAX@2004-02-19 | DVAX | 0.070% | 7.5% | 776 |
| ZGNX@2010-11-23 | ZGNX | 0.068% | 7.3% | 1315 |
| PATK@2004-01-02 | PATK | -0.067% | -7.2% | 1490 |
| CWEI@2004-01-02 | CWEI | 0.066% | 7.0% | 1187 |
| DBD@2004-01-02 | DBD | -0.065% | -7.0% | 1363 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00299 | 230.9% | -0.6905% | -7.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00392 | 172.2% | 0.6744% | 7.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00438 | 130.4% | 0.5712% | 6.1% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00493 | 103.9% | 0.5120% | 5.5% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00529 | 81.4% | -0.4307% | -4.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00448 | 87.7% | 0.3931% | 4.2% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00388 | 96.0% | -0.3721% | -4.0% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00422 | -85.4% | 0.3603% | 3.9% | yes |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | -0.00482 | -69.4% | 0.3347% | 3.6% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00409 | -81.2% | 0.3324% | 3.6% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | -0.09 | 0.56 |

## Trials

Trials in this window, every evaluation counted: **24,460**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
