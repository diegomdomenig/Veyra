# r2_fc6_sue_streak__l1

Diagnostic: the SUE control where the run is 1 (the surprise starts or breaks a run; names outside at 0). The catalogue predicts near-zero drift.

Family FU-C, catalogue idea FC6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.17** |
| Sharpe, gross, unsmoothed | -0.17 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.30 / -0.30 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.22 / -0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 263% / 11% / 74% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 1.01 |
| IC t-stat (Newey-West, 10 lags) | 3.08 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 2.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.57 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.94 |
| Sharpe, net, traded one session later | -0.60 |
| Sharpe, net of the cost model ($100M) | -1.02 |
| annual return, net of 5 bps | -0.97% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.05% / -0.26% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.17 | -0.04 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.17 | -0.04 |
| residual Sharpe after momentum and reversal | -0.30 | -0.06 |
| Sharpe, gross, returns clipped at ±30% | -0.22 | -0.05 |
| rank IC x 100 | 0.15 | 0.16 |
| IC t-stat | 3.08 | 2.96 |
| P&L t-stat, gross, unsmoothed | -0.57 | -0.14 |
| Sharpe, gross, best-net half-life | -0.21 | -0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 | -0.53 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.17 | **-0.30** | 0.11 | 0.01 | 0.08 |
| unsmoothed (h0) | -0.17 | -0.30 | 0.11 | 0.01 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.14 | -0.02 | -0.02 | 0.02 | -0.06 | 0.34 | 0.06 | -0.01 | 0.13 | -0.13 | -0.16 | -0.07 | -0.02 | 0.10 | 0.18 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.94 | -0.17 | -1.65% | 1.10% | 8.7% |
| 2 | -1.15 | -0.52 | -1.93% | 0.81% | 6.4% |
| 5 | -1.17 | -0.60 | -1.93% | 0.69% | 5.5% |
| 10 | -1.08 | -0.56 | -1.77% | 0.60% | 4.8% |
| 20 | -0.92 | -0.43 | -1.45% | 0.52% | 4.1% |
| 40 | -0.71 | -0.26 | -1.09% | 0.44% | 3.5% |
| 60 | -0.64 | -0.21 | -0.97% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.11 | 0.08 | 0.08 | 0.05 | 0.06 | 0.06 | 0.06 | 0.06 | 0.07 | 0.07 | 0.06 | 0.05 | 0.03 | 0.03 | 0.05 | 0.04 | 0.03 | 0.04 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 2.60 | 1.73 | 2.60 | 1.73 | 2.11 | 1.76 |
| 2013 | 0.53 | 1.18 | 0.23 | 1.18 | 0.23 | -0.24 | -0.82 |
| 2014 | 0.18 | -0.63 | -1.61 | -0.63 | -1.61 | -0.43 | -1.04 |
| 2015 | 0.53 | 1.25 | 0.45 | 1.25 | 0.45 | -0.67 | -1.11 |
| 2016 | 0.33 | 0.54 | -0.32 | 0.54 | -0.32 | -0.47 | -0.95 |
| 2017 | 0.26 | 1.65 | 0.62 | 1.65 | 0.62 | 0.93 | 0.37 |
| 2018 | -0.20 | -2.22 | -3.10 | -2.22 | -3.10 | -2.73 | -3.26 |
| 2019 | -0.21 | -0.83 | -1.61 | -0.83 | -1.61 | -0.51 | -0.92 |
| 2020 | -0.12 | -1.89 | -2.39 | -1.89 | -2.39 | -0.50 | -0.82 |
| 2021 | -0.10 | -1.18 | -1.87 | -1.18 | -1.87 | -0.27 | -0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.17

- Top 1% of name-days: 263% of the gross P&L (11% of the absolute contributions); top 10 names: 74%.
- Returns clipped at ±30%: gross Sharpe -0.22 (return a year -0.37% against -0.30%).
- Against the market: long side 0.24% a year (Sharpe 0.18), short side -0.54% (Sharpe -0.39; positive = its names lagged the market); long share -78%. Raw: long 8.10%, short -8.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -16% | 0.05% | 0.04 | 0.32 |
| mid | 204% | -0.62% | -0.56 | 0.33 |
| high | -89% | 0.27% | 0.29 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.069% | 22.7% | 87 |
| DRI@2004-01-02 | DRI | 0.058% | -19.1% | 1019 |
| FATE@2013-10-01 | FATE | -0.058% | 18.9% | 382 |
| FSLR@2006-11-17 | FSLR | 0.057% | -18.7% | 1295 |
| NVAX@2004-01-02 | NVAX | -0.057% | 18.7% | 279 |
| RECN@2004-01-02 | RGP | -0.055% | 18.1% | 812 |
| MW@2004-01-02 | TLRD | -0.055% | 18.0% | 518 |
| AMC@2013-12-18 | AMC | 0.052% | -16.9% | 534 |
| ESPR@2013-06-26 | ESPR | -0.050% | 16.5% | 623 |
| PBF@2012-12-13 | PBF | -0.048% | 15.7% | 918 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00312 | 199.7% | 0.6234% | -20.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00233 | 193.5% | 0.4516% | -14.8% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.00580 | 54.5% | -0.3158% | 10.4% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00446 | 64.9% | -0.2892% | 9.5% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00347 | 82.2% | -0.2849% | 9.4% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00359 | -75.9% | 0.2727% | -9.0% |  |
| 2019-08-05 | GLYC@2014-01-10 | GLYC | -0.00366 | -69.3% | 0.2535% | -8.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00082 | 295.4% | -0.2408% | 7.9% |  |
| 2019-09-16 | SEMG@2010-11-11 | SEMG | -0.00383 | 60.5% | -0.2318% | 7.6% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.00367 | -61.8% | 0.2272% | -7.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.03 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **47,672**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
