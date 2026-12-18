# r2_fc22_profit_crossing__up_h20

Up-crossings only: Up-event at the release (t_R) of a quarter with net_income_q > 0 after at least four consecutive losses (each as first reported and public by then), down-event at net_income_q < 0 after at least four profits; score +-min(|net_income_q| / assets[1] / 0.01, 1); held 20 sessions; down-events and other universe names 0; no position on sessions with fewer than 30 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.07** |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.06 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.08 / 0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -891% / 41% / -126% |
| rank IC (1 session ahead), mean | 0.0250 |
| IC information ratio, annualised | 2.72 |
| IC t-stat (Newey-West, 10 lags) | 0.98 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0092 / -0.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.18 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.01 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | -0.01% |
| daily turnover | 0.3% |
| cost-model cost a year | 0.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.23% / 0.27% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 2% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.32.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.07 | -0.13 |
| best-gross half-life | 2 | 60 |
| Sharpe, gross, unsmoothed | 0.05 | -0.15 |
| residual Sharpe after momentum and reversal | 0.06 | -0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.08 | -0.11 |
| rank IC x 100 | 2.50 | 0.84 |
| IC t-stat | 0.98 | 0.47 |
| P&L t-stat, gross, unsmoothed | 0.18 | -0.39 |
| Sharpe, gross, best-net half-life | 0.07 | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | -0.17 |
| best-net half-life | 2 | 60 |
| style R² | 0.02 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.07 | **0.06** | 0.00 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.05 | 0.05 | 0.00 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.02 | -0.03 | -0.03 | 0.02 | -0.04 | -0.02 | -0.01 | -0.09 | 0.03 | -0.02 | 0.01 | -0.03 | 0.04 | -0.03 | 0.02 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.05 | -0.02% | 0.04% | 0.3% |
| 2 | -0.01 | 0.07 | -0.01% | 0.04% | 0.3% |
| 5 | -0.12 | -0.05 | -0.09% | 0.04% | 0.3% |
| 10 | -0.15 | -0.09 | -0.13% | 0.04% | 0.4% |
| 20 | -0.07 | -0.01 | -0.07% | 0.04% | 0.4% |
| 40 | -0.28 | -0.22 | -0.31% | 0.04% | 0.4% |
| 60 | -0.14 | -0.08 | -0.17% | 0.05% | 0.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 2.50 | 3.00 | 2.89 | 3.50 | 3.36 | 4.68 | 2.08 | 1.30 | -0.18 | 0.20 | 0.40 | 1.28 | 1.10 | 0.31 | 0.70 | -0.36 | 1.23 | -1.42 | -1.84 | -1.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2015 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | -2.36 | -0.04 | -0.15 | 0.74 | 0.63 | -0.04 | -0.15 |
| 2018 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2019 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2020 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2021 | 4.24 | 0.31 | 0.07 | -0.37 | -0.63 | 0.31 | 0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.07

