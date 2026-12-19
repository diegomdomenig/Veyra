# r2_an1_rc_quiet_signed__ctrl_prompted

Doubt-test contrast: PROMPTED rating changes (MOVE or ERN), same construction.

Family AN, catalogue idea AN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.81 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.97 / 0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 5% / 20% / 14% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.29 |
| IC t-stat (Newey-West, 10 lags) | 0.93 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 0.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.46 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.52 |
| Sharpe, net, traded one session later | 0.53 |
| Sharpe, net of the cost model ($100M) | 0.19 |
| annual return, net of 5 bps | 1.04% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.50% / 0.20% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.52 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.49 | 0.17 |
| residual Sharpe after momentum and reversal | 0.81 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 0.62 |
| rank IC x 100 | 0.04 | 0.03 |
| IC t-stat | 0.93 | 0.66 |
| P&L t-stat, gross, unsmoothed | 1.46 | 0.56 |
| Sharpe, gross, best-net half-life | 0.88 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 | 0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.88 | **0.81** | 0.17 | -0.01 | 0.16 |
| unsmoothed (h0) | 0.49 | 0.55 | 0.12 | -0.16 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | -0.01 | 0.05 | 0.09 | 0.01 | -0.13 | 0.38 | -0.02 | 0.12 | 0.05 | -0.19 | -0.12 | -0.14 | -0.13 | 0.08 | 0.21 | 0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.30 | 0.49 | -1.49% | 3.65% | 29.0% |
| 2 | -0.33 | 0.25 | -1.39% | 2.20% | 17.5% |
| 5 | -0.23 | 0.29 | -0.78% | 1.52% | 12.0% |
| 10 | -0.01 | 0.46 | -0.03% | 1.05% | 8.3% |
| 20 | 0.26 | 0.68 | 0.59% | 0.72% | 5.7% |
| 40 | 0.48 | 0.86 | 0.99% | 0.53% | 4.2% |
| 60 | 0.52 | 0.88 | 1.04% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.06 | 0.06 | 0.07 | 0.11 | 0.11 | 0.09 | 0.11 | 0.09 | 0.09 | 0.10 | 0.11 | 0.10 | 0.11 | 0.08 | 0.09 | 0.11 | 0.13 | 0.11 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 1.96 | 1.59 | 1.03 | 0.13 | 1.96 | 1.59 |
| 2013 | 0.19 | 1.18 | 0.67 | 1.62 | 0.35 | 1.18 | 0.67 |
| 2014 | 0.12 | 2.01 | 1.55 | 0.83 | -0.26 | 2.01 | 1.55 |
| 2015 | 0.28 | 1.22 | 0.79 | 2.44 | 1.54 | 1.22 | 0.79 |
| 2016 | -0.01 | -0.86 | -1.24 | 0.31 | -0.54 | -0.86 | -1.24 |
| 2017 | -0.21 | 1.23 | 0.82 | -0.69 | -1.76 | 1.23 | 0.82 |
| 2018 | -0.10 | 1.57 | 1.16 | -1.51 | -2.40 | 1.57 | 1.16 |
| 2019 | 0.04 | 0.62 | 0.28 | -0.04 | -0.85 | 0.62 | 0.28 |
| 2020 | 0.17 | -0.65 | -0.95 | 0.87 | 0.39 | -0.65 | -0.95 |
| 2021 | -0.10 | 1.63 | 1.37 | 0.34 | -0.31 | 1.63 | 1.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.88

