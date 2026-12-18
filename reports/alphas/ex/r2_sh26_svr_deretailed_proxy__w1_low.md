# r2_sh26_svr_deretailed_proxy__w1_low

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; max(-Z_63(dsv) of d, 0), the low-shorting half of the latest file alone; z transform (SH13's __lowa1_ctrl on dsv).

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.51** |
| Sharpe, gross, unsmoothed | 1.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.52 / 1.52 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.68 / 1.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 122% / 12% / 4% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.55 |
| IC t-stat (Newey-West, 10 lags) | 1.59 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 49% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | -10.47 |
| Sharpe, net, traded one session later | -0.72 |
| Sharpe, net of the cost model ($100M) | -2.46 |
| annual return, net of 5 bps | -0.86% |
| daily turnover | 11.5% |
| cost-model cost a year | 4.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.83% / 0.03% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.51 | 1.33 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.51 | 1.33 |
| residual Sharpe after momentum and reversal | 1.52 | 1.39 |
| Sharpe, gross, returns clipped at ±30% | 1.68 | 1.47 |
| rank IC x 100 | 0.11 | 0.04 |
| IC t-stat | 1.59 | 0.58 |
| P&L t-stat, gross, unsmoothed | 4.10 | 3.86 |
| Sharpe, gross, best-net half-life | 0.58 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 | -0.62 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.51 | **1.52** | -0.01 | 0.00 | 0.00 |
| unsmoothed (h0) | 1.51 | 1.52 | -0.01 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.20 | -0.22 | -0.15 | 0.13 | -0.09 | -0.05 | 0.04 | -0.13 | 0.04 | 0.13 | -0.07 | -0.07 | -0.00 | 0.02 | 0.03 | 0.13 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.47 | 1.51 | -11.17% | 12.53% | 99.5% |
| 2 | -4.49 | 1.08 | -4.88% | 5.81% | 46.1% |
| 5 | -2.69 | 0.76 | -2.99% | 3.58% | 28.4% |
| 10 | -1.83 | 0.61 | -2.09% | 2.54% | 20.2% |
| 20 | -1.27 | 0.53 | -1.54% | 1.93% | 15.3% |
| 40 | -0.83 | 0.54 | -1.11% | 1.58% | 12.6% |
| 60 | -0.60 | 0.58 | -0.86% | 1.45% | 11.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.16 | -0.00 | -0.07 | -0.15 | -0.02 | 0.03 | -0.06 | -0.03 | -0.02 | 0.12 | 0.03 | 0.03 | 0.03 | 0.00 | -0.00 | 0.01 | -0.10 | -0.04 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 3.09 | -10.59 | 3.09 | -10.59 | -0.01 | -1.56 |
| 2013 | -0.02 | 2.14 | -13.38 | 2.14 | -13.38 | 0.89 | -0.61 |
| 2014 | 0.23 | 2.71 | -12.59 | 2.71 | -12.59 | 2.59 | 1.23 |
| 2015 | 0.66 | 3.27 | -9.24 | 3.27 | -9.24 | 0.63 | -0.80 |
| 2016 | 0.25 | 3.19 | -9.08 | 3.19 | -9.08 | -0.30 | -1.57 |
| 2017 | 0.66 | 3.23 | -9.94 | 3.23 | -9.94 | 1.41 | 0.00 |
| 2018 | -0.19 | -0.19 | -13.41 | -0.19 | -13.41 | 0.86 | -0.46 |
| 2019 | -0.06 | -0.75 | -12.96 | -0.75 | -12.96 | 0.68 | -0.50 |
| 2020 | 0.04 | 1.21 | -6.89 | 1.21 | -6.89 | 0.49 | -0.22 |
| 2021 | -0.51 | -1.34 | -11.46 | -1.34 | -11.46 | -0.75 | -1.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.51

- Top 1% of name-days: 122% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.68 (return a year 1.72% against 1.61%).
- Against the market: long side 1.44% a year (Sharpe 1.62), short side 0.18% (Sharpe 0.33; positive = its names lagged the market); long share 89%. Raw: long 9.32%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.14% | 0.19 | 0.33 |
| mid | 47% | 0.77% | 1.05 | 0.33 |
| high | 44% | 0.70% | 1.21 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NKTR@2004-01-02 | NKTR | 0.033% | 2.0% | 2502 |
| HP@2004-01-02 | HP | 0.033% | 2.0% | 2517 |
| GB@2004-01-02 | ITGR | 0.031% | 1.9% | 2501 |
| TGI@2004-01-02 | TGI | -0.029% | -1.8% | 2517 |
| MGNX@2013-10-10 | MGNX | -0.029% | -1.8% | 1709 |
| TTMI@2004-01-02 | TTMI | -0.029% | -1.8% | 2517 |
| GSM@2009-07-30 | GSM | 0.028% | 1.7% | 1742 |
| SLCA@2012-02-01 | SLCA | 0.027% | 1.7% | 1674 |
| PODD@2007-05-15 | PODD | -0.026% | -1.6% | 2516 |
| COH@2004-01-02 | TPR | 0.024% | 1.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-26 | GME@2004-01-02 | GME | 0.00195 | 92.7% | 0.1809% | 1.1% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00207 | 72.7% | 0.1505% | 0.9% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00199 | -74.4% | -0.1478% | -0.9% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | 0.00209 | -67.2% | -0.1403% | -0.9% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | 0.00220 | 59.8% | 0.1318% | 0.8% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00146 | 86.9% | 0.1265% | 0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00042 | 295.4% | 0.1242% | 0.8% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00149 | 83.0% | 0.1238% | 0.8% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00183 | 67.6% | 0.1238% | 0.8% |  |
| 2015-05-20 | AVII@2004-01-02 | SRPT | 0.00197 | 60.2% | 0.1186% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | 0.18 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **64,738**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