- Top 1% of name-days: -891% of the gross P&L (41% of the absolute contributions); top 10 names: -126%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.04% against 0.04%).
- Against the market: long side -0.23% a year (Sharpe -0.22), short side 0.27% (Sharpe 0.39; positive = its names lagged the market); long share -540%. Raw: long -0.55%, short 0.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.02% | 0.07 | 0.01 |
| mid | 318% | 0.12% | 0.39 | 0.01 |
| high | -268% | -0.10% | -0.28 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | -0.055% | -150.4% | 50 |
| MCRB@2015-06-26 | MCRB | 0.051% | 139.2% | 50 |
| DYN@2012-10-03 | DYN | 0.050% | 137.2% | 14 |
| FEAC@2020-04-27 | SKLZ | -0.047% | -129.0% | 36 |
| DTIL@2019-03-28 | DTIL | 0.041% | 110.4% | 36 |
| LOAK@2020-05-28 | DNMR | 0.038% | 104.5% | 36 |
| LPI@2011-12-15 | LPI | -0.033% | -88.7% | 50 |
| SRAQ@2016-04-15 | CDEV | -0.031% | -83.4% | 36 |
| STPK@2020-10-08 | STEM | -0.030% | -82.8% | 16 |
| SWAV@2019-03-07 | SWAV | -0.030% | -82.6% | 36 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-05-19 | DYN@2012-10-03 | DYN | 0.01623 | 25.6% | 0.4159% | 113.2% |  |
| 2021-11-30 | MCRB@2015-06-26 | MCRB | 0.01377 | 22.0% | 0.3028% | 82.4% |  |
| 2021-11-26 | CPE@2004-01-02 | CPE | 0.01093 | -16.5% | -0.1805% | -49.1% |  |
| 2017-05-22 | DYN@2012-10-03 | DYN | 0.01623 | -10.5% | -0.1709% | -46.5% |  |
| 2021-11-26 | LPI@2011-12-15 | LPI | 0.01091 | -15.5% | -0.1691% | -46.0% |  |
| 2021-08-20 | AMRS@2010-09-28 | AMRS | 0.01084 | 15.3% | 0.1662% | 45.3% |  |
| 2021-11-26 | SM@2004-01-02 | SM | 0.01091 | -13.9% | -0.1519% | -41.4% |  |
| 2021-12-01 | FEAC@2020-04-27 | SKLZ | 0.01367 | -11.0% | -0.1500% | -40.9% |  |
| 2021-11-26 | SRAQ@2016-04-15 | CDEV | 0.01086 | -13.8% | -0.1498% | -40.8% |  |
| 2017-05-11 | VRX@2004-01-02 | VRX | 0.01650 | 8.8% | 0.1458% | 39.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.05

- Top 1% of name-days: -898% of the gross P&L (41% of the absolute contributions); top 10 names: -368%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.03% against 0.02%).
- Against the market: long side -0.05% a year (Sharpe -0.06), short side 0.08% (Sharpe 0.15; positive = its names lagged the market); long share -209%. Raw: long -0.30%, short 0.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -353% | -0.08% | -0.40 | 0.00 |
| mid | 527% | 0.12% | 0.42 | 0.01 |
| high | -73% | -0.02% | -0.06 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DYN@2012-10-03 | DYN | 0.046% | 200.5% | 10 |
| LOAK@2020-05-28 | DNMR | 0.040% | 174.7% | 28 |
| LPI@2011-12-15 | LPI | -0.034% | -146.8% | 38 |
| ALEC@2019-02-07 | ALEC | -0.034% | -146.3% | 28 |
| SM@2004-01-02 | SM | -0.033% | -142.8% | 38 |
| VIR@2019-10-11 | VIR | 0.032% | 136.8% | 28 |
| FEAC@2020-04-27 | SKLZ | -0.030% | -129.7% | 28 |
| SRAQ@2016-04-15 | CDEV | -0.025% | -108.8% | 28 |
| CRY@2004-01-02 | CRY | -0.024% | -103.5% | 28 |
| MYGN@2004-01-02 | MYGN | -0.023% | -101.8% | 38 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-05-19 | DYN@2012-10-03 | DYN | 0.01624 | 25.6% | 0.4161% | 180.9% |  |
| 2021-11-26 | CPE@2004-01-02 | CPE | 0.01120 | -16.5% | -0.1849% | -80.4% |  |
| 2021-11-26 | LPI@2011-12-15 | LPI | 0.01115 | -15.5% | -0.1728% | -75.1% |  |
| 2017-05-22 | DYN@2012-10-03 | DYN | 0.01624 | -10.5% | -0.1709% | -74.3% |  |
| 2021-08-20 | AMRS@2010-09-28 | AMRS | 0.01098 | 15.3% | 0.1684% | 73.2% |  |
| 2021-11-26 | SM@2004-01-02 | SM | 0.01114 | -13.9% | -0.1552% | -67.5% |  |
| 2021-11-26 | SRAQ@2016-04-15 | CDEV | 0.01110 | -13.8% | -0.1531% | -66.6% |  |
| 2021-08-13 | DTIL@2019-03-28 | DTIL | 0.01097 | -13.3% | -0.1456% | -63.3% |  |
| 2017-05-11 | VRX@2004-01-02 | VRX | 0.01648 | 8.8% | 0.1456% | 63.3% |  |
| 2021-11-17 | STPK@2020-10-08 | STEM | 0.01356 | -10.5% | -0.1429% | -62.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.57 | 2.71 | 2.26 |

## Trials

Trials in this window, every evaluation counted: **68,406**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
