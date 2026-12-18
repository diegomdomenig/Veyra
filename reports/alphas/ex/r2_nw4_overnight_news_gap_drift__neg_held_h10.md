# r2_nw4_overnight_news_gap_drift__neg_held_h10

As __neg_h10 where the open -> 15:30 move of t extended the gap (still falling at 15:30).

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.58** |
| Sharpe, gross, unsmoothed | -0.33 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.63 / -0.18 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.64 / -0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -178% / 36% / 26% |
| rank IC (1 session ahead), mean | 0.0083 |
| IC information ratio, annualised | 1.37 |
| IC t-stat (Newey-West, 10 lags) | 1.00 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0424 / 2.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 0.84% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / 0.93% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 3% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.40 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.33 | -0.44 |
| residual Sharpe after momentum and reversal | 0.63 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.46 |
| rank IC x 100 | 0.83 | 0.35 |
| IC t-stat | 1.00 | 0.46 |
| P&L t-stat, gross, unsmoothed | -1.10 | -1.30 |
| Sharpe, gross, best-net half-life | 0.58 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.58 | **0.63** | 0.03 | -0.06 | 0.01 |
| unsmoothed (h0) | -0.33 | -0.18 | -0.01 | -0.04 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.05 | -0.00 | 0.05 | -0.05 | -0.08 | 0.04 | 0.05 | 0.01 | 0.07 | -0.00 | -0.02 | 0.02 | -0.02 | 0.04 | 0.02 | 0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.67 | -0.33 | -0.52% | 0.26% | 2.0% |
| 2 | -0.44 | -0.22 | -0.44% | 0.21% | 1.6% |
| 5 | -0.17 | 0.03 | -0.19% | 0.21% | 1.7% |
| 10 | 0.08 | 0.27 | 0.10% | 0.22% | 1.8% |
| 20 | 0.20 | 0.40 | 0.31% | 0.25% | 2.0% |
| 40 | 0.06 | 0.27 | 0.13% | 0.29% | 2.3% |
| 60 | 0.37 | 0.58 | 0.84% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.83 | -0.08 | 0.90 | 0.58 | -1.21 | -1.42 | -0.79 | -1.37 | -1.24 | 0.90 | 2.04 | 1.78 | 1.45 | 1.11 | 0.87 | 0.11 | 0.34 | 0.43 | 1.68 | 1.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | -0.72 | -1.02 | -0.64 | -1.19 | -0.72 | -1.02 |
| 2013 | 0.07 | 0.51 | 0.28 | -0.10 | -0.51 | 0.51 | 0.28 |
| 2014 | -0.14 | 2.37 | 2.15 | -1.05 | -1.46 | 2.37 | 2.15 |
| 2015 | -0.83 | 0.48 | 0.25 | -0.35 | -0.68 | 0.48 | 0.25 |
| 2016 | -0.73 | 0.70 | 0.49 | -0.20 | -0.67 | 0.70 | 0.49 |
| 2017 | -6.93 | 1.12 | 0.90 | 1.42 | -1.04 | 1.12 | 0.90 |
| 2018 | 3.41 | 0.09 | -0.11 | 0.03 | -0.33 | 0.09 | -0.11 |
| 2019 | 1.74 | -0.40 | -0.60 | 0.17 | -0.33 | -0.40 | -0.60 |
| 2020 | 2.65 | 0.57 | 0.33 | -0.87 | -1.13 | 0.57 | 0.33 |
| 2021 | 4.96 | 1.06 | 0.88 | -0.46 | -0.96 | 1.06 | 0.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.58

