# r2_fs78_opinc_reclass_shift__q10_up_res

Interim (10-Q) upward leg residualised among event names on operating margin, its change and (op_income - pretax_income) / revenue.

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.07** |
| Sharpe, gross, unsmoothed | -0.31 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.09 / -0.31 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.07 / -0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 2108% / 48% / 844% |
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 0.77 |
| IC t-stat (Newey-West, 10 lags) | 2.17 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0127 / -2.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -0.83% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / -0.93% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 59% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.07 | -0.04 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.31 | -0.27 |
| residual Sharpe after momentum and reversal | -0.09 | -0.07 |
| Sharpe, gross, returns clipped at ±30% | -0.07 | -0.05 |
| rank IC x 100 | 0.42 | 0.41 |
| IC t-stat | 2.17 | 1.95 |
| P&L t-stat, gross, unsmoothed | -1.04 | -0.90 |
| Sharpe, gross, best-net half-life | -0.07 | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.07 | **-0.09** | 0.09 | -0.03 | 0.01 |
| unsmoothed (h0) | -0.31 | -0.31 | 0.04 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.08 | 0.06 | -0.02 | -0.03 | -0.00 | 0.09 | 0.05 | 0.09 | 0.03 | -0.05 | -0.07 | -0.13 | -0.03 | 0.14 | 0.04 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.51 | -0.31 | -1.90% | 0.58% | 4.6% |
| 2 | -0.51 | -0.32 | -1.85% | 0.48% | 3.8% |
| 5 | -0.42 | -0.26 | -1.55% | 0.42% | 3.4% |
| 10 | -0.38 | -0.22 | -1.41% | 0.39% | 3.1% |
| 20 | -0.35 | -0.19 | -1.30% | 0.38% | 3.0% |
| 40 | -0.29 | -0.13 | -1.07% | 0.35% | 2.8% |
| 60 | -0.22 | -0.07 | -0.83% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.41 | 0.34 | 0.27 | 0.27 | 0.26 | 0.29 | 0.25 | 0.25 | 0.28 | 0.35 | 0.31 | 0.28 | 0.25 | 0.28 | 0.34 | 0.33 | 0.25 | 0.23 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | -0.30 | -0.42 | -0.04 | -0.19 | -0.30 | -0.42 |
| 2013 | 0.28 | 0.01 | -0.16 | -0.25 | -0.56 | 0.01 | -0.16 |
| 2014 | 0.31 | 0.34 | 0.18 | 0.57 | 0.32 | 0.34 | 0.18 |
| 2015 | 0.75 | 0.48 | 0.29 | 0.70 | 0.43 | 0.48 | 0.29 |
| 2016 | 0.44 | -1.18 | -1.35 | -1.71 | -1.90 | -1.18 | -1.35 |
| 2017 | 0.55 | 2.11 | 1.94 | 1.14 | 0.86 | 2.11 | 1.94 |
| 2018 | -0.19 | -0.40 | -0.59 | -0.40 | -0.69 | -0.40 | -0.59 |
| 2019 | -0.34 | -0.48 | -0.64 | -0.87 | -1.00 | -0.48 | -0.64 |
| 2020 | 1.26 | -0.54 | -0.67 | -1.09 | -1.25 | -0.54 | -0.67 |
| 2021 | 0.01 | -0.11 | -0.27 | -0.15 | -0.32 | -0.11 | -0.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.07

