# r2_sh1_svr_level_structural__w21

SH1: minus the persistent off-exchange short ratio net of where the stock trades: -(Q_w ⟂ K), Q_w the volume-weighted logit FINRA short ratio (SV/TV) over w sessions minus its daily median, K = 21-session off-exchange share and log trade size, log price, log 63-session dollar volume, log 63-session volatility; FINRA files and bars through t-1; w = 21 sessions (variant a).

Family SH, catalogue idea SH1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.11** |
| Sharpe, gross, unsmoothed | 1.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.94 / 0.94 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.21 / 1.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1% / 11% / -5% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.32 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 2.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.31 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | 0.53 |
| Sharpe, net of the cost model ($100M) | 0.27 |
| annual return, net of 5 bps | 1.01% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.99% / 0.64% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.11 | 1.12 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.11 | 1.12 |
| residual Sharpe after momentum and reversal | 0.94 | 1.00 |
| Sharpe, gross, returns clipped at ±30% | 1.21 | 1.23 |
| rank IC x 100 | 0.17 | 0.21 |
| IC t-stat | 2.32 | 2.82 |
| P&L t-stat, gross, unsmoothed | 3.31 | 3.38 |
| Sharpe, gross, best-net half-life | 0.91 | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.57 | 0.64 |
| best-net half-life | 40 | 40 |
| style R² | 0.25 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.11 | **0.94** | 0.05 | 0.07 | 0.06 |
| unsmoothed (h0) | 1.11 | 0.94 | 0.05 | 0.07 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.02 | -0.12 | -0.01 | 0.10 | -0.15 | 0.16 | -0.36 | 0.13 | 0.10 | -0.13 | 0.04 | 0.08 | 0.04 | 0.06 | 0.25 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 1.11 | 0.01% | 1.43% | 11.4% |
| 2 | 0.35 | 1.08 | 0.55% | 0.89% | 7.1% |
| 5 | 0.46 | 1.04 | 0.74% | 0.70% | 5.5% |
| 10 | 0.51 | 1.00 | 0.86% | 0.55% | 4.4% |
| 20 | 0.56 | 0.96 | 0.97% | 0.43% | 3.4% |
| 40 | 0.57 | 0.91 | 1.01% | 0.34% | 2.7% |
| 60 | 0.56 | 0.88 | 0.98% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.16 | 0.14 | 0.15 | 0.15 | 0.17 | 0.17 | 0.17 | 0.16 | 0.16 | 0.15 | 0.14 | 0.14 | 0.15 | 0.15 | 0.14 | 0.15 | 0.15 | 0.15 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.40 | 3.51 | 1.83 | 3.51 | 1.83 | 3.03 | 2.51 |
| 2013 | 0.31 | 1.53 | -0.57 | 1.53 | -0.57 | 0.39 | -0.21 |
| 2014 | 0.78 | 4.41 | 2.78 | 4.41 | 2.78 | 2.60 | 2.12 |
| 2015 | 0.24 | 2.14 | 0.65 | 2.14 | 0.65 | 1.40 | 0.89 |
| 2016 | 0.26 | 1.37 | 0.17 | 1.37 | 0.17 | 1.61 | 1.22 |
| 2017 | 0.13 | 2.61 | 1.13 | 2.61 | 1.13 | 1.95 | 1.50 |
| 2018 | -0.53 | -0.47 | -1.64 | -0.47 | -1.64 | -0.15 | -0.54 |
| 2019 | 0.20 | 1.73 | 0.46 | 1.73 | 0.46 | 2.23 | 1.80 |
| 2020 | -0.25 | -0.97 | -1.56 | -0.97 | -1.56 | -0.97 | -1.18 |
| 2021 | 0.14 | 0.70 | -0.18 | 0.70 | -0.18 | 1.43 | 1.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.11

- Top 1% of name-days: 1% of the gross P&L (11% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 1.21 (return a year 1.83% against 1.69%).
- Against the market: long side 1.11% a year (Sharpe 1.36), short side 0.58% (Sharpe 0.71; positive = its names lagged the market); long share 66%. Raw: long 8.99%, short -7.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.84% | 0.71 | 0.35 |
| mid | 17% | 0.28% | 0.26 | 0.34 |
| high | 34% | 0.57% | 0.83 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | -0.048% | -2.8% | 2517 |
| CLR@2007-05-15 | CLR | -0.038% | -2.3% | 2517 |
| AMD@2004-01-02 | AMD | -0.031% | -1.8% | 1531 |
| HEES@2006-01-31 | HEES | 0.030% | 1.8% | 2411 |
| SYNA@2004-01-02 | SYNA | -0.028% | -1.6% | 2517 |
| VC@2011-01-10 | VC | 0.028% | 1.6% | 2515 |
| NXPI@2010-08-06 | NXPI | 0.027% | 1.6% | 2517 |
| TWP@2004-01-02 | TREX | -0.026% | -1.5% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.026% | 1.5% | 1910 |
| W@2014-10-02 | W | -0.025% | -1.5% | 1573 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00073 | 281.1% | -0.2043% | -1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00102 | 193.5% | -0.1977% | -1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00077 | 230.9% | 0.1787% | 1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00093 | 171.6% | -0.1593% | -0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00107 | 121.7% | -0.1300% | -0.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00105 | 114.4% | 0.1204% | 0.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00106 | 110.5% | -0.1177% | -0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00065 | 170.8% | 0.1114% | 0.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00092 | 120.1% | -0.1107% | -0.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00055 | 199.7% | 0.1093% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.17 | 0.44 |

## Trials

Trials in this window, every evaluation counted: **15,150**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