- Top 1% of name-days: -178% of the gross P&L (36% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.38% against 1.34%).
- Against the market: long side 0.40% a year (Sharpe 0.30), short side 0.93% (Sharpe 0.35; positive = its names lagged the market); long share 30%. Raw: long 5.93%, short -4.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -26% | -0.35% | -0.24 | 0.18 |
| mid | 55% | 0.73% | 0.48 | 0.21 |
| high | 71% | 0.95% | 0.77 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | 0.199% | 14.9% | 387 |
| MCRB@2015-06-26 | MCRB | 0.178% | 13.3% | 397 |
| ITCI@2014-01-31 | ITCI | -0.163% | -12.2% | 1066 |
| WFR@2004-01-02 | SUNE | 0.121% | 9.1% | 354 |
| AM@2014-11-05 | AM | 0.121% | 9.1% | 223 |
| AVXS@2016-02-11 |  | -0.113% | -8.5% | 167 |
| PCG@2004-01-02 | PCG | -0.106% | -7.9% | 1661 |
| SDRL@2010-04-15 | SDRL | 0.102% | 7.7% | 774 |
| DXC@2017-04-03 | DXC | 0.099% | 7.4% | 541 |
| AL@2011-04-19 | AL | -0.096% | -7.2% | 1487 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00805 | 193.5% | -1.5580% | -11.7% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.01676 | -61.8% | 1.0366% | 7.8% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.01205 | 81.6% | -0.9828% | -7.4% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00775 | 92.5% | -0.7170% | -5.4% |  |
| 2019-11-13 | CDLX@2018-02-09 | CDLX | -0.01608 | 42.9% | -0.6898% | -5.2% |  |
| 2020-03-24 | AL@2011-04-19 | AL | -0.01417 | 45.4% | -0.6426% | -4.8% |  |
| 2018-12-20 | GTHX@2017-05-17 | GTHX | -0.01458 | -42.6% | 0.6209% | 4.7% |  |
| 2014-05-30 | BLOX@2012-04-20 | BLOX | -0.01653 | -36.8% | 0.6091% | 4.6% |  |
| 2016-01-15 | AVII@2004-01-02 | SRPT | -0.01106 | -54.9% | 0.6067% | 4.5% |  |
| 2017-05-22 | PBYI@2012-10-19 | PBYI | -0.01535 | 39.2% | -0.6011% | -4.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.33

- Top 1% of name-days: 627% of the gross P&L (43% of the absolute contributions); top 10 names: 169%.
- Returns clipped at ±30%: gross Sharpe -0.36 (return a year -0.27% against -0.25%).
- Against the market: long side 0.15% a year (Sharpe 0.30), short side -0.40% (Sharpe -0.43; positive = its names lagged the market); long share -60%. Raw: long 1.71%, short -1.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | 0.01% | 0.03 | 0.01 |
| mid | 6% | -0.01% | -0.03 | 0.01 |
| high | 98% | -0.25% | -0.51 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SHOP@2015-05-21 | SHOP | -0.079% | 31.3% | 45 |
| AL@2011-04-19 | AL | -0.073% | 29.1% | 80 |
| EAT@2004-01-02 | EAT | -0.061% | 24.1% | 83 |
| VAC@2011-11-22 | VAC | -0.047% | 18.7% | 80 |
| MPCw@2011-06-23 | MPC | -0.046% | 18.2% | 80 |
| EXAS@2004-01-02 | EXAS | 0.044% | -17.6% | 83 |
| CCL@2004-01-02 | CCL | -0.043% | 17.0% | 83 |
| CMI@2004-01-02 | CMI | -0.042% | 16.8% | 83 |
| RUTH@2005-08-09 | RUTH | -0.041% | 16.2% | 32 |
| HTWR@2009-02-25 | HTWR | -0.037% | 14.9% | 38 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-24 | AL@2011-04-19 | AL | -0.01270 | 45.4% | -0.5762% | 22.9% |  |
| 2020-03-24 | ATH@2016-12-09 | ATH | -0.01271 | 30.2% | -0.3841% | 15.3% |  |
| 2020-04-08 | SGMS@2004-01-02 | SGMS | -0.01564 | 20.9% | -0.3269% | 13.0% |  |
| 2015-10-08 | EXAS@2004-01-02 | EXAS | -0.01433 | -22.2% | 0.3175% | -12.6% |  |
| 2020-03-24 | VVI@2004-01-02 | VVI | -0.01306 | 24.1% | -0.3153% | 12.6% |  |
| 2020-03-24 | F@2004-01-02 | F | -0.01254 | 23.4% | -0.2939% | 11.7% |  |
| 2020-03-20 | CCL@2004-01-02 | CCL | -0.01376 | 20.0% | -0.2751% | 11.0% |  |
| 2020-03-24 | CMI@2004-01-02 | CMI | -0.01291 | 21.1% | -0.2731% | 10.9% |  |
| 2020-04-06 | SGMS@2004-01-02 | SGMS | -0.00970 | 27.6% | -0.2677% | 10.7% |  |
| 2020-03-20 | VAC@2011-11-22 | VAC | -0.01438 | 18.2% | -0.2614% | 10.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.43 | 0.74 |

## Trials

Trials in this window, every evaluation counted: **43,374**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
