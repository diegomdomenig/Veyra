# r2_in27_stake_depletion__top_dm3y

IN27: how much of their stakes insiders sold over the year. DEP = shares sold (code S, plans and exercise-linked sales included, sell-to-cover excluded) by officers and directors who are people on the roster with a known stake, with K in the last W sessions, over the sum of (stake + those sales); stake = the latest shares after of each common-stock account reported on a Form 3/4/5 in the last 400 days, split-adjusted; CEO, CFO, COO, president and chair only; score -(DEP - its own mean over the trailing 3 years, sampled every 21 sessions at lags 0 .. 693, at least 24 samples), W = 252 sessions.

Family IN, catalogue idea IN27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.90 / 0.90 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.34 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 180% / 11% / 33% |
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.78 |
| IC t-stat (Newey-West, 10 lags) | -2.48 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 12% |
| event IC (scored names only), mean / t-stat | -0.0020 / -2.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.29 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | -0.12% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.66% / -0.19% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.56 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.40 | 0.56 |
| residual Sharpe after momentum and reversal | 0.90 | 0.86 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.51 |
| rank IC x 100 | -0.16 | -0.15 |
| IC t-stat | -2.48 | -2.08 |
| P&L t-stat, gross, unsmoothed | 1.29 | 1.79 |
| Sharpe, gross, best-net half-life | 0.35 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | 0.16 |
| best-net half-life | 2 | 2 |
| style R² | 0.45 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.40 | **0.90** | -0.20 | -0.01 | 0.45 |
| unsmoothed (h0) | 0.40 | 0.90 | -0.20 | -0.01 | 0.45 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | 0.03 | -0.17 | 0.02 | 0.04 | -0.01 | -0.66 | 0.01 | -0.33 | -0.05 | 0.23 | 0.23 | 0.20 | 0.19 | -0.21 | 0.45 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.40 | -0.14% | 0.43% | 3.4% |
| 2 | -0.09 | 0.35 | -0.12% | 0.34% | 2.7% |
| 5 | -0.10 | 0.31 | -0.14% | 0.31% | 2.4% |
| 10 | -0.12 | 0.28 | -0.16% | 0.29% | 2.3% |
| 20 | -0.14 | 0.25 | -0.19% | 0.27% | 2.2% |
| 40 | -0.19 | 0.20 | -0.25% | 0.26% | 2.1% |
| 60 | -0.25 | 0.13 | -0.33% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.17 | -0.18 | -0.18 | -0.18 | -0.19 | -0.19 | -0.19 | -0.19 | -0.20 | -0.20 | -0.19 | -0.19 | -0.19 | -0.18 | -0.18 | -0.18 | -0.19 | -0.19 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | 0.83 | 0.17 | 0.83 | 0.17 | 0.63 | 0.06 |
| 2013 | -0.22 | 0.24 | -0.43 | 0.24 | -0.43 | 0.16 | -0.41 |
| 2014 | -0.30 | -1.36 | -2.03 | -1.36 | -2.03 | -1.40 | -1.98 |
| 2015 | -0.33 | 0.10 | -0.34 | 0.10 | -0.34 | 0.11 | -0.27 |
| 2016 | 0.16 | 1.37 | 0.80 | 1.37 | 0.80 | 1.37 | 0.88 |
| 2017 | -0.11 | -0.29 | -0.89 | -0.29 | -0.89 | -0.27 | -0.79 |
| 2018 | -0.33 | 0.48 | -0.05 | 0.48 | -0.05 | 0.42 | -0.03 |
| 2019 | -0.08 | 1.30 | 0.88 | 1.30 | 0.88 | 1.17 | 0.80 |
| 2020 | -0.15 | 0.67 | 0.27 | 0.67 | 0.27 | 0.62 | 0.26 |
| 2021 | -0.15 | 0.14 | -0.34 | 0.14 | -0.34 | 0.13 | -0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.40

- Top 1% of name-days: 180% of the gross P&L (11% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.45% against 0.53%).
- Against the market: long side 0.68% a year (Sharpe 0.88), short side -0.15% (Sharpe -0.14; positive = its names lagged the market); long share 129%. Raw: long 8.56%, short -8.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 79% | 0.42% | 0.64 | 0.30 |
| mid | -21% | -0.11% | -0.14 | 0.33 |
| high | 42% | 0.22% | 0.31 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EHTH@2006-10-13 | EHTH | -0.041% | -7.7% | 1824 |
| FSLR@2006-11-17 | FSLR | 0.036% | 6.7% | 2517 |
| UNFI@2004-01-02 | UNFI | 0.035% | 6.5% | 2517 |
| WTW@2004-01-02 | WW | -0.032% | -6.0% | 2411 |
| SOLR@2008-07-24 |  | 0.031% | 5.9% | 506 |
| ARGN@2004-01-02 | THRM | 0.031% | 5.7% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.030% | 5.7% | 1620 |
| PENN@2004-01-02 | PENN | 0.029% | 5.5% | 2517 |
| CHUY@2012-07-24 | CHUY | 0.028% | 5.3% | 1841 |
| FARO@2004-01-02 | FARO | 0.027% | 5.1% | 2449 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00104 | 199.7% | 0.2084% | 3.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00115 | 171.6% | 0.1969% | 3.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00106 | 168.1% | -0.1785% | -3.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00122 | 146.0% | -0.1778% | -3.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00119 | 130.0% | 0.1541% | 2.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00118 | 120.1% | 0.1423% | 2.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00069 | 170.8% | -0.1181% | -2.2% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00133 | -86.4% | 0.1145% | 2.1% | yes |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00133 | -84.5% | 0.1122% | 2.1% | yes |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00098 | 112.2% | 0.1104% | 2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | -0.37 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **65,466**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
