# r2_an79_sr_confirmed_move__unc

Unconfirmed leg only: x = -0.5 s on covered shocks with no item.

Family AN, catalogue idea AN79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.61 / -0.07 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.81 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 56% / 19% / 1% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.63 |
| IC t-stat (Newey-West, 10 lags) | 1.97 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 2.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.83 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.58% |
| daily turnover | 5.9% |
| cost-model cost a year | 1.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / 0.68% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.50 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.28 | 0.17 |
| residual Sharpe after momentum and reversal | 0.61 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.54 |
| rank IC x 100 | 0.12 | 0.14 |
| IC t-stat | 1.97 | 1.96 |
| P&L t-stat, gross, unsmoothed | 0.83 | 0.53 |
| Sharpe, gross, best-net half-life | 0.73 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.23 |
| best-net half-life | 20 | 40 |
| style R² | 0.16 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.73 | **0.61** | -0.07 | 0.15 | 0.09 |
| unsmoothed (h0) | 0.28 | -0.07 | 0.03 | 0.40 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.18 | -0.02 | -0.08 | 0.03 | 0.17 | -0.11 | -0.25 | 0.05 | -0.15 | 0.07 | 0.13 | 0.15 | 0.11 | 0.05 | 0.16 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.71 | 0.28 | -2.50% | 3.24% | 25.7% |
| 2 | -0.35 | 0.35 | -1.12% | 2.01% | 15.9% |
| 5 | -0.09 | 0.51 | -0.25% | 1.45% | 11.5% |
| 10 | 0.11 | 0.65 | 0.28% | 1.06% | 8.4% |
| 20 | 0.27 | 0.73 | 0.58% | 0.75% | 5.9% |
| 40 | 0.24 | 0.64 | 0.46% | 0.55% | 4.3% |
| 60 | 0.17 | 0.55 | 0.32% | 0.47% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.15 | 0.15 | 0.13 | 0.10 | 0.08 | 0.10 | 0.10 | 0.15 | 0.16 | 0.12 | 0.14 | 0.15 | 0.15 | 0.14 | 0.12 | 0.09 | 0.07 | 0.10 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 1.18 | 0.64 | 0.73 | -0.55 | 1.18 | 0.64 |
| 2013 | 0.09 | 0.78 | 0.12 | -0.32 | -1.88 | 0.78 | 0.12 |
| 2014 | 0.03 | -0.46 | -0.94 | -0.57 | -1.79 | -0.46 | -0.94 |
| 2015 | -0.19 | 0.49 | 0.03 | -0.64 | -1.82 | 0.49 | 0.03 |
| 2016 | 0.29 | 0.54 | 0.07 | 1.36 | 0.32 | 0.54 | 0.07 |
| 2017 | 0.08 | 0.27 | -0.27 | 0.95 | -0.49 | 0.27 | -0.27 |
| 2018 | 0.17 | 1.34 | 0.81 | 0.52 | -0.83 | 1.34 | 0.81 |
| 2019 | 0.17 | 0.61 | 0.14 | 0.22 | -0.91 | 0.61 | 0.14 |
| 2020 | -0.06 | 1.05 | 0.74 | -0.79 | -1.33 | 1.05 | 0.74 |
| 2021 | 0.37 | 1.54 | 1.08 | 2.28 | 1.36 | 1.54 | 1.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.73

