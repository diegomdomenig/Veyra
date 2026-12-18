# r2_ow1_skill_trade_follow__rank

13F trades of active filers (10-500 positions) weighted by point-in-time trade skill (SKT: buys minus sells, sector-relative return over the quarter after disclosure); rank transform instead of z.

Family OW, catalogue idea OW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.39 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.31 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -3% / 12% / 19% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.78 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 1.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.12 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.68 |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -1.35 |
| annual return, net of 5 bps | -0.54% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / 0.10% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.13 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.35 | 0.13 |
| residual Sharpe after momentum and reversal | 0.39 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.09 |
| rank IC x 100 | 0.08 | 0.06 |
| IC t-stat | 1.78 | 1.18 |
| P&L t-stat, gross, unsmoothed | 1.12 | 0.43 |
| Sharpe, gross, best-net half-life | 0.24 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.52 | -0.63 |
| best-net half-life | 5 | 10 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.35 | **0.39** | -0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.35 | 0.39 | -0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.04 | -0.05 | 0.05 | -0.03 | 0.01 | -0.04 | 0.06 | -0.04 | 0.00 | 0.04 | 0.02 | 0.05 | 0.01 | -0.06 | 0.02 | -0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | 0.35 | -0.71% | 0.82% | 6.5% |
| 2 | -0.57 | 0.27 | -0.59% | 0.62% | 4.9% |
| 5 | -0.52 | 0.24 | -0.54% | 0.54% | 4.3% |
| 10 | -0.52 | 0.17 | -0.55% | 0.48% | 3.8% |
| 20 | -0.59 | 0.04 | -0.63% | 0.43% | 3.4% |
| 40 | -0.63 | -0.06 | -0.70% | 0.38% | 3.1% |
| 60 | -0.64 | -0.11 | -0.74% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.07 | 0.06 | 0.08 | 0.07 | 0.08 | 0.09 | 0.10 | 0.09 | 0.09 | 0.08 | 0.08 | 0.09 | 0.09 | 0.07 | 0.06 | 0.04 | 0.04 | 0.06 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.19 | 0.08 | -1.17 | 0.08 | -1.17 | 0.06 | -0.81 |
| 2013 | 0.15 | 1.94 | 0.81 | 1.94 | 0.81 | 1.82 | 1.05 |
| 2014 | 0.37 | 1.17 | 0.04 | 1.17 | 0.04 | 1.13 | 0.29 |
| 2015 | 0.18 | -0.75 | -1.85 | -0.75 | -1.85 | -0.60 | -1.38 |
| 2016 | -0.07 | -1.20 | -2.25 | -1.20 | -2.25 | -1.19 | -1.99 |
| 2017 | -0.19 | -1.18 | -2.18 | -1.18 | -2.18 | -1.16 | -1.92 |
| 2018 | 0.14 | 0.76 | -0.40 | 0.76 | -0.40 | 0.95 | 0.08 |
| 2019 | -0.00 | -0.26 | -1.30 | -0.26 | -1.30 | -0.74 | -1.49 |
| 2020 | 0.14 | 1.21 | 0.33 | 1.21 | 0.33 | 0.68 | 0.03 |
| 2021 | 0.27 | 1.50 | 0.62 | 1.50 | 0.62 | 1.28 | 0.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.35

- Top 1% of name-days: -3% of the gross P&L (12% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.31% against 0.36%).
- Against the market: long side 0.25% a year (Sharpe 0.28), short side 0.10% (Sharpe 0.12; positive = its names lagged the market); long share 71%. Raw: long 8.11%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -68% | -0.25% | -0.36 | 0.33 |
| mid | 107% | 0.39% | 0.56 | 0.36 |
| high | 61% | 0.22% | 0.39 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | 0.037% | 10.2% | 2517 |
| CRZO@2004-01-02 |  | -0.035% | -9.8% | 2013 |
| INSM@2004-01-02 | INSM | 0.033% | 9.1% | 2055 |
| GME@2004-01-02 | GME | 0.030% | 8.3% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.029% | 7.9% | 985 |
| ISIS@2004-01-02 | IONS | 0.026% | 7.2% | 2517 |
| GPAC@2015-10-29 | PRPL | -0.026% | -7.1% | 442 |
| FOSL@2004-01-02 | FOSL | 0.026% | 7.1% | 2053 |
| EBIX@2004-01-02 | EBIX | -0.025% | -7.0% | 2517 |
| PRTA@2012-12-21 | PRTA | -0.025% | -6.9% | 1911 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00084 | 230.9% | 0.1946% | 5.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00094 | 172.2% | -0.1611% | -4.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00095 | 145.0% | -0.1377% | -3.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00093 | 146.0% | -0.1362% | -3.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00107 | 109.7% | 0.1179% | 3.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00042 | 281.1% | -0.1171% | -3.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00068 | 170.8% | 0.1165% | 3.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00089 | 130.4% | -0.1161% | -3.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00089 | 130.0% | 0.1160% | 3.2% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00101 | 110.5% | 0.1118% | 3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.16 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **16,480**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
