# r2_fc6_sue_streak__frac

Track record, not a run: share of the last 8 quarters with a positive seasonal EPS surprise (public by the release, at least 6), minus 0.5; held 60 sessions.

Family FU-C, catalogue idea FC6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.38 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.62 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -75% / 12% / 23% |
| rank IC (1 session ahead), mean | 0.0052 |
| IC information ratio, annualised | 2.11 |
| IC t-stat (Newey-West, 10 lags) | 6.33 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 20% |
| event IC (scored names only), mean / t-stat | 0.0060 / 6.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.39 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.16 |
| annual return, net of 5 bps | 0.20% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.67% / 0.04% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.27 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.42 | 0.13 |
| residual Sharpe after momentum and reversal | 0.38 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.39 |
| rank IC x 100 | 0.52 | 0.67 |
| IC t-stat | 6.33 | 6.04 |
| P&L t-stat, gross, unsmoothed | 1.39 | 0.41 |
| Sharpe, gross, best-net half-life | 0.52 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.29 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.52 | **0.38** | 0.09 | 0.02 | 0.09 |
| unsmoothed (h0) | 0.42 | 0.21 | 0.14 | 0.04 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.03 | -0.01 | 0.06 | -0.01 | 0.02 | 0.28 | -0.08 | 0.39 | 0.02 | -0.15 | -0.21 | 0.13 | -0.19 | 0.22 | 0.29 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.33 | 0.42 | -0.48% | 0.85% | 6.8% |
| 2 | -0.30 | 0.22 | -0.43% | 0.50% | 4.0% |
| 5 | -0.20 | 0.23 | -0.29% | 0.37% | 2.9% |
| 10 | -0.05 | 0.33 | -0.07% | 0.29% | 2.3% |
| 20 | 0.00 | 0.37 | 0.00% | 0.26% | 2.1% |
| 40 | 0.08 | 0.45 | 0.10% | 0.26% | 2.0% |
| 60 | 0.15 | 0.52 | 0.20% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.52 | 0.49 | 0.48 | 0.46 | 0.43 | 0.44 | 0.45 | 0.45 | 0.44 | 0.42 | 0.42 | 0.44 | 0.44 | 0.45 | 0.44 | 0.43 | 0.43 | 0.42 | 0.41 | 0.40 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.51 | -0.54 | -0.93 | -0.17 | -1.09 | -0.54 | -0.93 |
| 2013 | 0.56 | 0.30 | -0.18 | -0.31 | -1.42 | 0.30 | -0.18 |
| 2014 | 0.38 | 0.99 | 0.56 | 0.70 | -0.33 | 0.99 | 0.56 |
| 2015 | 1.00 | 1.89 | 1.49 | 1.99 | 1.14 | 1.89 | 1.49 |
| 2016 | 0.15 | -0.51 | -0.87 | -0.55 | -1.28 | -0.51 | -0.87 |
| 2017 | 1.05 | 1.13 | 0.74 | 1.27 | 0.42 | 1.13 | 0.74 |
| 2018 | 0.26 | 1.00 | 0.60 | 0.31 | -0.58 | 1.00 | 0.60 |
| 2019 | 0.31 | 0.07 | -0.32 | -0.23 | -1.11 | 0.07 | -0.32 |
| 2020 | 0.01 | -0.37 | -0.72 | -0.66 | -1.17 | -0.37 | -0.72 |
| 2021 | 0.93 | 1.53 | 1.25 | 2.15 | 1.57 | 1.53 | 1.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.52

- Top 1% of name-days: -75% of the gross P&L (12% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 0.81% against 0.71%).
- Against the market: long side 0.67% a year (Sharpe 0.69), short side 0.04% (Sharpe 0.05; positive = its names lagged the market); long share 95%. Raw: long 8.53%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.31% | 0.39 | 0.32 |
| mid | 55% | 0.39% | 0.47 | 0.34 |
| high | 2% | 0.01% | 0.02 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | 0.042% | 6.0% | 537 |
| PRTA@2012-12-21 | PRTA | 0.041% | 5.8% | 1866 |
| CROX@2006-02-08 | CROX | 0.040% | 5.7% | 2310 |
| UBNT@2011-10-14 | UI | 0.040% | 5.6% | 2240 |
| CVNA@2017-04-28 | CVNA | -0.036% | -5.0% | 574 |
| DPZ@2004-07-13 | DPZ | 0.035% | 5.0% | 2376 |
| GME@2004-01-02 | GME | -0.035% | -4.9% | 2214 |
| PAYC@2014-04-15 | PAYC | 0.034% | 4.8% | 1614 |
| POOL@2004-01-02 | POOL | 0.033% | 4.7% | 2517 |
| NBIX@2004-01-02 | NBIX | -0.033% | -4.6% | 2307 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00104 | 171.6% | -0.1793% | -2.5% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00192 | 87.3% | 0.1674% | 2.4% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00142 | 101.1% | 0.1434% | 2.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00057 | 230.9% | 0.1319% | 1.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00105 | 121.7% | -0.1277% | -1.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00113 | 112.2% | -0.1265% | -1.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00042 | 295.4% | 0.1252% | 1.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00096 | 124.5% | -0.1190% | -1.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00066 | 172.2% | -0.1141% | -1.6% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00112 | 96.0% | -0.1072% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.42

- Top 1% of name-days: -139% of the gross P&L (11% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 0.70% against 0.62%).
- Against the market: long side 0.62% a year (Sharpe 0.61), short side -0.01% (Sharpe -0.02; positive = its names lagged the market); long share 102%. Raw: long 8.50%, short -7.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.34% | 0.42 | 0.31 |
| mid | 32% | 0.20% | 0.23 | 0.33 |
| high | 13% | 0.08% | 0.09 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | 0.052% | 8.3% | 486 |
| CROX@2006-02-08 | CROX | 0.046% | 7.5% | 2079 |
| W@2014-10-02 | W | -0.041% | -6.6% | 1353 |
| CREE@2004-01-02 | WOLF | -0.038% | -6.2% | 2257 |
| UBNT@2011-10-14 | UI | 0.038% | 6.1% | 2113 |
| PAYC@2014-04-15 | PAYC | 0.036% | 5.7% | 1525 |
| NBIX@2004-01-02 | NBIX | -0.033% | -5.3% | 2173 |
| BAC@2004-01-02 | BAC | -0.032% | -5.1% | 2378 |
| BOOT@2014-10-30 | BOOT | 0.031% | 4.9% | 1349 |
| MED@2004-01-02 | MED | 0.030% | 4.8% | 2033 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00083 | 230.9% | 0.1920% | 3.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00136 | 130.0% | 0.1768% | 2.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00097 | 171.6% | -0.1657% | -2.7% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00198 | -81.2% | -0.1603% | -2.6% | yes |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00180 | 87.3% | 0.1570% | 2.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00047 | 295.4% | 0.1386% | 2.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00114 | 120.1% | -0.1370% | -2.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00076 | 172.2% | -0.1311% | -2.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00116 | 112.2% | -0.1301% | -2.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00084 | 151.2% | -0.1267% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | 0.55 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **46,832**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
