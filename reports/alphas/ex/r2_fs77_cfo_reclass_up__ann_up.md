# r2_fs77_cfo_reclass_up__ann_up

Annual periods (10-K prior years), upward leg only, catalogue sign (-rc): the event study says these drift up, so expect a negative Sharpe.

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.05** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.08 / 0.00 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.02 / -0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2648% / 47% / -819% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 0.53 |
| IC t-stat (Newey-West, 10 lags) | 1.38 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.11 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | -0.28% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / -0.58% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 56% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.05 | 0.04 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.04 | -0.03 |
| residual Sharpe after momentum and reversal | 0.08 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.02 | 0.01 |
| rank IC x 100 | 0.31 | 0.45 |
| IC t-stat | 1.38 | 2.40 |
| P&L t-stat, gross, unsmoothed | -0.11 | -0.08 |
| Sharpe, gross, best-net half-life | 0.05 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | -0.08 |
| best-net half-life | 10 | 10 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.05 | **0.08** | -0.05 | -0.01 | 0.01 |
| unsmoothed (h0) | -0.04 | 0.00 | -0.05 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.00 | 0.03 | -0.03 | -0.00 | -0.06 | -0.07 | 0.02 | -0.02 | -0.00 | 0.00 | 0.05 | 0.03 | 0.05 | -0.01 | 0.02 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.22 | -0.04 | -0.57% | 0.33% | 2.6% |
| 2 | -0.15 | 0.02 | -0.37% | 0.27% | 2.1% |
| 5 | -0.17 | -0.01 | -0.44% | 0.25% | 2.0% |
| 10 | -0.11 | 0.05 | -0.28% | 0.24% | 1.9% |
| 20 | -0.26 | -0.11 | -0.69% | 0.23% | 1.8% |
| 40 | -0.27 | -0.11 | -0.68% | 0.22% | 1.7% |
| 60 | -0.30 | -0.14 | -0.74% | 0.22% | 1.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.34 | 0.31 | 0.27 | 0.22 | 0.22 | 0.23 | 0.28 | 0.33 | 0.38 | 0.37 | 0.36 | 0.34 | 0.34 | 0.36 | 0.39 | 0.44 | 0.44 | 0.46 | 0.46 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.54 | 0.09 | -0.08 | 0.33 | 0.15 | 0.09 | -0.08 |
| 2013 | 0.03 | 2.47 | 2.26 | 1.09 | 0.83 | 2.47 | 2.26 |
| 2014 | -0.83 | 0.98 | 0.81 | 1.35 | 1.14 | 0.98 | 0.81 |
| 2015 | 0.43 | -1.15 | -1.33 | -1.16 | -1.40 | -1.15 | -1.33 |
| 2016 | 0.83 | -0.72 | -0.88 | -0.70 | -0.89 | -0.72 | -0.88 |
| 2017 | 1.88 | -1.70 | -1.97 | -1.57 | -1.89 | -1.70 | -1.97 |
| 2018 | 0.48 | -0.39 | -0.63 | -0.27 | -0.52 | -0.39 | -0.63 |
| 2019 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2020 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2021 | -2.15 | 0.16 | 0.08 | 0.16 | 0.08 | 0.16 | 0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.05

