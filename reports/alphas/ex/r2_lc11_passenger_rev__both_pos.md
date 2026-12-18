# r2_lc11_passenger_rev__both_pos

As both, positive sympathy only.

Family LC, catalogue idea LC11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.16** |
| Sharpe, gross, unsmoothed | -0.30 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.25 / -0.38 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.08 / -0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 579% / 20% / 229% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.11 |
| IC t-stat (Newey-West, 10 lags) | 0.30 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0127 / -0.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.91 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.49 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -0.93 |
| annual return, net of 5 bps | -1.17% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.18% / -0.22% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.70.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.16 | -0.13 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.30 | -0.33 |
| residual Sharpe after momentum and reversal | -0.25 | -0.19 |
| Sharpe, gross, returns clipped at ±30% | -0.08 | -0.10 |
| rank IC x 100 | 0.08 | -0.08 |
| IC t-stat | 0.30 | -0.48 |
| P&L t-stat, gross, unsmoothed | -0.91 | -1.01 |
| Sharpe, gross, best-net half-life | -0.16 | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 | -0.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.16 | **-0.25** | 0.01 | 0.06 | 0.01 |
| unsmoothed (h0) | -0.30 | -0.38 | 0.04 | 0.21 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.05 | -0.10 | 0.14 | -0.12 | -0.08 | 0.02 | -0.08 | 0.16 | 0.02 | -0.04 | -0.01 | 0.05 | 0.07 | 0.05 | 0.09 | -0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.47 | -0.30 | -20.17% | 17.53% | 139.2% |
| 2 | -1.43 | -0.26 | -6.76% | 5.31% | 42.1% |
| 5 | -1.09 | -0.26 | -3.73% | 2.59% | 20.6% |
| 10 | -0.86 | -0.24 | -2.45% | 1.51% | 12.0% |
| 20 | -0.66 | -0.19 | -1.66% | 0.93% | 7.4% |
| 40 | -0.54 | -0.16 | -1.27% | 0.63% | 5.0% |
| 60 | -0.49 | -0.16 | -1.17% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.25 | 0.21 | -0.02 | 0.10 | -0.16 | 0.39 | 0.14 | 0.47 | 0.50 | 0.11 | 0.13 | 0.16 | 0.62 | 0.31 | 0.02 | 0.20 | 0.39 | 0.25 | 0.40 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.00 | 1.22 | 0.67 | -1.92 | -3.62 | 1.22 | 0.67 |
| 2013 | -1.04 | -0.27 | -0.85 | 0.71 | -2.13 | -0.27 | -0.85 |
| 2014 | 0.56 | -0.40 | -1.05 | -0.80 | -4.97 | -0.40 | -1.05 |
| 2015 | 0.03 | 1.73 | 1.21 | -1.59 | -4.51 | 1.73 | 1.21 |
| 2016 | -0.38 | 0.65 | 0.06 | -1.13 | -4.39 | 0.65 | 0.06 |
| 2017 | 2.37 | 0.95 | 0.44 | 2.07 | -0.53 | 0.95 | 0.44 |
| 2018 | 0.63 | 0.36 | -0.11 | 0.33 | -1.96 | 0.36 | -0.11 |
| 2019 | -0.33 | 0.22 | -0.16 | -1.40 | -3.30 | 0.22 | -0.16 |
| 2020 | -1.14 | -0.49 | -0.77 | 0.02 | -1.46 | -0.49 | -0.77 |
| 2021 | -0.10 | -1.61 | -1.77 | 0.56 | -0.87 | -1.61 | -1.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.16

