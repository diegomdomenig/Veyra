# r2_fs78_opinc_reclass_shift__q10

As the main score, recasts first shown in a 10-Q only.

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.05** |
| Sharpe, gross, unsmoothed | -0.01 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.01 / -0.04 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.04 / -0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -830% / 52% / -408% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.22 |
| IC t-stat (Newey-West, 10 lags) | 0.68 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0013 / -0.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.02 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | -0.49% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.49% / -0.30% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.05 | 0.09 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | -0.01 | 0.04 |
| residual Sharpe after momentum and reversal | 0.01 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.04 | 0.08 |
| rank IC x 100 | 0.13 | 0.05 |
| IC t-stat | 0.68 | 0.31 |
| P&L t-stat, gross, unsmoothed | -0.02 | 0.14 |
| Sharpe, gross, best-net half-life | 0.05 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.04 |
| best-net half-life | 2 | 2 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.05 | **0.01** | 0.07 | 0.01 | 0.01 |
| unsmoothed (h0) | -0.01 | -0.04 | 0.06 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.01 | 0.07 | -0.06 | 0.00 | 0.01 | 0.08 | 0.02 | 0.08 | 0.00 | -0.06 | -0.05 | -0.06 | -0.04 | 0.07 | 0.02 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.20 | -0.01 | -0.76% | 0.49% | 3.9% |
| 2 | -0.13 | 0.05 | -0.49% | 0.42% | 3.3% |
| 5 | -0.14 | 0.03 | -0.53% | 0.40% | 3.2% |
| 10 | -0.15 | 0.01 | -0.57% | 0.38% | 3.0% |
| 20 | -0.20 | -0.04 | -0.75% | 0.36% | 2.9% |
| 40 | -0.18 | -0.01 | -0.64% | 0.34% | 2.7% |
| 60 | -0.17 | -0.01 | -0.60% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.17 | 0.19 | 0.22 | 0.25 | 0.25 | 0.23 | 0.25 | 0.26 | 0.30 | 0.30 | 0.31 | 0.34 | 0.32 | 0.29 | 0.30 | 0.28 | 0.27 | 0.26 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | -0.37 | -0.58 | -0.54 | -0.77 | -0.37 | -0.58 |
| 2013 | 0.88 | -0.67 | -0.88 | -0.70 | -0.93 | -0.67 | -0.88 |
| 2014 | -0.87 | 1.61 | 1.41 | 1.74 | 1.51 | 1.61 | 1.41 |
| 2015 | 0.71 | 0.56 | 0.36 | 0.52 | 0.31 | 0.56 | 0.36 |
| 2016 | 0.32 | 0.37 | 0.21 | 0.25 | 0.08 | 0.37 | 0.21 |
| 2017 | 0.49 | 3.23 | 3.01 | 3.11 | 2.85 | 3.23 | 3.01 |
| 2018 | -0.96 | -0.19 | -0.41 | -0.18 | -0.43 | -0.19 | -0.41 |
| 2019 | 0.59 | -0.81 | -0.97 | -0.79 | -0.98 | -0.81 | -0.97 |
| 2020 | 0.34 | -0.41 | -0.56 | -0.73 | -0.89 | -0.41 | -0.56 |
| 2021 | -0.43 | -1.01 | -1.14 | -0.88 | -1.02 | -1.01 | -1.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.05

