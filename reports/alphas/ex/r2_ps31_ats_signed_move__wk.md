# r2_ps31_ats_signed_move__wk

Week version: Z_5(t-1) x clip(mean tsz over t-5 .. t-1, +-1.5).

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.28 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.18 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 201% / 12% / 36% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.02 |
| IC t-stat (Newey-West, 10 lags) | 0.06 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0000 / 0.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.96 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.84 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.80 |
| Sharpe, net, traded one session later | -0.92 |
| Sharpe, net of the cost model ($100M) | -2.13 |
| annual return, net of 5 bps | -1.52% |
| daily turnover | 9.9% |
| cost-model cost a year | 3.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / -0.15% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.35 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.32 | 0.35 |
| residual Sharpe after momentum and reversal | 0.28 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.18 | 0.21 |
| rank IC x 100 | 0.00 | -0.04 |
| IC t-stat | 0.06 | -0.69 |
| P&L t-stat, gross, unsmoothed | 0.96 | 1.03 |
| Sharpe, gross, best-net half-life | -0.01 | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.84 | -0.59 |
| best-net half-life | 60 | 60 |
| style R² | 0.29 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.32 | **0.28** | 0.01 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.32 | 0.28 | 0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.02 | 0.33 | -0.02 | -0.09 | 0.19 | 0.35 | -0.00 | 0.10 | 0.16 | -0.15 | -0.09 | -0.19 | -0.10 | 0.16 | 0.29 | -1.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.80 | 0.32 | -8.41% | 8.55% | 67.8% |
| 2 | -3.80 | 0.06 | -5.14% | 4.98% | 39.5% |
| 5 | -2.82 | -0.11 | -3.92% | 3.52% | 27.9% |
| 10 | -2.18 | -0.19 | -3.15% | 2.63% | 20.8% |
| 20 | -1.61 | -0.18 | -2.47% | 1.94% | 15.4% |
| 40 | -1.09 | -0.07 | -1.83% | 1.46% | 11.6% |
| 60 | -0.84 | -0.01 | -1.52% | 1.25% | 9.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | -0.07 | -0.03 | -0.06 | -0.10 | -0.05 | -0.09 | -0.09 | -0.07 | -0.07 | -0.11 | -0.06 | -0.07 | -0.09 | -0.07 | -0.04 | -0.04 | -0.03 | -0.02 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.25 | -1.64 | -10.08 | -1.64 | -10.08 | -1.03 | -2.14 |
| 2013 | 0.24 | 0.54 | -8.57 | 0.54 | -8.57 | -0.78 | -1.92 |
| 2014 | -0.21 | -0.70 | -8.61 | -0.70 | -8.61 | -0.16 | -0.89 |
| 2015 | 0.12 | 0.61 | -6.98 | 0.61 | -6.98 | -0.35 | -1.31 |
| 2016 | 0.08 | 1.08 | -5.72 | 1.08 | -5.72 | 0.74 | -0.20 |
| 2017 | 0.25 | 1.65 | -7.99 | 1.65 | -7.99 | 0.03 | -1.04 |
| 2018 | 0.06 | 0.45 | -8.82 | 0.45 | -8.82 | 1.36 | 0.43 |
| 2019 | -0.24 | -0.13 | -8.31 | -0.13 | -8.31 | -1.30 | -2.17 |
| 2020 | 0.06 | 1.20 | -3.20 | 1.20 | -3.20 | 0.13 | -0.50 |
| 2021 | -0.10 | -0.36 | -6.45 | -0.36 | -6.45 | 0.63 | 0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.32

- Top 1% of name-days: 201% of the gross P&L (12% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.21% against 0.39%).
- Against the market: long side 0.25% a year (Sharpe 0.29), short side 0.14% (Sharpe 0.21; positive = its names lagged the market); long share 64%. Raw: long 8.13%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 0.22% | 0.29 | 0.35 |
| mid | -22% | -0.09% | -0.12 | 0.34 |
| high | 65% | 0.25% | 0.39 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.036% | 9.2% | 2517 |
| CLVS@2011-11-16 | CLVS | 0.034% | 8.7% | 1901 |
| VRX@2004-01-02 | BHC | 0.031% | 8.0% | 2517 |
| ESPR@2013-06-26 | ESPR | 0.031% | 8.0% | 1758 |
| ICPT@2012-10-11 | ICPT | 0.030% | 7.7% | 2009 |
| FLXN@2014-02-12 |  | 0.029% | 7.4% | 1227 |
| PCG@2004-01-02 | PCG | 0.029% | 7.3% | 2517 |
| IMMU@2004-01-02 |  | -0.028% | -7.2% | 917 |
| SM@2004-01-02 | SM | -0.027% | -7.0% | 2303 |
| SGY@2004-01-02 | SGY | -0.026% | -6.5% | 1019 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00066 | 281.1% | 0.1863% | 4.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00090 | 193.5% | -0.1738% | -4.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00071 | 230.9% | -0.1646% | -4.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00049 | 295.4% | 0.1447% | 3.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00083 | 172.2% | 0.1426% | 3.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00097 | 146.0% | 0.1423% | 3.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00071 | 171.6% | 0.1218% | 3.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00087 | 134.8% | 0.1179% | 3.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00104 | 112.4% | 0.1166% | 3.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00089 | 124.5% | 0.1103% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | -0.08 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **27,792**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
