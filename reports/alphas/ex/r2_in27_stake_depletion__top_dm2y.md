# r2_in27_stake_depletion__top_dm2y

IN27: how much of their stakes insiders sold over the year. DEP = shares sold (code S, plans and exercise-linked sales included, sell-to-cover excluded) by officers and directors who are people on the roster with a known stake, with K in the last W sessions, over the sum of (stake + those sales); stake = the latest shares after of each common-stock account reported on a Form 3/4/5 in the last 400 days, split-adjusted; CEO, CFO, COO, president and chair only; score -(DEP - its own mean over the trailing 2 years, sampled every 21 sessions at lags 0 .. 483, at least 16 samples), W = 252 sessions.

Family IN, catalogue idea IN27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.95 / 0.95 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.37 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 163% / 11% / 20% |
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.79 |
| IC t-stat (Newey-West, 10 lags) | -2.57 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 16% |
| event IC (scored names only), mean / t-stat | -0.0020 / -2.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.35 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | -0.10% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / -0.20% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.51 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.41 | 0.51 |
| residual Sharpe after momentum and reversal | 0.95 | 0.84 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.48 |
| rank IC x 100 | -0.16 | -0.15 |
| IC t-stat | -2.57 | -2.09 |
| P&L t-stat, gross, unsmoothed | 1.35 | 1.65 |
| Sharpe, gross, best-net half-life | 0.37 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | 0.11 |
| best-net half-life | 2 | 2 |
| style R² | 0.47 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.41 | **0.95** | -0.20 | -0.01 | 0.47 |
| unsmoothed (h0) | 0.41 | 0.95 | -0.20 | -0.01 | 0.47 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | 0.02 | -0.17 | 0.02 | 0.05 | -0.02 | -0.67 | 0.01 | -0.25 | -0.06 | 0.22 | 0.23 | 0.19 | 0.18 | -0.21 | 0.47 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.41 | -0.15% | 0.45% | 3.6% |
| 2 | -0.07 | 0.37 | -0.10% | 0.35% | 2.8% |
| 5 | -0.09 | 0.33 | -0.13% | 0.32% | 2.5% |
| 10 | -0.12 | 0.29 | -0.16% | 0.30% | 2.4% |
| 20 | -0.13 | 0.27 | -0.17% | 0.28% | 2.2% |
| 40 | -0.15 | 0.23 | -0.21% | 0.27% | 2.2% |
| 60 | -0.20 | 0.17 | -0.28% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.18 | -0.18 | -0.18 | -0.18 | -0.19 | -0.18 | -0.19 | -0.19 | -0.19 | -0.19 | -0.19 | -0.18 | -0.18 | -0.17 | -0.17 | -0.18 | -0.19 | -0.19 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | 1.43 | 0.76 | 1.43 | 0.76 | 1.19 | 0.60 |
| 2013 | -0.24 | 0.21 | -0.47 | 0.21 | -0.47 | 0.11 | -0.46 |
| 2014 | -0.37 | -1.78 | -2.46 | -1.78 | -2.46 | -1.82 | -2.40 |
| 2015 | -0.25 | 0.36 | -0.10 | 0.36 | -0.10 | 0.47 | 0.07 |
| 2016 | 0.04 | 0.98 | 0.39 | 0.98 | 0.39 | 1.02 | 0.52 |
| 2017 | -0.21 | -0.86 | -1.51 | -0.86 | -1.51 | -0.92 | -1.47 |
| 2018 | -0.33 | 0.13 | -0.41 | 0.13 | -0.41 | 0.16 | -0.31 |
| 2019 | -0.16 | 1.02 | 0.56 | 1.02 | 0.56 | 0.93 | 0.54 |
| 2020 | -0.04 | 1.31 | 0.93 | 1.31 | 0.93 | 1.20 | 0.86 |
| 2021 | -0.02 | 0.30 | -0.19 | 0.30 | -0.19 | 0.31 | -0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.41

- Top 1% of name-days: 163% of the gross P&L (11% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.48% against 0.56%).
- Against the market: long side 0.73% a year (Sharpe 0.92), short side -0.17% (Sharpe -0.15; positive = its names lagged the market); long share 132%. Raw: long 8.60%, short -8.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | 0.41% | 0.61 | 0.30 |
| mid | -8% | -0.05% | -0.06 | 0.33 |
| high | 35% | 0.19% | 0.27 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EHTH@2006-10-13 | EHTH | -0.043% | -7.7% | 1824 |
| FSLR@2006-11-17 | FSLR | 0.038% | 6.8% | 2517 |
| UPWK@2018-10-03 | UPWK | 0.032% | 5.7% | 502 |
| ARGN@2004-01-02 | THRM | 0.029% | 5.2% | 2517 |
| UNFI@2004-01-02 | UNFI | 0.028% | 5.0% | 2517 |
| PENN@2004-01-02 | PENN | 0.027% | 4.9% | 2517 |
| SPWRA@2008-09-30 | SPWR | -0.027% | -4.8% | 2331 |
| CHUY@2012-07-24 | CHUY | 0.026% | 4.7% | 2009 |
| RUN@2015-08-05 | RUN | -0.025% | -4.5% | 1299 |
| FARO@2004-01-02 | FARO | 0.025% | 4.4% | 2449 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00104 | 199.7% | 0.2086% | 3.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00104 | 171.6% | 0.1785% | 3.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00118 | 146.0% | -0.1724% | -3.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00099 | 168.1% | -0.1657% | -3.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00125 | 119.6% | -0.1494% | -2.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00077 | 170.8% | -0.1321% | -2.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00104 | 120.1% | 0.1251% | 2.3% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00130 | -84.5% | 0.1096% | 2.0% | yes |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00084 | 130.0% | 0.1093% | 2.0% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00121 | -86.4% | 0.1042% | 1.9% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.32 | -0.20 |

## Trials

Trials in this window, every evaluation counted: **65,823**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
