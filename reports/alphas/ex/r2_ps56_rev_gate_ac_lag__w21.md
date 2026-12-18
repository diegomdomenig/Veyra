# r2_ps56_rev_gate_ac_lag__w21

PS56 main (close panel, mean(rho_2, rho_3)) over the last 21 sessions.

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.59 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.57 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 13% / 13% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 0.98 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.66 |
| Sharpe, net, traded one session later | -1.01 |
| Sharpe, net of the cost model ($100M) | -3.55 |
| annual return, net of 5 bps | -2.48% |
| daily turnover | 18.7% |
| cost-model cost a year | 7.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.11% / 0.03% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.17 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.08 | -0.15 |
| residual Sharpe after momentum and reversal | 0.59 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.27 |
| rank IC x 100 | 0.06 | 0.05 |
| IC t-stat | 0.98 | 0.54 |
| P&L t-stat, gross, unsmoothed | 0.22 | -0.45 |
| Sharpe, gross, best-net half-life | 0.06 | -0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.24 | -1.39 |
| best-net half-life | 60 | 60 |
| style R² | 0.41 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.44 | **0.59** | -0.07 | -0.03 | 0.05 |
| unsmoothed (h0) | 0.08 | 0.21 | -0.03 | -0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.13 | -0.10 | -0.02 | 0.04 | 0.01 | -0.58 | 0.03 | -0.32 | -0.15 | 0.29 | 0.26 | 0.19 | 0.17 | -0.29 | 0.41 | -1.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -12.34 | 0.08 | -16.10% | 15.96% | 126.7% |
| 2 | -6.66 | 0.44 | -9.91% | 10.31% | 81.9% |
| 5 | -4.55 | 0.40 | -6.78% | 7.12% | 56.5% |
| 10 | -3.23 | 0.34 | -4.92% | 5.19% | 41.2% |
| 20 | -2.23 | 0.21 | -3.67% | 3.76% | 29.8% |
| 40 | -1.55 | 0.07 | -2.88% | 2.77% | 22.0% |
| 60 | -1.24 | 0.06 | -2.48% | 2.36% | 18.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.11 | 0.07 | -0.16 | -0.05 | -0.00 | -0.03 | -0.00 | -0.07 | -0.06 | -0.01 | 0.06 | 0.01 | -0.07 | -0.05 | -0.01 | -0.07 | -0.00 | 0.05 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 2.24 | -8.58 | 2.17 | -14.78 | 0.83 | -0.64 |
| 2013 | 0.25 | 0.78 | -10.25 | 1.17 | -19.35 | 1.43 | -0.86 |
| 2014 | 0.09 | 0.41 | -10.03 | -0.17 | -18.26 | -0.61 | -1.91 |
| 2015 | -0.09 | 0.36 | -7.91 | -0.68 | -14.98 | -0.56 | -2.12 |
| 2016 | 0.10 | 0.18 | -8.24 | 0.17 | -12.71 | 1.97 | 0.45 |
| 2017 | 0.07 | 0.19 | -9.86 | 0.92 | -15.59 | 0.57 | -1.37 |
| 2018 | 0.04 | -0.74 | -10.42 | -0.15 | -16.42 | -1.57 | -3.30 |
| 2019 | -0.16 | 0.37 | -8.57 | -1.30 | -18.36 | -0.24 | -1.87 |
| 2020 | 0.08 | 0.79 | -2.73 | -0.20 | -6.36 | -0.17 | -0.89 |
| 2021 | -0.03 | 0.14 | -5.66 | -0.10 | -11.56 | -0.21 | -1.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.44

- Top 1% of name-days: 51% of the gross P&L (13% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 0.80% against 0.65%).
- Against the market: long side 0.56% a year (Sharpe 0.67), short side 0.09% (Sharpe 0.10; positive = its names lagged the market); long share 86%. Raw: long 8.43%, short -7.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.32% | 0.41 | 0.33 |
| mid | 51% | 0.33% | 0.40 | 0.33 |
| high | -1% | -0.01% | -0.01 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRZO@2004-01-02 |  | 0.042% | 6.5% | 2013 |
| VRX@2004-01-02 | BHC | 0.037% | 5.7% | 2517 |
| RGNX@2015-09-17 | RGNX | 0.032% | 5.0% | 1048 |
| GTN@2004-01-02 | GTN | -0.032% | -4.9% | 2014 |
| GBT@2015-08-12 | GBT | 0.032% | 4.9% | 1300 |
| AIMT@2015-08-06 |  | -0.031% | -4.8% | 937 |
| HP@2004-01-02 | HP | 0.031% | 4.8% | 2517 |
| ZGNX@2010-11-23 | ZGNX | 0.031% | 4.7% | 1574 |
| ATRA@2014-10-16 | ATRA | -0.030% | -4.6% | 1574 |
| AMC@2013-12-18 | AMC | -0.029% | -4.5% | 1491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00097 | 281.1% | -0.2721% | -4.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00127 | 171.6% | -0.2182% | -3.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00140 | 134.8% | 0.1889% | 2.9% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00251 | 67.9% | 0.1704% | 2.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00113 | 146.0% | -0.1645% | -2.5% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00164 | 85.8% | 0.1405% | 2.2% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00149 | 87.3% | 0.1299% | 2.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00089 | 145.0% | 0.1294% | 2.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00064 | 199.7% | 0.1287% | 2.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00132 | 92.7% | 0.1227% | 1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.08

- Top 1% of name-days: -193% of the gross P&L (11% of the absolute contributions); top 10 names: 109%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.28% against 0.11%).
- Against the market: long side 0.02% a year (Sharpe 0.02), short side 0.09% (Sharpe 0.12; positive = its names lagged the market); long share 14%. Raw: long 7.90%, short -7.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 271% | 0.30% | 0.42 | 0.33 |
| mid | -153% | -0.17% | -0.23 | 0.33 |
| high | -18% | -0.02% | -0.03 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | 0.032% | 29.3% | 2517 |
| ZGNX@2010-11-23 | ZGNX | 0.031% | 27.7% | 1574 |
| TSRA@2004-01-02 | XPER | 0.029% | 26.3% | 2517 |
| VSTO@2015-02-10 | VSTO | 0.027% | 24.5% | 1491 |
| GME@2004-01-02 | GME | 0.027% | 24.3% | 2285 |
| GGC@2004-01-02 |  | -0.026% | -23.3% | 1175 |
| FOSL@2004-01-02 | FOSL | -0.025% | -22.6% | 2053 |
| RGNX@2015-09-17 | RGNX | 0.025% | 22.6% | 1048 |
| UNFI@2004-01-02 | UNFI | 0.025% | 22.3% | 2517 |
| GTN@2004-01-02 | GTN | -0.024% | -21.5% | 2014 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00086 | 281.1% | -0.2416% | -21.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00085 | 230.9% | -0.1969% | -17.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00102 | 168.1% | -0.1715% | -15.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00088 | 172.2% | 0.1510% | 13.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00073 | 171.6% | -0.1251% | -11.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00062 | 193.5% | -0.1200% | -10.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00080 | 146.0% | -0.1166% | -10.5% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00170 | 67.9% | 0.1156% | 10.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00078 | 145.0% | 0.1129% | 10.2% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00101 | 110.5% | -0.1117% | -10.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | -0.03 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **67,475**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
