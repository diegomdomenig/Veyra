# r2_sh1_svr_level_structural__w21_xrev

SH1: minus the persistent off-exchange short ratio net of where the stock trades: -(Q_w ⟂ K), Q_w the volume-weighted logit FINRA short ratio (SV/TV) over w sessions minus its daily median, K = 21-session off-exchange share and log trade size, log price, log 63-session dollar volume, log 63-session volatility; FINRA files and bars through t-1; w = 21; also residual on the 5- and 21-session log returns (is it reversal?).

Family SH, catalogue idea SH1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.08** |
| Sharpe, gross, unsmoothed | 1.08 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.89 / 0.89 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.17 / 1.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 3% / 11% / -8% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.75 |
| IC t-stat (Newey-West, 10 lags) | 2.07 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 2.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.10 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | 0.51 |
| Sharpe, net of the cost model ($100M) | 0.26 |
| annual return, net of 5 bps | 0.97% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.97% / 0.62% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.08 | 1.09 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.08 | 1.09 |
| residual Sharpe after momentum and reversal | 0.89 | 0.95 |
| Sharpe, gross, returns clipped at ±30% | 1.17 | 1.19 |
| rank IC x 100 | 0.15 | 0.19 |
| IC t-stat | 2.07 | 2.55 |
| P&L t-stat, gross, unsmoothed | 3.10 | 3.12 |
| Sharpe, gross, best-net half-life | 0.90 | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 | 0.62 |
| best-net half-life | 40 | 40 |
| style R² | 0.26 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.08 | **0.89** | 0.05 | 0.08 | 0.06 |
| unsmoothed (h0) | 1.08 | 0.89 | 0.05 | 0.08 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.03 | -0.13 | -0.02 | 0.10 | -0.15 | 0.18 | -0.35 | 0.13 | 0.11 | -0.12 | 0.04 | 0.08 | 0.04 | 0.05 | 0.26 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 1.08 | -0.14% | 1.52% | 12.1% |
| 2 | 0.31 | 1.05 | 0.49% | 0.90% | 7.2% |
| 5 | 0.43 | 1.02 | 0.70% | 0.70% | 5.5% |
| 10 | 0.49 | 0.97 | 0.82% | 0.55% | 4.4% |
| 20 | 0.54 | 0.94 | 0.93% | 0.43% | 3.4% |
| 40 | 0.56 | 0.90 | 0.97% | 0.34% | 2.7% |
| 60 | 0.55 | 0.87 | 0.96% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.15 | 0.13 | 0.15 | 0.15 | 0.16 | 0.17 | 0.17 | 0.17 | 0.16 | 0.15 | 0.15 | 0.15 | 0.14 | 0.15 | 0.14 | 0.14 | 0.15 | 0.15 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.40 | 3.23 | 1.49 | 3.23 | 1.49 | 2.69 | 2.18 |
| 2013 | 0.35 | 1.89 | -0.30 | 1.89 | -0.30 | 0.61 | 0.00 |
| 2014 | 0.74 | 4.41 | 2.70 | 4.41 | 2.70 | 2.69 | 2.22 |
| 2015 | 0.21 | 1.84 | 0.29 | 1.84 | 0.29 | 1.35 | 0.85 |
| 2016 | 0.22 | 1.22 | -0.05 | 1.22 | -0.05 | 1.47 | 1.09 |
| 2017 | 0.08 | 2.58 | 0.94 | 2.58 | 0.94 | 2.01 | 1.54 |
| 2018 | -0.57 | -0.62 | -1.88 | -0.62 | -1.88 | -0.20 | -0.59 |
| 2019 | 0.13 | 1.52 | 0.18 | 1.52 | 0.18 | 2.24 | 1.80 |
| 2020 | -0.16 | -0.64 | -1.25 | -0.64 | -1.25 | -0.96 | -1.16 |
| 2021 | 0.09 | 0.46 | -0.52 | 0.46 | -0.52 | 1.43 | 1.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.08

- Top 1% of name-days: 3% of the gross P&L (11% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 1.17 (return a year 1.75% against 1.63%).
- Against the market: long side 1.07% a year (Sharpe 1.32), short side 0.56% (Sharpe 0.69; positive = its names lagged the market); long share 65%. Raw: long 8.95%, short -7.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.86% | 0.72 | 0.35 |
| mid | 17% | 0.27% | 0.25 | 0.34 |
| high | 31% | 0.50% | 0.73 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | -0.049% | -3.0% | 2517 |
| CLR@2007-05-15 | CLR | -0.037% | -2.2% | 2517 |
| AMD@2004-01-02 | AMD | -0.032% | -1.9% | 1531 |
| HEES@2006-01-31 | HEES | 0.031% | 1.9% | 2411 |
| VC@2011-01-10 | VC | 0.027% | 1.7% | 2515 |
| TWP@2004-01-02 | TREX | -0.027% | -1.6% | 2517 |
| SYNA@2004-01-02 | SYNA | -0.026% | -1.6% | 2517 |
| CZR@2012-02-08 |  | -0.026% | -1.6% | 1818 |
| NXPI@2010-08-06 | NXPI | 0.026% | 1.6% | 2517 |
| W@2014-10-02 | W | -0.025% | -1.5% | 1573 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00098 | 193.5% | -0.1905% | -1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00080 | 230.9% | 0.1855% | 1.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00057 | 281.1% | -0.1607% | -1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00093 | 171.6% | -0.1599% | -1.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00106 | 121.7% | -0.1294% | -0.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00104 | 114.4% | 0.1189% | 0.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00106 | 110.5% | -0.1171% | -0.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00097 | 120.1% | -0.1160% | -0.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00073 | 146.0% | -0.1065% | -0.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00051 | 199.7% | 0.1020% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.16 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **16,662**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
