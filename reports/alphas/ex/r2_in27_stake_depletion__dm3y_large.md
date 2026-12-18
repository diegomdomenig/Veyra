# r2_in27_stake_depletion__dm3y_large

IN27: how much of their stakes insiders sold over the year. DEP = shares sold (code S, plans and exercise-linked sales included, sell-to-cover excluded) by officers and directors who are people on the roster with a known stake, with K in the last W sessions, over the sum of (stake + those sales); stake = the latest shares after of each common-stock account reported on a Form 3/4/5 in the last 400 days, split-adjusted; score -(DEP - its own mean over the trailing 3 years, sampled every 21 sessions at lags 0 .. 693, at least 24 samples), W = 252 sessions; the more liquid half of the universe only (63-session dollar volume through t-1).

Family IN, catalogue idea IN27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.02** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.37 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.02 / -0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 2240% / 13% / -294% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.77 |
| IC t-stat (Newey-West, 10 lags) | -2.44 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0026 / -2.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.09 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.29 |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | -0.48% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / -0.44% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.02 | 0.25 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | -0.03 | 0.21 |
| residual Sharpe after momentum and reversal | 0.37 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | -0.02 | 0.23 |
| rank IC x 100 | -0.14 | -0.11 |
| IC t-stat | -2.44 | -1.64 |
| P&L t-stat, gross, unsmoothed | -0.09 | 0.68 |
| Sharpe, gross, best-net half-life | 0.02 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | 0.03 |
| best-net half-life | 40 | 60 |
| style R² | 0.44 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.02 | **0.37** | -0.24 | -0.01 | 0.41 |
| unsmoothed (h0) | -0.03 | 0.41 | -0.27 | -0.03 | 0.49 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.08 | -0.21 | 0.01 | 0.03 | -0.03 | -0.63 | 0.05 | -0.33 | -0.03 | 0.25 | 0.25 | 0.26 | 0.24 | -0.30 | 0.44 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.49 | -0.03 | -0.86% | 0.56% | 4.5% |
| 2 | -0.40 | -0.03 | -0.70% | 0.39% | 3.1% |
| 5 | -0.37 | -0.04 | -0.66% | 0.34% | 2.7% |
| 10 | -0.36 | -0.03 | -0.62% | 0.31% | 2.5% |
| 20 | -0.32 | -0.01 | -0.54% | 0.28% | 2.3% |
| 40 | -0.29 | 0.02 | -0.48% | 0.26% | 2.1% |
| 60 | -0.30 | 0.01 | -0.49% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.15 | -0.14 | -0.13 | -0.13 | -0.13 | -0.13 | -0.13 | -0.12 | -0.13 | -0.13 | -0.14 | -0.13 | -0.14 | -0.14 | -0.14 | -0.14 | -0.15 | -0.15 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | 0.95 | 0.56 | 0.76 | 0.18 | 0.95 | 0.56 |
| 2013 | -0.12 | 0.23 | -0.14 | -0.03 | -0.64 | 0.23 | -0.14 |
| 2014 | -0.14 | -0.59 | -1.01 | -0.50 | -1.16 | -0.59 | -1.01 |
| 2015 | -0.28 | -0.51 | -0.80 | -0.29 | -0.73 | -0.51 | -0.80 |
| 2016 | -0.01 | 0.52 | 0.21 | 0.39 | -0.15 | 0.52 | 0.21 |
| 2017 | -0.27 | -0.38 | -0.80 | -0.60 | -1.25 | -0.38 | -0.80 |
| 2018 | -0.23 | -0.06 | -0.39 | 0.37 | -0.15 | -0.06 | -0.39 |
| 2019 | 0.09 | 0.93 | 0.61 | 0.32 | -0.11 | 0.93 | 0.61 |
| 2020 | -0.28 | -0.75 | -1.00 | -0.19 | -0.49 | -0.75 | -1.00 |
| 2021 | -0.05 | 0.20 | -0.04 | -0.36 | -0.75 | 0.20 | -0.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.02

