# r2_fc10_cash_vs_accrual_growth__blend_ttm

Mean of the centred ranks of the main score and __ttm (each held 60 sessions): the latest quarter's change and the year's.

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.02** |
| Sharpe, gross, unsmoothed | 1.02 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.97 / 0.97 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.15 / 1.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -35% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0054 |
| IC information ratio, annualised | 2.66 |
| IC t-stat (Newey-West, 10 lags) | 7.45 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0054 / 7.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.30 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.02 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -1.46 |
| annual return, net of 5 bps | 0.13% |
| daily turnover | 8.0% |
| cost-model cost a year | 3.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.29% / 0.10% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.02 | 0.85 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.02 | 0.85 |
| residual Sharpe after momentum and reversal | 0.97 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 1.15 | 0.95 |
| rank IC x 100 | 0.54 | 0.53 |
| IC t-stat | 7.45 | 6.76 |
| P&L t-stat, gross, unsmoothed | 3.30 | 2.70 |
| Sharpe, gross, best-net half-life | 1.02 | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | -0.00 |
| best-net half-life | 0 | 0 |
| style R² | 0.14 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.02 | **0.97** | 0.10 | -0.01 | 0.11 |
| unsmoothed (h0) | 1.02 | 0.97 | 0.10 | -0.01 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.08 | 0.05 | 0.00 | -0.03 | -0.08 | 0.32 | -0.02 | 0.11 | 0.06 | -0.12 | -0.12 | -0.03 | -0.08 | 0.21 | 0.14 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.10 | 1.02 | 0.13% | 1.00% | 8.0% |
| 2 | -0.03 | 0.69 | -0.05% | 0.72% | 5.7% |
| 5 | -0.05 | 0.58 | -0.07% | 0.59% | 4.7% |
| 10 | -0.04 | 0.47 | -0.05% | 0.43% | 3.4% |
| 20 | 0.01 | 0.48 | 0.01% | 0.38% | 3.0% |
| 40 | 0.05 | 0.47 | 0.07% | 0.34% | 2.7% |
| 60 | 0.01 | 0.41 | 0.01% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.54 | 0.43 | 0.40 | 0.38 | 0.38 | 0.38 | 0.37 | 0.38 | 0.38 | 0.37 | 0.36 | 0.34 | 0.35 | 0.34 | 0.33 | 0.32 | 0.32 | 0.32 | 0.29 | 0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.65 | 1.66 | 0.72 | 1.66 | 0.72 | 1.66 | 0.72 |
| 2013 | 0.35 | 0.71 | -0.51 | 0.71 | -0.51 | 0.71 | -0.51 |
| 2014 | 0.54 | 1.49 | 0.47 | 1.49 | 0.47 | 1.49 | 0.47 |
| 2015 | 0.51 | 1.00 | -0.15 | 1.00 | -0.15 | 1.00 | -0.15 |
| 2016 | 0.63 | 1.29 | 0.23 | 1.29 | 0.23 | 1.29 | 0.23 |
| 2017 | 0.75 | 1.59 | 0.58 | 1.59 | 0.58 | 1.59 | 0.58 |
| 2018 | 1.13 | 3.46 | 2.49 | 3.46 | 2.49 | 3.46 | 2.49 |
| 2019 | 0.10 | -0.59 | -1.70 | -0.59 | -1.70 | -0.59 | -1.70 |
| 2020 | -0.10 | -1.14 | -1.75 | -1.14 | -1.75 | -1.14 | -1.75 |
| 2021 | 0.86 | 2.22 | 1.37 | 2.22 | 1.37 | 2.22 | 1.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.02

- Top 1% of name-days: -35% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.15 (return a year 1.50% against 1.39%).
- Against the market: long side 1.29% a year (Sharpe 1.29), short side 0.10% (Sharpe 0.10; positive = its names lagged the market); long share 93%. Raw: long 9.15%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.44% | 0.56 | 0.33 |
| mid | 41% | 0.56% | 0.71 | 0.34 |
| high | 28% | 0.38% | 0.50 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.069% | 5.0% | 878 |
| ICPT@2012-10-11 | ICPT | 0.057% | 4.1% | 1831 |
| GME@2004-01-02 | GME | -0.041% | -3.0% | 2087 |
| UBNT@2011-10-14 | UI | 0.035% | 2.5% | 2128 |
| BLUE@2013-06-19 | BLUE | -0.034% | -2.4% | 1710 |
| BHVN@2017-05-04 | BHVN | -0.033% | -2.4% | 852 |
| ITCI@2014-01-31 | ITCI | -0.033% | -2.4% | 1441 |
| ARVN@2018-09-27 | ARVN | -0.033% | -2.4% | 456 |
| CD@2004-01-02 | CAR | -0.031% | -2.3% | 2310 |
| AAOI@2013-09-26 | AAOI | 0.031% | 2.2% | 1399 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00125 | 281.1% | 0.3503% | 2.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00134 | 199.7% | -0.2677% | -1.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00179 | 103.9% | -0.1861% | -1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00100 | 171.6% | -0.1711% | -1.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00110 | 151.2% | 0.1667% | 1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00085 | 193.5% | -0.1649% | -1.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00132 | 114.4% | 0.1506% | 1.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00109 | 130.4% | 0.1423% | 1.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00147 | 91.1% | -0.1338% | -1.0% |  |
| 2014-02-20 | CONN@2004-01-02 | CONN | -0.00299 | -42.8% | 0.1280% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.56 | 0.53 | 0.55 |

## Trials

Trials in this window, every evaluation counted: **49,912**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