- Top 1% of name-days: 5% of the gross P&L (20% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 1.88% against 1.74%).
- Against the market: long side 1.50% a year (Sharpe 0.98), short side 0.20% (Sharpe 0.12; positive = its names lagged the market); long share 88%. Raw: long 9.38%, short -7.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.33% | 0.38 | 0.20 |
| mid | 62% | 1.07% | 0.98 | 0.32 |
| high | 19% | 0.34% | 0.24 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IPOC@2020-06-12 | CLOV | -0.108% | -6.2% | 128 |
| PACB@2010-10-27 | PACB | -0.103% | -5.9% | 564 |
| SQ@2015-11-19 | SQ | 0.098% | 5.6% | 1279 |
| AVII@2004-01-02 | SRPT | -0.080% | -4.6% | 2084 |
| NVAX@2004-01-02 | NVAX | 0.079% | 4.6% | 452 |
| SAGE@2014-07-18 | SAGE | 0.075% | 4.3% | 1041 |
| FB@2012-05-18 | FB | 0.070% | 4.0% | 2148 |
| SPWRA@2008-09-30 | SPWR | 0.069% | 4.0% | 2331 |
| XEC@2004-01-02 |  | 0.069% | 3.9% | 2475 |
| NVDA@2004-01-02 | NVDA | 0.067% | 3.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.01028 | 85.8% | -0.8821% | -5.1% |  |
| 2021-06-02 | DPHC@2019-04-17 | RIDE | -0.04077 | 19.7% | -0.8052% | -4.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00580 | 103.9% | 0.6030% | 3.5% |  |
| 2021-06-08 | DPHC@2019-04-17 | RIDE | -0.03145 | -16.3% | 0.5117% | 2.9% |  |
| 2018-08-07 | ASTM@2004-01-02 | VCEL | 0.01878 | 25.0% | 0.4696% | 2.7% |  |
| 2019-09-09 | TPNL@2018-08-10 | PAYS | 0.01951 | -21.3% | -0.4165% | -2.4% |  |
| 2021-06-14 | DPHC@2019-04-17 | RIDE | -0.02011 | -18.8% | 0.3790% | 2.2% |  |
| 2021-06-07 | IPOC@2020-06-12 | CLOV | -0.01163 | 32.4% | -0.3772% | -2.2% |  |
| 2020-12-02 | FCEL@2004-01-02 | FCEL | -0.01736 | -20.0% | 0.3473% | 2.0% |  |
| 2018-12-24 | MB@2015-06-19 | MB | -0.00533 | 65.0% | -0.3459% | -2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.49

- Top 1% of name-days: 121% of the gross P&L (15% of the absolute contributions); top 10 names: 68%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 2.77% against 2.41%).
- Against the market: long side 2.41% a year (Sharpe 0.62), short side -0.01% (Sharpe -0.00; positive = its names lagged the market); long share 101%. Raw: long 10.29%, short -7.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -15% | -0.36% | -0.16 | 0.16 |
| mid | 72% | 1.74% | 0.57 | 0.31 |
| high | 43% | 1.04% | 0.29 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FTCH@2018-09-21 | FTCH | 0.355% | 14.8% | 42 |
| VRX@2004-01-02 | BHC | 0.296% | 12.3% | 264 |
| ANAB@2017-01-26 | ANAB | 0.272% | 11.3% | 72 |
| RIMM@2004-01-02 | BB | 0.269% | 11.2% | 484 |
| TLRY@2018-07-19 | TLRY | 0.253% | 10.5% | 84 |
| EDIT@2016-02-03 | EDIT | 0.210% | 8.7% | 87 |
| PLAY@2014-10-10 | PLAY | -0.204% | -8.5% | 146 |
| NLNK@2011-11-11 | NLNK | -0.200% | -8.3% | 79 |
| GEB@2004-01-02 | INO | 0.199% | 8.3% | 114 |
| ADNT@2016-10-31 | ADNT | 0.191% | 7.9% | 161 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-07-09 | FTCH@2018-09-21 | FTCH | 0.15495 | 13.9% | 2.1583% | 9.0% |  |
| 2020-12-21 | EDIT@2016-02-03 | EDIT | 0.05746 | 29.9% | 1.7172% | 7.1% |  |
| 2020-07-08 | FTCH@2018-09-21 | FTCH | 0.21702 | 7.8% | 1.6951% | 7.0% |  |
| 2020-07-01 | GEB@2004-01-02 | INO | -0.06019 | -26.8% | 1.6124% | 6.7% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.01915 | 83.4% | -1.5966% | -6.6% |  |
| 2012-09-24 | QSC@2004-01-02 | QCOR | -0.04078 | -36.7% | 1.4957% | 6.2% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.01704 | 87.0% | -1.4828% | -6.2% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.01983 | 74.6% | -1.4789% | -6.1% |  |
| 2016-04-19 | ESV@2004-01-02 | ESV | 0.10249 | 12.5% | 1.2812% | 5.3% |  |
| 2021-03-25 | GME@2004-01-02 | GME | -0.02173 | 52.7% | -1.1450% | -4.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | 0.18 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **87,719**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
