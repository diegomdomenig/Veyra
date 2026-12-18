# r2_fs78_opinc_reclass_shift__q10_sym

Recasts first shown in a 10-Q, both legs at full weight (-ro).

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.14** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.11 / 0.04 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.14 / 0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -199% / 52% / -124% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.32 |
| IC t-stat (Newey-West, 10 lags) | 0.99 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.21 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | -0.13% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.83% / -0.31% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | 0.17 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.06 | 0.11 |
| residual Sharpe after momentum and reversal | 0.11 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.14 | 0.17 |
| rank IC x 100 | 0.20 | 0.06 |
| IC t-stat | 0.99 | 0.35 |
| P&L t-stat, gross, unsmoothed | 0.21 | 0.35 |
| Sharpe, gross, best-net half-life | 0.13 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | 0.04 |
| best-net half-life | 5 | 2 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.14 | **0.11** | 0.09 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.06 | 0.04 | 0.08 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.01 | 0.07 | -0.07 | 0.01 | 0.01 | 0.10 | 0.04 | 0.09 | -0.01 | -0.06 | -0.05 | -0.06 | -0.04 | 0.06 | 0.02 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.12 | 0.06 | -0.48% | 0.49% | 3.9% |
| 2 | -0.04 | 0.14 | -0.14% | 0.42% | 3.3% |
| 5 | -0.03 | 0.13 | -0.13% | 0.40% | 3.2% |
| 10 | -0.04 | 0.12 | -0.16% | 0.38% | 3.0% |
| 20 | -0.10 | 0.07 | -0.37% | 0.36% | 2.9% |
| 40 | -0.10 | 0.06 | -0.37% | 0.34% | 2.7% |
| 60 | -0.12 | 0.05 | -0.42% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.23 | 0.25 | 0.31 | 0.34 | 0.35 | 0.32 | 0.33 | 0.33 | 0.36 | 0.35 | 0.34 | 0.37 | 0.35 | 0.32 | 0.34 | 0.33 | 0.32 | 0.29 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | -0.37 | -0.58 | -0.54 | -0.77 | -0.43 | -0.64 |
| 2013 | 0.90 | -0.78 | -0.99 | -0.82 | -1.06 | -0.81 | -1.01 |
| 2014 | -0.59 | 1.33 | 1.13 | 1.46 | 1.24 | 1.21 | 1.02 |
| 2015 | 0.63 | 0.80 | 0.61 | 0.78 | 0.58 | 0.79 | 0.60 |
| 2016 | 0.32 | 0.37 | 0.21 | 0.25 | 0.08 | 0.42 | 0.28 |
| 2017 | 0.49 | 3.23 | 3.01 | 3.11 | 2.85 | 3.29 | 3.07 |
| 2018 | -0.64 | 0.16 | -0.05 | 0.02 | -0.20 | 0.16 | -0.04 |
| 2019 | 0.97 | -0.28 | -0.45 | -0.34 | -0.53 | -0.26 | -0.42 |
| 2020 | 0.17 | -0.47 | -0.61 | -0.79 | -0.94 | -0.28 | -0.42 |
| 2021 | -0.61 | -0.93 | -1.05 | -0.79 | -0.93 | -1.09 | -1.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.14