- Top 1% of name-days: 579% of the gross P&L (20% of the absolute contributions); top 10 names: 229%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.19% against -0.37%).
- Against the market: long side -0.18% a year (Sharpe -0.13), short side -0.22% (Sharpe -0.09; positive = its names lagged the market); long share 45%. Raw: long 7.69%, short -8.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 140% | -0.52% | -0.37 | 0.19 |
| mid | -156% | 0.58% | 0.34 | 0.28 |
| high | 116% | -0.43% | -0.24 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APHA@2018-11-02 |  | -0.594% | 158.9% | 142 |
| ACB@2018-10-23 | ACB | 0.174% | -46.5% | 336 |
| GOOGL@2014-04-03 | GOOGL | -0.172% | 46.1% | 1534 |
| GPRO@2014-06-26 | GPRO | 0.166% | -44.5% | 1244 |
| NVDA@2004-01-02 | NVDA | -0.155% | 41.5% | 2517 |
| MRNA@2018-12-07 | MRNA | -0.102% | 27.3% | 525 |
| CRON@2018-02-27 | CRON | 0.099% | -26.4% | 695 |
| CLF@2004-01-02 | CLF | -0.094% | 25.2% | 2223 |
| IPOA@2017-09-29 | SPCE | -0.091% | 24.3% | 545 |
| GOOG@2004-08-19 | GOOG | -0.086% | 22.9% | 983 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.03294 | 68.6% | -2.2599% | 60.5% |  |
| 2021-01-06 | APHA@2018-11-02 | APHA | -0.15560 | 11.9% | -1.8465% | 49.5% |  |
| 2021-01-14 | APHA@2018-11-02 | APHA | -0.05807 | 21.1% | -1.2254% | 32.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00997 | 109.7% | -1.0936% | 29.3% |  |
| 2021-02-11 | APHA@2018-11-02 | APHA | -0.02617 | -35.8% | 0.9374% | -25.1% |  |
| 2021-01-12 | SOLO@2018-08-09 | SOLO | -0.03757 | 22.7% | -0.8521% | 22.8% |  |
| 2021-06-03 | KOSS@2004-01-02 | KOSS | -0.03288 | -24.3% | 0.7987% | -21.4% |  |
| 2021-02-16 | APHA@2018-11-02 | APHA | -0.02292 | 28.3% | -0.6482% | 17.4% |  |
| 2021-01-11 | APHA@2018-11-02 | APHA | -0.09815 | 5.6% | -0.5497% | 14.7% |  |
| 2021-01-19 | APHA@2018-11-02 | APHA | -0.05188 | 9.6% | -0.4970% | 13.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.30

- Top 1% of name-days: 185% of the gross P&L (52% of the absolute contributions); top 10 names: 57%.
- Returns clipped at ±30%: gross Sharpe -0.30 (return a year -2.39% against -2.43%).
- Against the market: long side -0.47% a year (Sharpe -0.14), short side -1.93% (Sharpe -0.22; positive = its names lagged the market); long share 19%. Raw: long 6.86%, short -9.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 80% | -1.93% | -0.52 | 0.22 |
| mid | 2% | -0.04% | -0.01 | 0.23 |
| high | 19% | -0.46% | -0.08 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNX@2004-01-02 | SNX | -0.725% | 29.9% | 2142 |
| URBN@2004-01-02 | URBN | -0.684% | 28.2% | 2142 |
| MLNX@2007-02-08 |  | -0.550% | 22.7% | 1817 |
| AA@2016-11-01 | AA | 0.469% | -19.3% | 803 |
| CCXI@2012-02-08 | CCXI | 0.451% | -18.6% | 373 |
| CACC@2004-01-02 | CACC | 0.388% | -16.0% | 1821 |
| CZR@2012-02-08 |  | -0.370% | 15.2% | 1581 |
| SGH@2017-05-24 | SGH | -0.353% | 14.5% | 686 |
| NVAX@2004-01-02 | NVAX | -0.341% | 14.0% | 847 |
| IIVI@2004-01-02 | IIVI | 0.338% | -13.9% | 2142 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-08-21 | URBN@2004-01-02 | URBN | -0.36734 | 18.2% | -6.6939% | 27.6% |  |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | -0.10100 | 52.1% | -5.2632% | 21.7% |  |
| 2020-10-26 | CCXI@2012-02-08 | CCXI | -0.44266 | -9.5% | 4.2158% | -17.4% |  |
| 2020-01-16 | AA@2016-11-01 | AA | -0.34914 | -11.9% | 4.1523% | -17.1% |  |
| 2019-01-11 | SNX@2004-01-02 | SNX | -0.32179 | 12.3% | -3.9469% | 16.3% |  |
| 2021-02-02 | CACC@2004-01-02 | CACC | -0.37104 | -10.5% | 3.9007% | -16.1% |  |
| 2018-11-12 | IIVI@2004-01-02 | IIVI | -0.27121 | -12.5% | 3.3964% | -14.0% |  |
| 2017-03-01 | TRCO@2014-12-05 | TRCO | -0.40349 | 8.3% | -3.3429% | 13.8% |  |
| 2020-11-30 | NVAX@2004-01-02 | NVAX | -0.26527 | 11.0% | -2.9146% | 12.0% |  |
| 2019-02-27 | ISIS@2004-01-02 | IONS | -0.18919 | 15.1% | -2.8615% | 11.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | -0.14 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **14,576**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
