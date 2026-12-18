# r2_pm42_signed_volume_co__vonly

What volume adds: main minus the sign balance without volume.

Family PM, catalogue idea PM42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.03** |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.02 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.08 / -0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 2716% / 14% / 580% |
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -1.10 |
| IC t-stat (Newey-West, 10 lags) | -3.46 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0021 / -3.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.09 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.29 |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | -0.69% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / -0.41% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.03 | -0.36 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.03 | -0.36 |
| residual Sharpe after momentum and reversal | 0.02 | -0.47 |
| Sharpe, gross, returns clipped at ±30% | -0.08 | -0.45 |
| rank IC x 100 | -0.21 | -0.25 |
| IC t-stat | -3.46 | -2.95 |
| P&L t-stat, gross, unsmoothed | 0.09 | -1.12 |
| Sharpe, gross, best-net half-life | -0.04 | -0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.70 |
| best-net half-life | 60 | 60 |
| style R² | 0.25 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.03 | **0.02** | 0.06 | -0.03 | 0.04 |
| unsmoothed (h0) | 0.03 | 0.02 | 0.06 | -0.03 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.13 | 0.18 | -0.02 | 0.00 | 0.16 | 0.28 | 0.07 | -0.13 | 0.04 | -0.02 | -0.08 | -0.18 | -0.12 | -0.01 | 0.25 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.29 | 0.03 | -6.44% | 6.24% | 49.5% |
| 2 | -1.67 | -0.04 | -2.72% | 2.40% | 19.1% |
| 5 | -1.04 | -0.10 | -1.73% | 1.31% | 10.4% |
| 10 | -0.77 | -0.13 | -1.27% | 0.81% | 6.4% |
| 20 | -0.62 | -0.14 | -1.01% | 0.54% | 4.3% |
| 40 | -0.50 | -0.09 | -0.81% | 0.41% | 3.2% |
| 60 | -0.43 | -0.04 | -0.69% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.23 | -0.20 | -0.22 | -0.21 | -0.22 | -0.17 | -0.19 | -0.19 | -0.22 | -0.23 | -0.21 | -0.18 | -0.22 | -0.23 | -0.21 | -0.21 | -0.18 | -0.24 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 1.74 | -4.32 | 1.74 | -4.32 | 0.84 | 0.34 |
| 2013 | -0.37 | -1.50 | -7.56 | -1.50 | -7.56 | -0.45 | -0.96 |
| 2014 | -0.17 | 1.44 | -3.61 | 1.44 | -3.61 | 0.80 | 0.28 |
| 2015 | 0.01 | -0.19 | -4.77 | -0.19 | -4.77 | 0.15 | -0.24 |
| 2016 | -0.28 | -0.88 | -4.93 | -0.88 | -4.93 | -0.36 | -0.77 |
| 2017 | -0.21 | 0.09 | -4.81 | 0.09 | -4.81 | 0.43 | 0.02 |
| 2018 | 0.04 | 0.88 | -3.60 | 0.88 | -3.60 | -0.67 | -1.06 |
| 2019 | -0.58 | -1.91 | -6.62 | -1.91 | -6.62 | -2.40 | -2.82 |
| 2020 | -0.32 | -0.29 | -3.58 | -0.29 | -3.58 | 0.22 | -0.08 |
| 2021 | -0.27 | 0.89 | -2.32 | 0.89 | -2.32 | 0.71 | 0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.03

- Top 1% of name-days: 2716% of the gross P&L (14% of the absolute contributions); top 10 names: 580%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.12% against 0.04%).
- Against the market: long side 0.46% a year (Sharpe 0.48), short side -0.37% (Sharpe -0.34; positive = its names lagged the market); long share 475%. Raw: long 8.29%, short -8.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | -0.00% | -0.00 | 0.34 |
| mid | -61% | -0.03% | -0.03 | 0.34 |
| high | 165% | 0.07% | 0.08 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.118% | 269.2% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.062% | 140.6% | 985 |
| OMER@2009-10-08 | OMER | 0.046% | 105.7% | 1515 |
| STRP@2013-08-01 |  | -0.044% | -100.2% | 338 |
| AVII@2004-01-02 | SRPT | -0.043% | -97.1% | 2101 |
| CWEI@2004-01-02 |  | 0.039% | 89.3% | 1340 |
| LJPC@2004-01-02 | LJPC | -0.039% | -88.6% | 425 |
| ARNA@2004-01-02 | ARNA | 0.039% | 88.3% | 1614 |
| KPTI@2013-11-06 | KPTI | 0.038% | 87.4% | 1472 |
| MW@2004-01-02 | TLRD | 0.037% | 85.2% | 1948 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00189 | 193.5% | -0.3665% | -83.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00171 | 168.1% | 0.2869% | 65.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00176 | 151.2% | -0.2664% | -60.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00277 | 95.2% | 0.2642% | 60.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00239 | 98.0% | 0.2347% | 53.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00149 | 134.8% | 0.2014% | 45.9% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00222 | 89.7% | -0.1995% | -45.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00115 | 172.2% | 0.1979% | 45.1% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00196 | 92.8% | -0.1815% | -41.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00185 | 96.0% | 0.1771% | 40.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.21 | -0.26 |

## Trials

Trials in this window, every evaluation counted: **36,360**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