- Top 1% of name-days: -2648% of the gross P&L (47% of the absolute contributions); top 10 names: -819%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.04% against 0.12%).
- Against the market: long side 0.69% a year (Sharpe 0.58), short side -0.58% (Sharpe -0.21; positive = its names lagged the market); long share 602%. Raw: long 4.57%, short -4.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 289% | 0.35% | 0.23 | 0.17 |
| mid | 23% | 0.03% | 0.02 | 0.21 |
| high | -212% | -0.26% | -0.15 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AAOI@2013-09-26 | AAOI | -0.395% | -326.0% | 733 |
| X@2004-01-02 | X | -0.312% | -257.1% | 1592 |
| VVUS@2004-01-02 | VVUS | 0.288% | 237.8% | 522 |
| PBI@2004-01-02 | PBI | -0.201% | -165.9% | 1565 |
| ITMN@2004-01-02 |  | -0.200% | -164.8% | 564 |
| REGN@2004-01-02 | REGN | -0.180% | -148.0% | 1592 |
| ERTS@2004-01-02 | EA | -0.177% | -145.7% | 1592 |
| AEOS@2004-01-02 | AEO | 0.175% | 144.5% | 1592 |
| APPY@2007-08-28 | RIOT | 0.169% | 139.6% | 187 |
| ADXS@2013-10-17 | ADXS | -0.162% | -133.3% | 653 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-03 | GMCR@2004-01-02 | GMCR | -0.02448 | -47.8% | 1.1693% | 96.5% |  |
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.02944 | 38.3% | -1.1278% | -93.1% |  |
| 2016-08-02 | ADXS@2013-10-17 | ADXS | -0.03038 | 30.8% | -0.9363% | -77.3% |  |
| 2014-01-30 | PBI@2004-01-02 | PBI | -0.04501 | 19.0% | -0.8534% | -70.4% |  |
| 2013-02-14 | SPWRA@2008-09-30 | SPWR | -0.03701 | 22.4% | -0.8291% | -68.4% |  |
| 2015-10-22 | AHS@2004-01-02 | AHS | -0.03113 | -26.2% | 0.8161% | 67.4% |  |
| 2014-08-25 | ITMN@2004-01-02 | ITMN | -0.02236 | 35.4% | -0.7918% | -65.4% |  |
| 2017-01-12 | AAOI@2013-09-26 | AAOI | -0.02466 | 31.4% | -0.7751% | -64.0% |  |
| 2016-03-02 | ADXS@2013-10-17 | ADXS | -0.02716 | 26.6% | -0.7226% | -59.6% |  |
| 2016-08-03 | ADXS@2013-10-17 | ADXS | -0.03043 | 23.6% | -0.7167% | -59.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.04

- Top 1% of name-days: 3267% of the gross P&L (48% of the absolute contributions); top 10 names: 741%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.16% against -0.09%).
- Against the market: long side 0.55% a year (Sharpe 0.47), short side -0.65% (Sharpe -0.24; positive = its names lagged the market); long share -543%. Raw: long 4.07%, short -4.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -459% | 0.42% | 0.28 | 0.17 |
| mid | 231% | -0.21% | -0.12 | 0.20 |
| high | 328% | -0.30% | -0.18 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| X@2004-01-02 | X | -0.439% | 473.7% | 1528 |
| AAOI@2013-09-26 | AAOI | -0.329% | 355.3% | 713 |
| AEOS@2004-01-02 | AEO | 0.191% | -206.0% | 1528 |
| GMCR@2004-01-02 |  | 0.184% | -198.8% | 919 |
| VVUS@2004-01-02 | VVUS | 0.177% | -191.3% | 481 |
| PBI@2004-01-02 | PBI | -0.167% | 180.6% | 1501 |
| APPY@2007-08-28 | RIOT | 0.166% | -179.4% | 167 |
| ERTS@2004-01-02 | EA | -0.165% | 177.7% | 1528 |
| ITMN@2004-01-02 |  | -0.164% | 176.9% | 523 |
| DK@2006-05-04 | DK | -0.141% | 151.9% | 1516 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-03 | GMCR@2004-01-02 | GMCR | -0.02455 | -47.8% | 1.1723% | -126.8% |  |
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.02950 | 38.3% | -1.1300% | 122.2% |  |
| 2016-08-02 | ADXS@2013-10-17 | ADXS | -0.03016 | 30.8% | -0.9295% | 100.5% |  |
| 2013-02-14 | SPWRA@2008-09-30 | SPWR | -0.04056 | 22.4% | -0.9085% | 98.2% |  |
| 2013-03-04 | MBI@2004-01-02 | MBI | -0.03607 | 24.0% | -0.8641% | 93.4% |  |
| 2014-01-30 | PBI@2004-01-02 | PBI | -0.04517 | 19.0% | -0.8565% | 92.6% |  |
| 2015-10-22 | AHS@2004-01-02 | AHS | -0.03114 | -26.2% | 0.8164% | -88.3% |  |
| 2014-08-25 | ITMN@2004-01-02 | ITMN | -0.02243 | 35.4% | -0.7944% | 85.9% |  |
| 2017-01-12 | AAOI@2013-09-26 | AAOI | -0.02509 | 31.4% | -0.7884% | 85.3% |  |
| 2013-02-11 | SPWRA@2008-09-30 | SPWR | -0.04020 | 19.0% | -0.7656% | 82.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.25 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **31,180**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
