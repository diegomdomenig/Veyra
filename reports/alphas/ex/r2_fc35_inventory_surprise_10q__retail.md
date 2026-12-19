# r2_fc35_inventory_surprise_10q__retail

The main in retail only (SIC 52-59, inventory / assets > 5%); other names neutral; no position on sessions with fewer than 30 live names (FC35 d).

Family FU-C, catalogue idea FC35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.30** |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.33 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.37 / 0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 161% / 13% / -6% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.42 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.05 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.80% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.77% / 0.64% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.37 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.02 | 0.13 |
| residual Sharpe after momentum and reversal | 0.33 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.42 |
| rank IC x 100 | 0.02 | 0.05 |
| IC t-stat | 0.42 | 1.04 |
| P&L t-stat, gross, unsmoothed | -0.05 | 0.40 |
| Sharpe, gross, best-net half-life | 0.30 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.30 | **0.33** | 0.08 | -0.08 | 0.01 |
| unsmoothed (h0) | -0.02 | 0.01 | 0.07 | -0.09 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.03 | -0.06 | 0.00 | -0.04 | -0.04 | 0.05 | 0.06 | -0.05 | 0.09 | -0.01 | -0.04 | 0.06 | -0.01 | -0.01 | 0.03 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | -0.02 | -1.93% | 1.65% | 13.1% |
| 2 | -0.33 | -0.06 | -1.60% | 1.07% | 8.5% |
| 5 | -0.13 | 0.10 | -0.59% | 0.86% | 6.8% |
| 10 | -0.14 | 0.04 | -0.65% | 0.63% | 5.0% |
| 20 | 0.04 | 0.19 | 0.17% | 0.47% | 3.8% |
| 40 | 0.16 | 0.29 | 0.71% | 0.41% | 3.2% |
| 60 | 0.17 | 0.30 | 0.80% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.04 | 0.01 | 0.01 | 0.02 | 0.03 | 0.04 | 0.03 | 0.07 | 0.06 | 0.07 | 0.06 | 0.06 | 0.06 | 0.05 | 0.10 | 0.07 | 0.06 | 0.08 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.23 | 0.01 | -0.15 | 1.44 | 0.85 | 0.01 | -0.15 |
| 2014 | 0.27 | 0.68 | 0.52 | 0.24 | -0.28 | 0.68 | 0.52 |
| 2015 | 0.10 | 1.17 | 1.02 | 2.44 | 2.01 | 1.17 | 1.02 |
| 2016 | -0.12 | 0.54 | 0.39 | 0.16 | -0.26 | 0.54 | 0.39 |
| 2017 | 0.16 | -0.24 | -0.40 | -1.02 | -1.45 | -0.24 | -0.40 |
| 2018 | -0.06 | 0.24 | 0.08 | -0.48 | -0.98 | 0.24 | 0.08 |
| 2019 | -0.33 | -0.24 | -0.39 | -2.16 | -2.57 | -0.24 | -0.39 |
| 2020 | -0.07 | 0.40 | 0.28 | -0.39 | -0.66 | 0.40 | 0.28 |
| 2021 | 0.09 | 0.34 | 0.23 | 0.30 | 0.00 | 0.34 | 0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.30

