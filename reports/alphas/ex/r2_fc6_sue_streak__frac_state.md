# r2_fc6_sue_streak__frac_state

The 8-quarter track record (__frac) as a state signal: kept until the next release replaces it.

Family FU-C, catalogue idea FC6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.45 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.68 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -72% / 12% / 19% |
| rank IC (1 session ahead), mean | 0.0052 |
| IC information ratio, annualised | 2.24 |
| IC t-stat (Newey-West, 10 lags) | 6.83 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 20% |
| event IC (scored names only), mean / t-stat | 0.0060 / 6.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.52 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 0.29% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.67% / 0.12% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.33 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.47 | 0.20 |
| residual Sharpe after momentum and reversal | 0.45 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.43 |
| rank IC x 100 | 0.52 | 0.67 |
| IC t-stat | 6.83 | 6.34 |
| P&L t-stat, gross, unsmoothed | 1.52 | 0.63 |
| Sharpe, gross, best-net half-life | 0.59 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.29 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.59 | **0.45** | 0.08 | 0.02 | 0.09 |
| unsmoothed (h0) | 0.47 | 0.25 | 0.13 | 0.04 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.03 | -0.01 | 0.06 | -0.01 | 0.02 | 0.28 | -0.08 | 0.39 | 0.02 | -0.14 | -0.22 | 0.12 | -0.19 | 0.22 | 0.29 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.06 | 0.47 | 0.09% | 0.34% | 2.7% |
| 2 | 0.04 | 0.42 | 0.06% | 0.29% | 2.3% |
| 5 | 0.05 | 0.42 | 0.06% | 0.28% | 2.2% |
| 10 | 0.06 | 0.43 | 0.09% | 0.27% | 2.1% |
| 20 | 0.10 | 0.47 | 0.13% | 0.26% | 2.1% |
| 40 | 0.15 | 0.53 | 0.21% | 0.25% | 2.0% |
| 60 | 0.22 | 0.59 | 0.29% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.52 | 0.50 | 0.49 | 0.49 | 0.49 | 0.49 | 0.49 | 0.49 | 0.49 | 0.48 | 0.48 | 0.48 | 0.48 | 0.48 | 0.48 | 0.47 | 0.47 | 0.47 | 0.47 | 0.46 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.51 | -0.48 | -0.88 | -0.19 | -0.65 | -0.48 | -0.88 |
| 2013 | 0.62 | 0.48 | 0.01 | 0.37 | -0.19 | 0.48 | 0.01 |
| 2014 | 0.52 | 1.22 | 0.78 | 1.57 | 1.01 | 1.22 | 0.78 |
| 2015 | 1.01 | 1.94 | 1.53 | 1.95 | 1.51 | 1.94 | 1.53 |
| 2016 | 0.15 | -0.53 | -0.90 | -0.68 | -1.06 | -0.53 | -0.90 |
| 2017 | 0.98 | 1.03 | 0.64 | 0.94 | 0.49 | 1.03 | 0.64 |
| 2018 | 0.29 | 1.25 | 0.86 | 0.53 | 0.07 | 1.25 | 0.86 |
| 2019 | 0.27 | 0.26 | -0.12 | -0.43 | -0.89 | 0.26 | -0.12 |
| 2020 | 0.00 | -0.28 | -0.63 | -0.50 | -0.82 | -0.28 | -0.63 |
| 2021 | 0.86 | 1.47 | 1.17 | 1.83 | 1.50 | 1.47 | 1.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.59

- Top 1% of name-days: -72% of the gross P&L (12% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 0.89% against 0.79%).
- Against the market: long side 0.67% a year (Sharpe 0.70), short side 0.12% (Sharpe 0.15; positive = its names lagged the market); long share 85%. Raw: long 8.54%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.31% | 0.39 | 0.32 |
| mid | 58% | 0.46% | 0.55 | 0.34 |
| high | 3% | 0.02% | 0.03 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | -0.045% | -5.7% | 717 |
| BE@2018-07-25 | BE | 0.042% | 5.3% | 537 |
| PRTA@2012-12-21 | PRTA | 0.040% | 5.1% | 1866 |
| CROX@2006-02-08 | CROX | 0.040% | 5.0% | 2310 |
| UBNT@2011-10-14 | UI | 0.038% | 4.8% | 2240 |
| DPZ@2004-07-13 | DPZ | 0.034% | 4.3% | 2376 |
| PAYC@2014-04-15 | PAYC | 0.033% | 4.2% | 1614 |
| POOL@2004-01-02 | POOL | 0.032% | 4.1% | 2517 |
| NBIX@2004-01-02 | NBIX | -0.032% | -4.1% | 2307 |
| BAC@2004-01-02 | BAC | -0.032% | -4.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00102 | 171.6% | -0.1745% | -2.2% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00187 | 87.3% | 0.1634% | 2.1% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00140 | 101.1% | 0.1411% | 1.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00060 | 230.9% | 0.1377% | 1.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00105 | 121.7% | -0.1272% | -1.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00112 | 112.2% | -0.1252% | -1.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00041 | 295.4% | 0.1222% | 1.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00068 | 172.2% | -0.1172% | -1.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00087 | 124.5% | -0.1081% | -1.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00110 | 96.0% | -0.1057% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.47

- Top 1% of name-days: -100% of the gross P&L (12% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 0.75% against 0.68%).
- Against the market: long side 0.51% a year (Sharpe 0.51), short side 0.16% (Sharpe 0.19; positive = its names lagged the market); long share 76%. Raw: long 8.38%, short -7.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.28% | 0.34 | 0.32 |
| mid | 62% | 0.42% | 0.50 | 0.33 |
| high | -4% | -0.02% | -0.03 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CROX@2006-02-08 | CROX | 0.042% | 6.2% | 2310 |
| CVNA@2017-04-28 | CVNA | -0.040% | -6.0% | 717 |
| UBNT@2011-10-14 | UI | 0.038% | 5.6% | 2240 |
| BE@2018-07-25 | BE | 0.038% | 5.6% | 537 |
| DPZ@2004-07-13 | DPZ | 0.033% | 4.9% | 2376 |
| PAYC@2014-04-15 | PAYC | 0.032% | 4.8% | 1614 |
| BAC@2004-01-02 | BAC | -0.030% | -4.4% | 2517 |
| NBIX@2004-01-02 | NBIX | -0.030% | -4.4% | 2307 |
| CREE@2004-01-02 | WOLF | -0.030% | -4.4% | 2506 |
| POOL@2004-01-02 | POOL | 0.030% | 4.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00072 | 230.9% | 0.1655% | 2.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00093 | 171.6% | -0.1590% | -2.4% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00171 | 87.3% | 0.1496% | 2.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00115 | 130.0% | 0.1496% | 2.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00074 | 172.2% | -0.1281% | -1.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00108 | 112.2% | -0.1210% | -1.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00040 | 295.4% | 0.1192% | 1.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00077 | 151.2% | -0.1163% | -1.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00069 | 168.1% | -0.1158% | -1.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00119 | 95.2% | -0.1137% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.57 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **30,550**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