- Top 1% of name-days: 2240% of the gross P&L (13% of the absolute contributions); top 10 names: -294%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.04% against 0.03%).
- Against the market: long side 0.47% a year (Sharpe 0.28), short side -0.44% (Sharpe -0.21; positive = its names lagged the market); long share 1375%. Raw: long 8.33%, short -8.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.02% | 0.25 | 0.00 |
| mid | -855% | -0.27% | -0.29 | 0.33 |
| high | 904% | 0.28% | 0.23 | 0.67 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | 0.069% | 220.4% | 2517 |
| OAS@2010-06-17 | OAS | -0.057% | -181.0% | 1814 |
| COUP@2016-10-06 | COUP | -0.056% | -179.0% | 835 |
| VEEV@2013-10-16 | VEEV | 0.053% | 169.3% | 1497 |
| CVNA@2017-04-28 | CVNA | -0.051% | -162.7% | 695 |
| SOLR@2008-07-24 |  | 0.049% | 157.8% | 474 |
| TSLA@2010-06-29 | TSLA | -0.049% | -154.8% | 2416 |
| NVAX@2004-01-02 | NVAX | -0.048% | -154.4% | 907 |
| PLUG@2004-01-02 | PLUG | -0.044% | -141.6% | 440 |
| FD@2004-01-02 | M | 0.041% | 131.7% | 2496 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00231 | 97.6% | 0.2255% | 72.0% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00256 | -86.4% | 0.2214% | 70.7% | yes |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00071 | 295.4% | 0.2088% | 66.7% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00225 | 71.9% | 0.1617% | 51.6% |  |
| 2016-05-16 | ANAC@2010-11-24 | ANAC | -0.00264 | 57.2% | -0.1512% | -48.3% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | -0.00256 | 56.9% | -0.1459% | -46.6% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00167 | -84.5% | 0.1413% | 45.1% | yes |
| 2021-03-09 | ACAD@2004-05-27 | ACAD | 0.00285 | -45.3% | -0.1291% | -41.2% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00165 | 76.6% | 0.1264% | 40.4% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | -0.00185 | 67.6% | -0.1249% | -39.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.03

- Top 1% of name-days: -1500% of the gross P&L (11% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.02% against -0.05%).
- Against the market: long side 0.29% a year (Sharpe 0.16), short side -0.34% (Sharpe -0.15; positive = its names lagged the market); long share -624%. Raw: long 8.16%, short -8.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | 0.00% | n/a | 0.00 |
| mid | 337% | -0.17% | -0.17 | 0.32 |
| high | -237% | 0.12% | 0.09 | 0.68 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.060% | 120.9% | 906 |
| VRX@2004-01-02 | BHC | 0.053% | -107.1% | 2517 |
| SOLR@2008-07-24 |  | 0.053% | -105.8% | 390 |
| VEEV@2013-10-16 | VEEV | 0.051% | -101.4% | 1485 |
| ETSY@2015-04-16 | ETSY | -0.049% | 97.8% | 1081 |
| CVNA@2017-04-28 | CVNA | -0.048% | 95.8% | 695 |
| COUP@2016-10-06 | COUP | -0.047% | 94.9% | 835 |
| OAS@2010-06-17 | OAS | -0.046% | 91.7% | 1814 |
| OPHT@2013-09-25 | OPHT | 0.042% | -83.8% | 181 |
| CGNX@2004-01-02 | CGNX | 0.042% | -83.2% | 1425 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00286 | -86.4% | 0.2471% | -49.6% | yes |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00207 | 97.6% | 0.2022% | -40.6% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00231 | -84.5% | 0.1951% | -39.2% | yes |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00174 | 108.0% | -0.1885% | 37.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00123 | 134.8% | -0.1658% | 33.3% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00203 | 77.5% | 0.1577% | -31.7% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | -0.00214 | 69.2% | -0.1482% | 29.7% |  |
| 2016-05-16 | ANAC@2010-11-24 | ANAC | -0.00256 | 57.2% | -0.1465% | 29.4% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00198 | 71.9% | 0.1422% | -28.5% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | 0.00215 | 65.5% | 0.1406% | -28.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | -0.20 | -0.20 |

## Trials

Trials in this window, every evaluation counted: **65,578**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
