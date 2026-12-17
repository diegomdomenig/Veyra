# r2_pr2_lowrisk_short_leg_kink__smax_xsty

SMAX hinge, neutral also to residual volatility and turnover (liquidity).

Family PX-R, catalogue idea PR2; neutralisation: industry+style:beta,vol,size,resvol,liquidity; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.07** |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.95 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.06 / 0.89 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2% / 13% / -6% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.47 |
| IC t-stat (Newey-West, 10 lags) | 1.48 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.32 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.00 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.11 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | 0.35% |
| daily turnover | 9.1% |
| cost-model cost a year | 2.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / 0.86% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style:beta,vol,size,resvol,liquidity** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style:beta,vol,size,resvol,liquidity** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.07 | 0.70 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.82 | 0.62 |
| residual Sharpe after momentum and reversal | 0.95 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 1.06 | 0.70 |
| rank IC x 100 | 0.15 | 0.19 |
| IC t-stat | 1.48 | 1.84 |
| P&L t-stat, gross, unsmoothed | 2.32 | 1.85 |
| Sharpe, gross, best-net half-life | 1.00 | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.17 |
| best-net half-life | 10 | 10 |
| style R² | 0.28 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style:beta,vol,size,resvol,liquidity): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.07 | **0.95** | -0.07 | 0.19 | 0.19 |
| unsmoothed (h0) | 0.82 | 0.49 | -0.01 | 0.31 | 0.36 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.14 | 0.04 | -0.11 | 0.05 | 0.13 | -0.24 | -0.29 | 0.03 | -0.35 | 0.10 | 0.15 | 0.07 | 0.01 | 0.02 | 0.28 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.04 | 0.82 | -1.90% | 3.15% | 25.0% |
| 2 | -0.18 | 1.01 | -0.32% | 1.85% | 14.7% |
| 5 | 0.11 | 1.07 | 0.18% | 1.40% | 11.1% |
| 10 | 0.20 | 1.00 | 0.35% | 1.14% | 9.1% |
| 20 | 0.15 | 0.78 | 0.28% | 0.92% | 7.3% |
| 40 | -0.01 | 0.48 | -0.01% | 0.75% | 5.9% |
| 60 | -0.09 | 0.34 | -0.19% | 0.67% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.10 | 0.14 | 0.18 | 0.17 | 0.12 | 0.13 | 0.12 | 0.15 | 0.11 | 0.08 | 0.08 | 0.07 | 0.11 | 0.04 | 0.02 | -0.00 | -0.02 | -0.02 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.64 | 2.00 | 0.74 | 2.16 | -0.73 | 1.96 | 0.97 |
| 2013 | 0.14 | -0.15 | -1.55 | -0.86 | -4.16 | -0.01 | -1.12 |
| 2014 | -0.01 | 1.64 | 0.19 | 0.66 | -2.37 | 1.45 | 0.32 |
| 2015 | 0.07 | -0.26 | -1.49 | -0.44 | -2.85 | -0.04 | -1.02 |
| 2016 | -0.71 | 2.36 | 1.21 | 1.30 | -1.05 | 2.04 | 1.10 |
| 2017 | 0.53 | 0.18 | -0.96 | -0.31 | -2.76 | 0.19 | -0.73 |
| 2018 | 0.31 | -0.18 | -1.24 | 0.18 | -2.24 | -0.15 | -0.98 |
| 2019 | -0.05 | 1.14 | 0.05 | 1.20 | -1.19 | 0.79 | -0.12 |
| 2020 | 0.96 | 2.48 | 1.94 | 2.43 | 1.47 | 2.42 | 1.93 |
| 2021 | -0.35 | 0.57 | -0.27 | 0.16 | -1.39 | 0.57 | -0.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.07

- Top 1% of name-days: -2% of the gross P&L (13% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 1.83% against 1.84%).
- Against the market: long side 0.80% a year (Sharpe 0.87), short side 1.07% (Sharpe 0.60; positive = its names lagged the market); long share 43%. Raw: long 8.62%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.97% | 1.07 | 0.33 |
| mid | 32% | 0.59% | 0.68 | 0.33 |
| high | 15% | 0.28% | 0.27 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.055% | -3.0% | 2285 |
| TDSC@2004-01-02 | DDD | -0.049% | -2.7% | 2434 |
| AVII@2004-01-02 | SRPT | 0.045% | 2.5% | 2328 |
| OSTK@2004-01-02 | OSTK | -0.038% | -2.1% | 2181 |
| RUBI@2014-04-02 | MGNI | -0.036% | -1.9% | 773 |
| ECYT@2011-02-04 |  | 0.031% | 1.7% | 939 |
| ASF@2004-01-02 | NSP | -0.029% | -1.6% | 2517 |
| SRNE@2013-10-25 | SRNE | 0.029% | 1.6% | 839 |
| MRTX@2013-07-15 | MRTX | -0.028% | -1.5% | 1045 |
| HQY@2014-07-31 | HQY | 0.027% | 1.5% | 1570 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00162 | 193.5% | -0.3136% | -1.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00150 | 134.8% | -0.2027% | -1.1% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00277 | 64.4% | -0.1781% | -1.0% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00246 | -62.9% | 0.1548% | 0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00050 | 295.4% | 0.1468% | 0.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00150 | 92.7% | -0.1390% | -0.8% |  |
| 2017-03-20 | ESPR@2004-01-02 | ESPR | -0.00185 | 74.1% | -0.1370% | -0.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00156 | 87.7% | -0.1365% | -0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00080 | 170.8% | 0.1361% | 0.7% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.00195 | -68.8% | 0.1338% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.82

- Top 1% of name-days: -63% of the gross P&L (13% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 1.62% against 1.50%).
- Against the market: long side 0.61% a year (Sharpe 0.57), short side 0.92% (Sharpe 0.41; positive = its names lagged the market); long share 40%. Raw: long 8.44%, short -6.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 0.78% | 0.87 | 0.33 |
| mid | 43% | 0.64% | 0.72 | 0.33 |
| high | 5% | 0.08% | 0.08 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDSC@2004-01-02 | DDD | -0.048% | -3.2% | 2434 |
| GME@2004-01-02 | GME | -0.045% | -3.0% | 2285 |
| OSTK@2004-01-02 | OSTK | -0.036% | -2.4% | 2181 |
| CARA@2014-01-31 | CARA | 0.036% | 2.4% | 1336 |
| THC@2004-01-02 | THC | 0.034% | 2.3% | 2472 |
| ANGI@2011-11-17 | ANGI | -0.033% | -2.2% | 1948 |
| MED@2004-01-02 | MED | -0.031% | -2.0% | 2517 |
| ECYT@2011-02-04 |  | 0.029% | 2.0% | 939 |
| GBX@2004-01-02 | GBX | 0.029% | 1.9% | 2517 |
| ARRY@2004-01-02 |  | -0.029% | -1.9% | 1026 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00169 | 193.5% | -0.3266% | -2.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00118 | 230.9% | -0.2717% | -1.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00127 | 134.8% | -0.1716% | -1.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00149 | 112.4% | -0.1674% | -1.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00179 | 87.7% | -0.1567% | -1.0% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00156 | 95.1% | -0.1479% | -1.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00153 | 95.2% | -0.1455% | -1.0% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00225 | 64.4% | -0.1449% | -1.0% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00162 | 85.3% | -0.1385% | -0.9% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00181 | 74.3% | -0.1342% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.21 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **2,466**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
