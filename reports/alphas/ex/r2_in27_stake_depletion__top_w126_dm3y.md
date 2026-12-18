# r2_in27_stake_depletion__top_w126_dm3y

IN27: how much of their stakes insiders sold over the year. DEP = shares sold (code S, plans and exercise-linked sales included, sell-to-cover excluded) by officers and directors who are people on the roster with a known stake, with K in the last W sessions, over the sum of (stake + those sales); stake = the latest shares after of each common-stock account reported on a Form 3/4/5 in the last 400 days, split-adjusted; CEO, CFO, COO, president and chair only; score -(DEP - its own mean over the trailing 3 years, sampled every 21 sessions at lags 0 .. 693, at least 24 samples), W = 126 sessions.

Family IN, catalogue idea IN27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.29** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.62 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.28 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 206% / 11% / 1% |
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.77 |
| IC t-stat (Newey-West, 10 lags) | -2.52 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 14% |
| event IC (scored names only), mean / t-stat | -0.0024 / -3.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.97 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | -0.28% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / -0.44% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.42 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.29 | 0.42 |
| residual Sharpe after momentum and reversal | 0.62 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.40 |
| rank IC x 100 | -0.16 | -0.15 |
| IC t-stat | -2.52 | -2.15 |
| P&L t-stat, gross, unsmoothed | 0.97 | 1.39 |
| Sharpe, gross, best-net half-life | 0.20 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | 0.04 |
| best-net half-life | 20 | 20 |
| style R² | 0.44 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.29 | **0.62** | -0.19 | 0.03 | 0.42 |
| unsmoothed (h0) | 0.29 | 0.62 | -0.19 | 0.03 | 0.42 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | 0.02 | -0.15 | 0.05 | 0.04 | 0.05 | -0.65 | -0.03 | -0.19 | -0.09 | 0.15 | 0.15 | 0.14 | 0.11 | -0.14 | 0.44 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.29 | -0.36% | 0.49% | 3.9% |
| 2 | -0.21 | 0.27 | -0.28% | 0.38% | 3.0% |
| 5 | -0.21 | 0.24 | -0.28% | 0.35% | 2.7% |
| 10 | -0.21 | 0.22 | -0.28% | 0.32% | 2.6% |
| 20 | -0.21 | 0.20 | -0.28% | 0.30% | 2.4% |
| 40 | -0.23 | 0.17 | -0.30% | 0.29% | 2.3% |
| 60 | -0.28 | 0.11 | -0.38% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.16 | -0.17 | -0.18 | -0.19 | -0.19 | -0.20 | -0.21 | -0.21 | -0.21 | -0.21 | -0.22 | -0.21 | -0.21 | -0.20 | -0.20 | -0.20 | -0.20 | -0.20 | -0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.00 | 1.33 | 0.62 | 1.33 | 0.62 | 0.74 | 0.23 |
| 2013 | -0.21 | 0.96 | 0.26 | 0.96 | 0.26 | 0.33 | -0.16 |
| 2014 | -0.13 | -0.60 | -1.40 | -0.60 | -1.40 | -0.88 | -1.41 |
| 2015 | -0.31 | 0.16 | -0.39 | 0.16 | -0.39 | 0.08 | -0.30 |
| 2016 | -0.02 | 0.41 | -0.25 | 0.41 | -0.25 | 0.50 | 0.03 |
| 2017 | -0.07 | -0.12 | -0.75 | -0.12 | -0.75 | -0.33 | -0.76 |
| 2018 | -0.52 | -0.39 | -0.94 | -0.39 | -0.94 | 0.27 | -0.15 |
| 2019 | -0.03 | 1.08 | 0.55 | 1.08 | 0.55 | 0.98 | 0.60 |
| 2020 | -0.10 | 0.80 | 0.40 | 0.80 | 0.40 | 0.72 | 0.39 |
| 2021 | -0.18 | -0.82 | -1.39 | -0.82 | -1.39 | -0.67 | -1.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.29

- Top 1% of name-days: 206% of the gross P&L (11% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.35% against 0.38%).
- Against the market: long side 0.65% a year (Sharpe 0.79), short side -0.27% (Sharpe -0.25; positive = its names lagged the market); long share 172%. Raw: long 8.53%, short -8.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.15% | 0.23 | 0.29 |
| mid | 9% | 0.03% | 0.04 | 0.33 |
| high | 52% | 0.20% | 0.27 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.033% | -8.8% | 2273 |
| FARO@2004-01-02 | FARO | 0.033% | 8.6% | 2449 |
| EPZM@2013-05-31 | EPZM | 0.028% | 7.4% | 1486 |
| ARGN@2004-01-02 | THRM | 0.028% | 7.3% | 2517 |
| CD@2004-01-02 | CAR | 0.027% | 7.2% | 2517 |
| IPHI@2010-11-11 |  | -0.027% | -7.1% | 1524 |
| EHTH@2006-10-13 | EHTH | -0.026% | -7.0% | 1824 |
| TLRY@2018-07-19 | TLRY | -0.026% | -7.0% | 361 |
| FPRX@2013-09-18 | FPRX | -0.026% | -6.9% | 1030 |
| PENN@2004-01-02 | PENN | 0.026% | 6.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00122 | 168.1% | -0.2053% | -5.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00092 | 199.7% | 0.1835% | 4.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00115 | 130.0% | 0.1499% | 4.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00083 | 171.6% | 0.1419% | 3.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00114 | 120.1% | 0.1371% | 3.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00090 | 146.0% | 0.1321% | 3.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00077 | 170.8% | -0.1308% | -3.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00139 | -84.5% | 0.1171% | 3.1% | yes |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00135 | -86.4% | 0.1166% | 3.1% | yes |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00103 | 112.2% | 0.1154% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | -0.35 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **65,865**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
