# r2_nw39_channel_reaction_drift__posthoc_resign

Post-hoc (signs fitted on the ex event study): the composite over all 12 groups with +z for MNA, RUM, MGT, CON, GUID, INS, SHORT, ASSET and -z for CAP, PAY, FDA, LEG.

Family NW, catalogue idea NW39; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.48 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.45 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 57% / 16% / -44% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 1.10 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 1.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.08 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.75 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.04 |
| Sharpe, net, traded one session later | -0.85 |
| Sharpe, net of the cost model ($100M) | -3.24 |
| annual return, net of 5 bps | -2.48% |
| daily turnover | 25.6% |
| cost-model cost a year | 11.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.35% / 1.34% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.39 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.37 | 0.39 |
| residual Sharpe after momentum and reversal | 0.48 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.47 |
| rank IC x 100 | 0.05 | 0.07 |
| IC t-stat | 1.10 | 1.57 |
| P&L t-stat, gross, unsmoothed | 1.08 | 1.18 |
| Sharpe, gross, best-net half-life | 0.30 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.75 | -0.66 |
| best-net half-life | 2 | 2 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.37 | **0.48** | -0.01 | -0.15 | 0.02 |
| unsmoothed (h0) | 0.37 | 0.48 | -0.01 | -0.15 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.10 | -0.06 | 0.01 | -0.00 | -0.06 | -0.02 | 0.09 | -0.00 | 0.01 | 0.03 | -0.03 | -0.00 | -0.02 | -0.03 | 0.02 | -0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.04 | 0.37 | -4.38% | 5.68% | 45.1% |
| 2 | -0.75 | 0.30 | -2.48% | 3.22% | 25.6% |
| 5 | -0.89 | 0.00 | -2.36% | 2.11% | 16.8% |
| 10 | -1.00 | -0.24 | -2.18% | 1.42% | 11.3% |
| 20 | -1.00 | -0.36 | -1.84% | 0.93% | 7.4% |
| 40 | -0.96 | -0.43 | -1.62% | 0.65% | 5.2% |
| 60 | -0.94 | -0.45 | -1.55% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.08 | -0.00 | 0.05 | 0.01 | 0.05 | -0.01 | -0.04 | -0.11 | -0.09 | -0.07 | -0.06 | -0.05 | -0.11 | -0.08 | -0.09 | -0.09 | -0.03 | 0.00 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 0.51 | -1.26 | 0.51 | -1.26 | -0.31 | -1.58 |
| 2013 | 0.14 | -1.15 | -2.86 | -1.15 | -2.86 | -0.87 | -2.06 |
| 2014 | 0.01 | 1.25 | -0.72 | 1.25 | -0.72 | 0.70 | -0.70 |
| 2015 | 0.21 | 2.25 | 0.64 | 2.25 | 0.64 | 2.91 | 1.72 |
| 2016 | -0.03 | -0.19 | -1.56 | -0.19 | -1.56 | -0.82 | -1.85 |
| 2017 | 0.08 | 0.41 | -1.10 | 0.41 | -1.10 | 0.12 | -0.96 |
| 2018 | -0.11 | 0.21 | -1.21 | 0.21 | -1.21 | 0.05 | -0.99 |
| 2019 | -0.15 | -1.26 | -2.53 | -1.26 | -2.53 | -1.44 | -2.43 |
| 2020 | 0.23 | 1.08 | 0.02 | 1.08 | 0.02 | 1.04 | 0.25 |
| 2021 | 0.08 | 0.79 | -0.39 | 0.79 | -0.39 | 1.54 | 0.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.37

- Top 1% of name-days: 57% of the gross P&L (16% of the absolute contributions); top 10 names: -44%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 1.77% against 1.54%).
- Against the market: long side 0.18% a year (Sharpe 0.05), short side 1.36% (Sharpe 0.38; positive = its names lagged the market); long share 12%. Raw: long 8.07%, short -6.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | 1.10% | 0.47 | 0.23 |
| mid | 41% | 0.64% | 0.23 | 0.30 |
| high | -12% | -0.19% | -0.07 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | -0.411% | -26.6% | 96 |
| CCXI@2012-02-08 | CCXI | -0.215% | -14.0% | 59 |
| PCG@2004-01-02 | PCG | -0.198% | -12.8% | 591 |
| EDIT@2016-02-03 | EDIT | -0.167% | -10.8% | 212 |
| AVII@2004-01-02 | SRPT | 0.163% | 10.6% | 689 |
| OMER@2009-10-08 | OMER | 0.146% | 9.5% | 413 |
| MMR@2004-01-02 | MMR | -0.142% | -9.2% | 46 |
| ZONA@2004-01-02 | RPRX | 0.140% | 9.1% | 119 |
| VRX@2004-01-02 | BHC | -0.139% | -9.0% | 974 |
| PTIE@2004-01-02 | SAVA | 0.139% | 9.0% | 50 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.03232 | 57.0% | -1.8422% | -11.9% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.02149 | 73.9% | 1.5868% | 10.3% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.01649 | 87.0% | -1.4345% | -9.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.01424 | 96.0% | -1.3664% | -8.9% |  |
| 2019-11-18 | I@2013-04-18 | I | -0.02924 | -40.1% | 1.1729% | 7.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.01220 | 92.7% | 1.1309% | 7.3% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.01704 | -61.9% | -1.0559% | -6.8% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.01247 | 83.4% | -1.0401% | -6.7% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | 0.01730 | 55.9% | 0.9678% | 6.3% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00885 | 103.9% | -0.9191% | -6.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.00 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **77,324**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