- Top 1% of name-days: -199% of the gross P&L (52% of the absolute contributions); top 10 names: -124%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.54% against 0.53%).
- Against the market: long side 0.67% a year (Sharpe 0.24), short side -0.13% (Sharpe -0.04; positive = its names lagged the market); long share 125%. Raw: long 8.34%, short -7.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 190% | 1.00% | 0.37 | 0.31 |
| mid | -11% | -0.06% | -0.02 | 0.34 |
| high | -78% | -0.41% | -0.20 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EB@2018-09-20 | EB | 0.467% | 88.9% | 568 |
| DAR@2004-01-02 | DAR | -0.458% | -87.1% | 2453 |
| COH@2004-01-02 | TPR | -0.338% | -64.4% | 2453 |
| COHU@2004-01-02 | COHU | 0.337% | 64.1% | 962 |
| REGI@2012-01-19 | REGI | -0.331% | -63.1% | 2098 |
| MU@2004-01-02 | MU | -0.312% | -59.4% | 2453 |
| MDR@2004-01-02 | MDR | -0.287% | -54.7% | 1512 |
| NBR@2004-01-02 | NBR | 0.280% | 53.2% | 1993 |
| LEN@2004-01-02 | LEN | -0.274% | -52.2% | 2444 |
| BLNK@2018-02-14 | BLNK | 0.266% | 50.7% | 336 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-12-11 | TNS@2004-03-16 | TNS | -0.03579 | 42.6% | -1.5239% | -29.0% |  |
| 2019-07-30 | MDR@2004-01-02 | MDR | 0.04172 | -35.3% | -1.4733% | -28.1% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.03959 | -33.3% | 1.3167% | 25.1% |  |
| 2021-09-09 | GEVO@2011-02-09 | GEVO | 0.03140 | 37.1% | 1.1661% | 22.2% |  |
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.02998 | 38.3% | -1.1486% | -21.9% |  |
| 2016-02-26 | HSC@2004-01-02 | HSC | -0.02873 | -37.3% | 1.0716% | 20.4% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.02286 | 46.8% | -1.0706% | -20.4% |  |
| 2020-11-09 | EB@2018-09-20 | EB | 0.03038 | 32.2% | 0.9788% | 18.7% |  |
| 2020-03-09 | FANG@2012-10-12 | FANG | -0.02182 | -44.6% | 0.9744% | 18.6% |  |
| 2019-08-01 | CXO@2007-08-03 | CXO | 0.04285 | -22.2% | -0.9523% | -18.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.06

- Top 1% of name-days: -489% of the gross P&L (52% of the absolute contributions); top 10 names: -245%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.28% against 0.25%).
- Against the market: long side 0.42% a year (Sharpe 0.15), short side -0.16% (Sharpe -0.05; positive = its names lagged the market); long share 163%. Raw: long 7.97%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 376% | 0.94% | 0.34 | 0.31 |
| mid | -68% | -0.17% | -0.06 | 0.34 |
| high | -208% | -0.52% | -0.26 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EB@2018-09-20 | EB | 0.519% | 206.9% | 568 |
| DAR@2004-01-02 | DAR | -0.454% | -181.0% | 2445 |
| COH@2004-01-02 | TPR | -0.367% | -146.3% | 2445 |
| COHU@2004-01-02 | COHU | 0.323% | 129.0% | 962 |
| REGI@2012-01-19 | REGI | -0.316% | -126.1% | 2098 |
| MU@2004-01-02 | MU | -0.314% | -125.2% | 2445 |
| NBR@2004-01-02 | NBR | 0.294% | 117.3% | 1993 |
| LEN@2004-01-02 | LEN | -0.278% | -110.9% | 2440 |
| MDR@2004-01-02 | MDR | -0.270% | -107.8% | 1504 |
| PANL@2004-01-02 | OLED | 0.248% | 98.7% | 2432 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-12-11 | TNS@2004-03-16 | TNS | -0.03636 | 42.6% | -1.5482% | -61.8% |  |
| 2019-07-30 | MDR@2004-01-02 | MDR | 0.03946 | -35.3% | -1.3936% | -55.7% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.03962 | -33.3% | 1.3178% | 52.6% |  |
| 2020-11-09 | EB@2018-09-20 | EB | 0.03875 | 32.2% | 1.2483% | 49.9% |  |
| 2021-09-09 | GEVO@2011-02-09 | GEVO | 0.03149 | 37.1% | 1.1694% | 46.7% |  |
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.02997 | 38.3% | -1.1482% | -45.9% |  |
| 2016-02-26 | HSC@2004-01-02 | HSC | -0.02873 | -37.3% | 1.0716% | 42.8% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.02285 | 46.8% | -1.0700% | -42.7% |  |
| 2019-02-07 | VVV@2016-09-23 | VVV | 0.04858 | -20.9% | -1.0132% | -40.5% |  |
| 2020-03-09 | FANG@2012-10-12 | FANG | -0.02183 | -44.6% | 0.9744% | 38.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.05 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **39,832**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
