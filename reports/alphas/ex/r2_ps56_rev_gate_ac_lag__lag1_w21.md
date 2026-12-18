# r2_ps56_rev_gate_ac_lag__lag1_w21

Doubt test at w = 21: the close-panel lag-1 gate, z(t-1) * clip(rho_1)/0.3.

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.30** |
| Sharpe, gross, unsmoothed | -0.22 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.52 / -0.09 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.22 / -0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 233% / 15% / 0% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.11 |
| IC t-stat (Newey-West, 10 lags) | 0.35 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.71 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.43 |
| Sharpe, net, traded one session later | -1.41 |
| Sharpe, net of the cost model ($100M) | -4.42 |
| annual return, net of 5 bps | -2.16% |
| daily turnover | 18.7% |
| cost-model cost a year | 7.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.04% / 0.47% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.17 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.22 | -0.20 |
| residual Sharpe after momentum and reversal | 0.52 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.22 | 0.12 |
| rank IC x 100 | 0.02 | 0.02 |
| IC t-stat | 0.35 | 0.24 |
| P&L t-stat, gross, unsmoothed | -0.71 | -0.68 |
| Sharpe, gross, best-net half-life | 0.30 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.43 | -1.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.30 | **0.52** | -0.12 | -0.03 | 0.13 |
| unsmoothed (h0) | -0.22 | -0.09 | -0.00 | -0.05 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.00 | -0.02 | 0.01 | 0.02 | 0.05 | -0.34 | 0.09 | -0.18 | -0.15 | 0.10 | 0.09 | 0.03 | 0.02 | -0.08 | 0.17 | -1.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -13.52 | -0.22 | -16.81% | 16.28% | 129.2% |
| 2 | -8.45 | -0.22 | -11.05% | 10.51% | 83.4% |
| 5 | -5.97 | -0.16 | -7.65% | 7.19% | 57.1% |
| 10 | -4.29 | -0.06 | -5.53% | 5.21% | 41.4% |
| 20 | -2.93 | 0.06 | -3.93% | 3.76% | 29.8% |
| 40 | -1.88 | 0.23 | -2.68% | 2.76% | 21.9% |
| 60 | -1.43 | 0.30 | -2.16% | 2.35% | 18.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | -0.03 | -0.01 | 0.02 | -0.10 | -0.01 | -0.06 | -0.06 | -0.04 | 0.02 | -0.02 | -0.01 | -0.03 | -0.01 | -0.08 | -0.01 | -0.00 | -0.02 | -0.10 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 2.83 | 0.94 | 1.88 | -17.56 | 2.83 | 0.94 |
| 2013 | 0.05 | 2.34 | -0.32 | 0.34 | -21.76 | 2.34 | -0.32 |
| 2014 | -0.09 | -0.04 | -2.27 | -2.22 | -19.73 | -0.04 | -2.27 |
| 2015 | -0.09 | -0.61 | -2.26 | -1.00 | -16.46 | -0.61 | -2.26 |
| 2016 | -0.21 | 0.62 | -1.59 | -1.58 | -15.51 | 0.62 | -1.59 |
| 2017 | 0.25 | -1.49 | -3.69 | 0.90 | -17.67 | -1.49 | -3.69 |
| 2018 | 0.17 | 0.42 | -1.60 | 1.89 | -15.51 | 0.42 | -1.60 |
| 2019 | 0.08 | 0.03 | -1.79 | 0.97 | -14.17 | 0.03 | -1.79 |
| 2020 | -0.20 | 0.14 | -1.03 | -1.20 | -8.08 | 0.14 | -1.03 |
| 2021 | -0.02 | -0.24 | -1.49 | -0.19 | -11.93 | -0.24 | -1.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.30