- Top 1% of name-days: 161% of the gross P&L (13% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 1.65% against 1.41%).
- Against the market: long side 0.77% a year (Sharpe 0.12), short side 0.64% (Sharpe 0.10; positive = its names lagged the market); long share 55%. Raw: long 7.31%, short -5.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 102% | 1.43% | 0.52 | 0.20 |
| mid | 25% | 0.35% | 0.11 | 0.24 |
| high | -26% | -0.37% | -0.13 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.779% | -55.4% | 1971 |
| CWH@2016-10-07 | CWH | 0.727% | 51.7% | 791 |
| HIBB@2004-01-02 | HIBB | 0.665% | 47.3% | 2205 |
| PLCE@2004-01-02 | PLCE | -0.523% | -37.2% | 2205 |
| CONN@2004-01-02 | CONN | 0.505% | 36.0% | 1513 |
| LE@2014-04-07 | LE | -0.474% | -33.7% | 1196 |
| LTD@2004-01-02 |  | -0.432% | -30.7% | 2121 |
| ANF@2004-01-02 | ANF | -0.421% | -30.0% | 2204 |
| URBN@2004-01-02 | URBN | 0.322% | 22.9% | 2205 |
| BLI@2004-01-02 | BIG | 0.320% | 22.8% | 2204 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.01530 | 134.8% | -2.0627% | -14.7% |  |
| 2021-01-26 | PRTS@2007-02-09 | PRTS | -0.03285 | 48.2% | -1.5824% | -11.3% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.01710 | 85.2% | 1.4562% | 10.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.01567 | 92.7% | -1.4531% | -10.3% |  |
| 2020-03-17 | LE@2014-04-07 | LE | -0.01956 | 60.2% | -1.1778% | -8.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.01081 | 103.9% | -1.1234% | -8.0% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | -0.01597 | -67.2% | 1.0733% | 7.6% |  |
| 2019-02-22 | DPLO@2014-10-10 | DPLO | 0.01885 | -56.4% | -1.0627% | -7.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00852 | 114.4% | 0.9749% | 6.9% |  |
| 2020-03-18 | CWH@2016-10-07 | CWH | 0.02913 | -33.2% | -0.9660% | -6.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.02

- Top 1% of name-days: 1598% of the gross P&L (12% of the absolute contributions); top 10 names: -216%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.26% against -0.08%).
- Against the market: long side -0.86% a year (Sharpe -0.13), short side 0.77% (Sharpe 0.12; positive = its names lagged the market); long share 930%. Raw: long 4.51%, short -4.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1645% | 1.30% | 0.41 | 0.19 |
| mid | -545% | 0.43% | 0.13 | 0.23 |
| high | 2290% | -1.80% | -0.58 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLCE@2004-01-02 | PLCE | -0.567% | 719.7% | 1408 |
| HIBB@2004-01-02 | HIBB | 0.514% | -652.3% | 1395 |
| BLI@2004-01-02 | BIG | 0.471% | -598.4% | 1384 |
| BKE@2004-01-02 | BKE | 0.467% | -593.7% | 1373 |
| CWH@2016-10-07 | CWH | 0.440% | -559.4% | 518 |
| LE@2014-04-07 | LE | -0.418% | 531.3% | 771 |
| MFRM@2011-11-18 |  | -0.407% | 517.0% | 374 |
| GME@2004-01-02 | GME | -0.337% | 427.4% | 1248 |
| UAG@2004-01-02 | PAG | 0.324% | -411.1% | 1343 |
| ANF@2004-01-02 | ANF | -0.318% | 403.4% | 1399 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.02435 | 134.8% | -3.2832% | 417.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.02310 | 114.4% | -2.6421% | 336.0% |  |
| 2021-02-04 | GME@2004-01-02 | GME | -0.05149 | -42.1% | 2.1680% | -275.7% |  |
| 2020-03-18 | CRMT@2004-01-02 | CRMT | -0.06150 | -35.2% | 2.1672% | -275.6% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | 0.04809 | 42.6% | 2.0488% | -260.5% |  |
| 2020-03-09 | BOOT@2014-10-30 | BOOT | -0.05913 | -29.0% | 1.7125% | -217.7% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.02747 | -60.0% | 1.6484% | -209.6% |  |
| 2021-01-28 | BBBY@2004-01-02 | BBBY | 0.04480 | -36.4% | -1.6306% | 207.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.01753 | 92.7% | -1.6252% | 206.7% |  |
| 2017-07-24 | HIBB@2004-01-02 | HIBB | 0.04700 | -33.5% | -1.5747% | 200.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | -0.00 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **84,954**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
