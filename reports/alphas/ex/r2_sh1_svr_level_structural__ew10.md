# r2_sh1_svr_level_structural__ew10

SH1: minus the persistent off-exchange short ratio net of where the stock trades: -(Q_w ⟂ K), Q_w the volume-weighted logit FINRA short ratio (SV/TV) over w sessions minus its daily median, K = 21-session off-exchange share and log trade size, log price, log 63-session dollar volume, log 63-session volatility; FINRA files and bars through t-1; exponentially weighted short and total volume (half-life 10 sessions, cut at 126 sessions) in place of the 21-session window: same centre, smoother edges.

Family SH, catalogue idea SH1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.17** |
| Sharpe, gross, unsmoothed | 1.17 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.99 / 0.99 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.27 / 1.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -3% / 11% / -4% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.87 |
| IC t-stat (Newey-West, 10 lags) | 2.41 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 2.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.47 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.94 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.53 |
| Sharpe, net of the cost model ($100M) | 0.25 |
| annual return, net of 5 bps | 0.98% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.04% / 0.60% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.17 | 1.20 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.17 | 1.20 |
| residual Sharpe after momentum and reversal | 0.99 | 1.07 |
| Sharpe, gross, returns clipped at ±30% | 1.27 | 1.30 |
| rank IC x 100 | 0.18 | 0.23 |
| IC t-stat | 2.41 | 2.96 |
| P&L t-stat, gross, unsmoothed | 3.47 | 3.58 |
| Sharpe, gross, best-net half-life | 0.94 | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.57 | 0.65 |
| best-net half-life | 20 | 20 |
| style R² | 0.25 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.17 | **0.99** | 0.06 | 0.08 | 0.06 |
| unsmoothed (h0) | 1.17 | 0.99 | 0.06 | 0.08 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.05 | -0.13 | -0.01 | 0.10 | -0.14 | 0.16 | -0.35 | 0.13 | 0.11 | -0.12 | 0.04 | 0.07 | 0.04 | 0.06 | 0.25 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.15 | 1.17 | 0.23% | 1.36% | 10.8% |
| 2 | 0.42 | 1.07 | 0.68% | 0.80% | 6.4% |
| 5 | 0.50 | 1.01 | 0.83% | 0.60% | 4.8% |
| 10 | 0.54 | 0.97 | 0.91% | 0.48% | 3.8% |
| 20 | 0.57 | 0.94 | 0.98% | 0.38% | 3.0% |
| 40 | 0.57 | 0.90 | 1.00% | 0.32% | 2.5% |
| 60 | 0.55 | 0.86 | 0.96% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.17 | 0.14 | 0.15 | 0.15 | 0.16 | 0.16 | 0.15 | 0.15 | 0.15 | 0.15 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 3.32 | 1.72 | 3.32 | 1.72 | 2.92 | 2.34 |
| 2013 | 0.31 | 1.66 | -0.31 | 1.66 | -0.31 | 0.62 | -0.04 |
| 2014 | 0.73 | 4.21 | 2.68 | 4.21 | 2.68 | 3.01 | 2.47 |
| 2015 | 0.23 | 2.10 | 0.69 | 2.10 | 0.69 | 1.32 | 0.76 |
| 2016 | 0.35 | 1.66 | 0.53 | 1.66 | 0.53 | 1.57 | 1.15 |
| 2017 | 0.16 | 2.56 | 1.22 | 2.56 | 1.22 | 1.94 | 1.44 |
| 2018 | -0.50 | -0.24 | -1.33 | -0.24 | -1.33 | -0.12 | -0.55 |
| 2019 | 0.19 | 1.76 | 0.56 | 1.76 | 0.56 | 2.11 | 1.65 |
| 2020 | -0.24 | -0.89 | -1.43 | -0.89 | -1.43 | -0.84 | -1.06 |
| 2021 | 0.20 | 1.02 | 0.19 | 1.02 | 0.19 | 1.42 | 1.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.17

- Top 1% of name-days: -3% of the gross P&L (11% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 1.27 (return a year 1.98% against 1.84%).
- Against the market: long side 1.24% a year (Sharpe 1.47), short side 0.60% (Sharpe 0.71; positive = its names lagged the market); long share 67%. Raw: long 9.12%, short -7.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 1.00% | 0.80 | 0.34 |
| mid | 13% | 0.23% | 0.21 | 0.34 |
| high | 33% | 0.62% | 0.88 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | -0.047% | -2.5% | 2517 |
| CLR@2007-05-15 | CLR | -0.038% | -2.1% | 2517 |
| GME@2004-01-02 | GME | 0.035% | 1.9% | 2283 |
| HEES@2006-01-31 | HEES | 0.033% | 1.8% | 2411 |
| AMD@2004-01-02 | AMD | -0.033% | -1.8% | 1531 |
| NXPI@2010-08-06 | NXPI | 0.027% | 1.5% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.027% | -1.5% | 2517 |
| VC@2011-01-10 | VC | 0.027% | 1.5% | 2515 |
| ZGNX@2010-11-23 | ZGNX | -0.026% | -1.4% | 1573 |
| TWP@2004-01-02 | TREX | -0.026% | -1.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00070 | 281.1% | -0.1964% | -1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00101 | 193.5% | -0.1960% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00090 | 171.6% | -0.1539% | -0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00110 | 121.7% | -0.1333% | -0.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00055 | 230.9% | 0.1264% | 0.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00108 | 110.5% | -0.1193% | -0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00096 | 112.2% | -0.1080% | -0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00072 | 145.0% | -0.1037% | -0.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00090 | 114.4% | 0.1033% | 0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00076 | 134.8% | 0.1031% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.18 | 0.46 |

## Trials

Trials in this window, every evaluation counted: **16,872**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