- Top 1% of name-days: 2108% of the gross P&L (48% of the absolute contributions); top 10 names: 844%.
- Returns clipped at ±30%: gross Sharpe -0.07 (return a year -0.25% against -0.25%).
- Against the market: long side 0.68% a year (Sharpe 0.32), short side -0.93% (Sharpe -0.26; positive = its names lagged the market); long share -270%. Raw: long 8.23%, short -8.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | -0.07% | -0.03 | 0.29 |
| mid | -275% | 0.70% | 0.23 | 0.33 |
| high | 346% | -0.88% | -0.37 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DAR@2004-01-02 | DAR | -0.535% | 210.8% | 2301 |
| REXX@2007-07-25 | REXX | 0.475% | -187.1% | 752 |
| MU@2004-01-02 | MU | -0.460% | 181.3% | 2301 |
| FANG@2012-10-12 | FANG | -0.450% | 177.2% | 1949 |
| AVLR@2018-06-15 | AVLR | -0.350% | 137.9% | 540 |
| COH@2004-01-02 | TPR | -0.290% | 114.2% | 2301 |
| LEN@2004-01-02 | LEN | -0.275% | 108.4% | 2301 |
| AXK@2004-01-02 | AXDX | -0.257% | 101.0% | 1238 |
| STEI@2004-01-02 |  | -0.244% | 95.9% | 416 |
| MDP@2004-01-02 |  | 0.243% | -95.8% | 2301 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.04732 | 38.3% | -1.8127% | 71.5% |  |
| 2012-12-11 | TNS@2004-03-16 | TNS | -0.03843 | 42.6% | -1.6366% | 64.5% |  |
| 2020-03-09 | FANG@2012-10-12 | FANG | 0.03272 | -44.6% | -1.4610% | 57.6% |  |
| 2013-05-29 | STEI@2004-01-02 | STEI | -0.04072 | 33.2% | -1.3505% | 53.2% |  |
| 2021-11-08 | CRON@2018-02-27 | CRON | 0.04805 | 25.7% | 1.2327% | -48.6% |  |
| 2013-04-23 | VECO@2004-01-02 | VECO | -0.06850 | 16.4% | -1.1223% | 44.2% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.02169 | 46.8% | -1.0158% | 40.0% |  |
| 2020-03-09 | PE@2014-05-23 | PE | 0.02338 | -39.0% | -0.9114% | 35.9% |  |
| 2021-08-06 | SWCH@2017-10-06 | SWCH | 0.04590 | 19.7% | 0.9063% | -35.7% |  |
| 2020-03-09 | NGVT@2016-05-16 | NGVT | -0.04554 | -19.6% | 0.8935% | -35.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.31

- Top 1% of name-days: 431% of the gross P&L (52% of the absolute contributions); top 10 names: 199%.
- Returns clipped at ±30%: gross Sharpe -0.33 (return a year -1.18% against -1.14%).
- Against the market: long side 0.02% a year (Sharpe 0.01), short side -1.16% (Sharpe -0.34; positive = its names lagged the market); long share -2%. Raw: long 5.21%, short -6.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | -0.30% | -0.12 | 0.25 |
| mid | -34% | 0.39% | 0.16 | 0.27 |
| high | 108% | -1.22% | -0.53 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FANG@2012-10-12 | FANG | -0.519% | 45.7% | 1593 |
| MU@2004-01-02 | MU | -0.518% | 45.6% | 1945 |
| AVLR@2018-06-15 | AVLR | -0.488% | 43.0% | 358 |
| HSC@2004-01-02 | HSC | 0.306% | -27.0% | 1538 |
| DAR@2004-01-02 | DAR | -0.294% | 25.9% | 1945 |
| COH@2004-01-02 | TPR | -0.290% | 25.5% | 1945 |
| REXX@2007-07-25 | REXX | 0.286% | -25.2% | 752 |
| MDR@2004-01-02 | MDR | -0.276% | 24.3% | 1251 |
| AXK@2004-01-02 | AXDX | -0.249% | 21.9% | 944 |
| ROG@2004-01-02 | ROG | -0.223% | 19.6% | 1945 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-12-11 | TNS@2004-03-16 | TNS | -0.04486 | 42.6% | -1.9104% | 16.8% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | 0.03876 | 46.8% | 1.8150% | -16.0% |  |
| 2020-03-09 | FANG@2012-10-12 | FANG | 0.03549 | -44.6% | -1.5844% | 14.0% |  |
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.03938 | 38.3% | -1.5086% | 13.3% |  |
| 2016-02-26 | HSC@2004-01-02 | HSC | -0.03963 | -37.3% | 1.4780% | -13.0% |  |
| 2013-05-29 | STEI@2004-01-02 | STEI | -0.04285 | 33.2% | -1.4209% | 12.5% |  |
| 2020-03-09 | PE@2014-05-23 | PE | 0.03567 | -39.0% | -1.3905% | 12.3% |  |
| 2020-03-24 | COH@2004-01-02 | TPR | 0.03715 | 29.7% | 1.1027% | -9.7% |  |
| 2020-03-18 | COHU@2004-01-02 | COHU | -0.04214 | -25.5% | 1.0757% | -9.5% |  |
| 2020-04-02 | PE@2014-05-23 | PE | 0.04295 | 24.5% | 1.0524% | -9.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.47 | 0.53 |

## Trials

Trials in this window, every evaluation counted: **40,756**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