- Top 1% of name-days: 233% of the gross P&L (15% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.31% against 0.44%).
- Against the market: long side -0.04% a year (Sharpe -0.04), short side 0.47% (Sharpe 0.48; positive = its names lagged the market); long share -10%. Raw: long 7.83%, short -7.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.15% | 0.17 | 0.34 |
| mid | 21% | 0.09% | 0.10 | 0.33 |
| high | 45% | 0.20% | 0.27 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGRY@2015-10-01 | SGRY | -0.065% | -14.6% | 464 |
| IDIX@2004-07-22 |  | 0.056% | 12.6% | 229 |
| AMC@2013-12-18 | AMC | 0.050% | 11.3% | 1491 |
| SI@2019-11-07 | SI | 0.050% | 11.3% | 232 |
| UNT@2004-01-02 | UNT | -0.048% | -10.9% | 1929 |
| GERN@2004-01-02 | GERN | 0.042% | 9.5% | 81 |
| MVIS@2004-01-02 | MVIS | -0.042% | -9.4% | 232 |
| CD@2004-01-02 | CAR | -0.042% | -9.4% | 2517 |
| PTC@2004-01-02 | PAR | -0.040% | -8.9% | 442 |
| MOXC@2016-11-15 | MOXC | 0.039% | 8.7% | 85 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.01575 | -41.2% | 0.6488% | 14.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00323 | 109.7% | 0.3539% | 8.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00176 | 199.7% | 0.3516% | 7.9% |  |
| 2012-01-09 | IDIX@2004-07-22 | IDIX | 0.00904 | 37.0% | 0.3348% | 7.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00186 | 171.6% | 0.3198% | 7.2% |  |
| 2013-03-04 | FOE@2004-01-02 | FOE | 0.00862 | 30.8% | 0.2654% | 6.0% |  |
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.00506 | -48.6% | -0.2455% | -5.5% |  |
| 2021-01-05 | MARA@2014-07-28 | MARA | -0.01045 | 23.4% | -0.2448% | -5.5% |  |
| 2018-08-02 | STAA@2004-01-02 | STAA | -0.01114 | 21.5% | -0.2391% | -5.4% |  |
| 2021-06-02 | DPHC@2019-04-17 | RIDE | -0.01201 | 19.7% | -0.2371% | -5.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.22

- Top 1% of name-days: 140% of the gross P&L (11% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe -0.23 (return a year -0.27% against -0.27%).
- Against the market: long side -0.27% a year (Sharpe -0.37), short side 0.00% (Sharpe 0.00; positive = its names lagged the market); long share 100%. Raw: long 7.61%, short -7.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 96% | -0.26% | -0.35 | 0.34 |
| mid | 8% | -0.02% | -0.03 | 0.33 |
| high | -4% | 0.01% | 0.02 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UIS@2004-01-02 | UIS | 0.037% | -13.5% | 2517 |
| ESPR@2013-06-26 | ESPR | -0.033% | 12.2% | 1762 |
| OSTK@2004-01-02 | OSTK | -0.032% | 11.9% | 2180 |
| ICPT@2012-10-11 | ICPT | -0.030% | 11.2% | 2013 |
| NVAX@2004-01-02 | NVAX | -0.030% | 11.1% | 984 |
| SLCA@2012-02-01 | SLCA | -0.029% | 10.7% | 1740 |
| KPTI@2013-11-06 | KPTI | -0.027% | 9.9% | 1699 |
| WYNN@2004-01-02 | WYNN | 0.026% | -9.6% | 2517 |
| IPGP@2006-12-13 | IPGP | 0.026% | -9.6% | 2517 |
| AEIS@2004-01-02 | AEIS | 0.026% | -9.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00091 | 168.1% | 0.1524% | -5.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00088 | 171.6% | 0.1518% | -5.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00052 | 281.1% | -0.1457% | 5.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00073 | 193.5% | 0.1407% | -5.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00093 | 134.8% | 0.1251% | -4.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00092 | 124.5% | 0.1143% | -4.2% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00129 | -87.3% | 0.1126% | -4.2% | yes |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00121 | 84.2% | 0.1015% | -3.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00076 | 130.0% | -0.0993% | 3.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00057 | 172.2% | 0.0983% | -3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | 0.09 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **67,503**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