- Top 1% of name-days: 56% of the gross P&L (19% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 1.72% against 1.58%).
- Against the market: long side 0.91% a year (Sharpe 0.51), short side 0.68% (Sharpe 0.43; positive = its names lagged the market); long share 57%. Raw: long 8.77%, short -7.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.11% | 0.12 | 0.16 |
| mid | 24% | 0.38% | 0.31 | 0.36 |
| high | 69% | 1.09% | 0.88 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNTA@2004-06-22 |  | 0.068% | 4.3% | 2224 |
| EDMC@2009-10-02 | EDMC | -0.059% | -3.8% | 147 |
| QSII@2004-01-02 | NXGN | -0.050% | -3.2% | 2517 |
| XLRN@2013-09-19 |  | 0.049% | 3.1% | 1401 |
| MPCw@2011-06-23 | MPC | 0.049% | 3.1% | 2182 |
| MEOH@2004-01-02 | MEOH | -0.046% | -2.9% | 2344 |
| CWEI@2004-01-02 |  | -0.045% | -2.8% | 963 |
| JUNO@2014-12-19 |  | 0.045% | 2.8% | 541 |
| ATW@2004-01-02 |  | 0.044% | 2.8% | 1469 |
| SABR@2014-04-17 | SABR | -0.044% | -2.8% | 1046 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00562 | 69.2% | 0.3885% | 2.5% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00497 | 74.1% | -0.3688% | -2.3% |  |
| 2020-08-06 | DNLI@2017-12-08 | DNLI | 0.00886 | 36.2% | 0.3210% | 2.0% |  |
| 2020-09-23 | WVE@2015-11-11 | WVE | -0.00851 | -36.7% | 0.3128% | 2.0% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00288 | 106.0% | -0.3053% | -1.9% |  |
| 2020-01-08 | CLVS@2011-11-16 | CLVS | 0.01047 | 27.2% | 0.2848% | 1.8% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00342 | 72.9% | 0.2492% | 1.6% |  |
| 2020-10-05 | MYOK@2015-10-29 | MYOK | -0.00414 | 57.8% | -0.2394% | -1.5% |  |
| 2015-04-01 | DYAX@2004-01-02 | DYAX | 0.00404 | 53.7% | 0.2171% | 1.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00242 | 87.7% | -0.2124% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.28

- Top 1% of name-days: -54% of the gross P&L (14% of the absolute contributions); top 10 names: -21%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 1.35% against 0.99%).
- Against the market: long side 0.79% a year (Sharpe 0.28), short side 0.24% (Sharpe 0.08; positive = its names lagged the market); long share 77%. Raw: long 8.63%, short -7.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.17% | 0.10 | 0.16 |
| mid | -35% | -0.34% | -0.16 | 0.36 |
| high | 117% | 1.16% | 0.57 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALLO@2018-10-11 | ALLO | -0.126% | -12.7% | 204 |
| HZNP@2011-07-28 | HZNP | 0.106% | 10.6% | 503 |
| KOD@2018-10-04 | KOD | -0.095% | -9.6% | 129 |
| OSG@2004-01-02 | OSG | -0.091% | -9.2% | 80 |
| PCRX@2011-02-03 | PCRX | -0.089% | -8.9% | 812 |
| ALNY@2004-05-28 | ALNY | 0.087% | 8.8% | 669 |
| SPWRA@2008-09-30 | SPWR | 0.086% | 8.7% | 923 |
| MGNX@2013-10-10 | MGNX | -0.086% | -8.6% | 359 |
| DO@2004-01-02 | DO | 0.085% | 8.5% | 641 |
| SONO@2018-08-02 | SONO | -0.084% | -8.4% | 109 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00628 | 230.9% | -1.4497% | -14.6% |  |
| 2020-05-14 | ALLO@2018-10-11 | ALLO | -0.02264 | 36.0% | -0.8140% | -8.2% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00830 | 92.6% | -0.7687% | -7.8% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.01136 | -62.2% | -0.7061% | -7.1% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00978 | 69.2% | 0.6762% | 6.8% |  |
| 2020-05-20 | ACMR@2017-11-03 | ACMR | -0.04113 | -16.2% | 0.6644% | 6.7% |  |
| 2020-05-19 | GOSS@2019-02-08 | GOSS | 0.04018 | -15.8% | -0.6367% | -6.4% |  |
| 2020-05-29 | ARVN@2018-09-27 | ARVN | 0.02321 | -25.8% | -0.5992% | -6.0% |  |
| 2016-04-13 | CONN@2004-01-02 | CONN | 0.03580 | 16.7% | 0.5978% | 6.0% |  |
| 2016-04-27 | RHI@2004-01-02 | RHI | 0.04851 | -12.3% | -0.5949% | -6.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.16 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **94,369**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
