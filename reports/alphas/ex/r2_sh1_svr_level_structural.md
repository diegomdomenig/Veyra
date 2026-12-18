# r2_sh1_svr_level_structural

SH1: minus the persistent off-exchange short ratio net of where the stock trades: -(Q_w ⟂ K), Q_w the volume-weighted logit FINRA short ratio (SV/TV) over w sessions minus its daily median, K = 21-session off-exchange share and log trade size, log price, log 63-session dollar volume, log 63-session volatility; FINRA files and bars through t-1; w = 126 sessions (the catalogue's expected best).

Family SH, catalogue idea SH1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.75 / 0.75 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.95 / 0.95 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1% / 11% / -9% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.53 |
| IC t-stat (Newey-West, 10 lags) | 1.52 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.66 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.45 |
| Sharpe, net, traded one session later | 0.53 |
| Sharpe, net of the cost model ($100M) | 0.27 |
| annual return, net of 5 bps | 0.90% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / 0.59% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.97 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.93 | 0.97 |
| residual Sharpe after momentum and reversal | 0.75 | 0.86 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 1.01 |
| rank IC x 100 | 0.11 | 0.17 |
| IC t-stat | 1.52 | 2.20 |
| P&L t-stat, gross, unsmoothed | 2.66 | 2.81 |
| Sharpe, gross, best-net half-life | 0.89 | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 | 0.63 |
| best-net half-life | 10 | 20 |
| style R² | 0.25 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.93 | **0.75** | 0.07 | 0.07 | 0.07 |
| unsmoothed (h0) | 0.93 | 0.75 | 0.07 | 0.07 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.00 | -0.12 | -0.02 | 0.10 | -0.13 | 0.19 | -0.33 | 0.16 | 0.10 | -0.14 | 0.03 | 0.06 | 0.04 | 0.08 | 0.25 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.45 | 0.93 | 0.71% | 0.53% | 4.2% |
| 2 | 0.54 | 0.93 | 0.88% | 0.37% | 2.9% |
| 5 | 0.56 | 0.91 | 0.90% | 0.32% | 2.6% |
| 10 | 0.56 | 0.89 | 0.90% | 0.30% | 2.4% |
| 20 | 0.55 | 0.88 | 0.90% | 0.28% | 2.2% |
| 40 | 0.50 | 0.82 | 0.81% | 0.26% | 2.1% |
| 60 | 0.45 | 0.76 | 0.73% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.11 | 0.10 | 0.10 | 0.09 | 0.10 | 0.09 | 0.09 | 0.09 | 0.08 | 0.08 | 0.07 | 0.07 | 0.07 | 0.07 | 0.06 | 0.06 | 0.06 | 0.05 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | 2.99 | 2.23 | 2.99 | 2.23 | 2.83 | 2.31 |
| 2013 | -0.05 | 0.27 | -0.57 | 0.27 | -0.57 | 0.19 | -0.40 |
| 2014 | 0.21 | 2.90 | 2.21 | 2.90 | 2.21 | 2.49 | 2.01 |
| 2015 | -0.00 | 1.38 | 0.70 | 1.38 | 0.70 | 1.43 | 0.94 |
| 2016 | 0.36 | 1.62 | 1.11 | 1.62 | 1.11 | 1.44 | 1.07 |
| 2017 | 0.18 | 2.50 | 1.88 | 2.50 | 1.88 | 2.14 | 1.71 |
| 2018 | -0.45 | -0.21 | -0.72 | -0.21 | -0.72 | -0.19 | -0.57 |
| 2019 | 0.27 | 2.78 | 2.15 | 2.78 | 2.15 | 2.54 | 2.09 |
| 2020 | -0.24 | -1.36 | -1.66 | -1.36 | -1.66 | -0.90 | -1.11 |
| 2021 | 0.38 | 1.29 | 0.90 | 1.29 | 0.90 | 1.31 | 1.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.93

- Top 1% of name-days: 1% of the gross P&L (11% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 1.50% against 1.49%).
- Against the market: long side 0.88% a year (Sharpe 1.05), short side 0.61% (Sharpe 0.70; positive = its names lagged the market); long share 59%. Raw: long 8.76%, short -7.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | 1.23% | 0.89 | 0.34 |
| mid | -2% | -0.04% | -0.03 | 0.34 |
| high | 19% | 0.29% | 0.43 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | -0.038% | -2.6% | 2517 |
| W@2014-10-02 | W | -0.031% | -2.1% | 1573 |
| CTRN@2005-05-18 | CTRN | 0.031% | 2.1% | 2498 |
| SGMS@2004-01-02 | SGMS | -0.031% | -2.1% | 2517 |
| TWP@2004-01-02 | TREX | -0.030% | -2.0% | 2517 |
| NXPI@2010-08-06 | NXPI | 0.030% | 2.0% | 2517 |
| AMD@2004-01-02 | AMD | -0.030% | -2.0% | 1531 |
| WAL@2005-06-30 | WAL | 0.029% | 1.9% | 2517 |
| CLR@2007-05-15 | CLR | -0.029% | -1.9% | 2517 |
| EXAS@2004-01-02 | EXAS | -0.028% | -1.9% | 2516 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00094 | 230.9% | 0.2176% | 1.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00047 | 295.4% | 0.1398% | 0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00061 | 193.5% | -0.1183% | -0.8% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00105 | 110.5% | -0.1161% | -0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00093 | 121.7% | -0.1126% | -0.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00099 | 112.2% | -0.1106% | -0.7% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00098 | 106.0% | 0.1043% | 0.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00036 | 281.1% | 0.1022% | 0.7% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00118 | -72.0% | 0.0852% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00069 | 119.6% | 0.0831% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.14 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **15,108**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