- Top 1% of name-days: -830% of the gross P&L (52% of the absolute contributions); top 10 names: -408%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.17% against 0.18%).
- Against the market: long side 0.49% a year (Sharpe 0.18), short side -0.30% (Sharpe -0.09; positive = its names lagged the market); long share 259%. Raw: long 8.16%, short -7.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 378% | 0.68% | 0.26 | 0.31 |
| mid | -46% | -0.08% | -0.03 | 0.34 |
| high | -232% | -0.42% | -0.20 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EB@2018-09-20 | EB | 0.470% | 262.3% | 568 |
| DAR@2004-01-02 | DAR | -0.460% | -256.5% | 2453 |
| REGI@2012-01-19 | REGI | -0.342% | -190.9% | 2098 |
| COH@2004-01-02 | TPR | -0.339% | -188.9% | 2453 |
| MU@2004-01-02 | MU | -0.312% | -174.1% | 2453 |
| MDR@2004-01-02 | MDR | -0.284% | -158.4% | 1512 |
| NBR@2004-01-02 | NBR | 0.280% | 156.0% | 1993 |
| LEN@2004-01-02 | LEN | -0.275% | -153.3% | 2444 |
| BLNK@2018-02-14 | BLNK | 0.267% | 149.1% | 336 |
| PANL@2004-01-02 | OLED | 0.262% | 146.4% | 2432 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-12-11 | TNS@2004-03-16 | TNS | -0.03579 | 42.6% | -1.5239% | -85.1% |  |
| 2019-07-30 | MDR@2004-01-02 | MDR | 0.04172 | -35.3% | -1.4733% | -82.3% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.03959 | -33.3% | 1.3167% | 73.6% |  |
| 2021-09-09 | GEVO@2011-02-09 | GEVO | 0.03266 | 37.1% | 1.2127% | 67.7% |  |
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.02998 | 38.3% | -1.1486% | -64.2% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.02295 | 46.8% | -1.0746% | -60.0% |  |
| 2016-02-26 | HSC@2004-01-02 | HSC | -0.02873 | -37.3% | 1.0716% | 59.9% |  |
| 2020-03-09 | FANG@2012-10-12 | FANG | -0.02211 | -44.6% | 0.9871% | 55.1% |  |
| 2020-11-09 | EB@2018-09-20 | EB | 0.03031 | 32.2% | 0.9765% | 54.5% |  |
| 2019-08-01 | CXO@2007-08-03 | CXO | 0.04285 | -22.2% | -0.9523% | -53.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.01

- Top 1% of name-days: 7783% of the gross P&L (52% of the absolute contributions); top 10 names: 5928%.
- Returns clipped at ±30%: gross Sharpe -0.00 (return a year -0.02% against -0.02%).
- Against the market: long side 0.27% a year (Sharpe 0.10), short side -0.28% (Sharpe -0.08; positive = its names lagged the market); long share -2678%. Raw: long 7.81%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3299% | 0.66% | 0.25 | 0.31 |
| mid | 737% | -0.15% | -0.05 | 0.34 |
| high | 2662% | -0.53% | -0.26 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EB@2018-09-20 | EB | 0.522% | -2597.8% | 568 |
| DAR@2004-01-02 | DAR | -0.455% | 2262.5% | 2445 |
| COH@2004-01-02 | TPR | -0.367% | 1828.3% | 2445 |
| REGI@2012-01-19 | REGI | -0.325% | 1617.4% | 2098 |
| MU@2004-01-02 | MU | -0.314% | 1564.0% | 2445 |
| NBR@2004-01-02 | NBR | 0.293% | -1461.0% | 1993 |
| LEN@2004-01-02 | LEN | -0.279% | 1386.3% | 2440 |
| MDR@2004-01-02 | MDR | -0.270% | 1345.0% | 1504 |
| PANL@2004-01-02 | OLED | 0.247% | -1231.3% | 2432 |
| MDP@2004-01-02 |  | -0.244% | 1214.4% | 2445 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-12-11 | TNS@2004-03-16 | TNS | -0.03636 | 42.6% | -1.5482% | 771.5% |  |
| 2019-07-30 | MDR@2004-01-02 | MDR | 0.03946 | -35.3% | -1.3936% | 694.5% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.03962 | -33.3% | 1.3178% | -656.7% |  |
| 2020-11-09 | EB@2018-09-20 | EB | 0.03875 | 32.2% | 1.2482% | -622.1% |  |
| 2021-09-09 | GEVO@2011-02-09 | GEVO | 0.03275 | 37.1% | 1.2160% | -606.0% |  |
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.02997 | 38.3% | -1.1482% | 572.2% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.02292 | 46.8% | -1.0736% | 535.0% |  |
| 2016-02-26 | HSC@2004-01-02 | HSC | -0.02873 | -37.3% | 1.0716% | -534.0% |  |
| 2021-11-08 | CRON@2018-02-27 | CRON | -0.03885 | 25.7% | -0.9966% | 496.7% |  |
| 2020-03-09 | FANG@2012-10-12 | FANG | -0.02211 | -44.6% | 0.9872% | -492.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.00 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **39,076**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
