# r2_sh4_svr_trend__s63_xeaq

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (63, 252), q* without the earnings-reaction days.

Family SH, catalogue idea SH4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.00** |
| Sharpe, gross, unsmoothed | 1.00 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.88 / 0.88 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.12 / 1.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1% / 11% / -1% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.47 |
| IC t-stat (Newey-West, 10 lags) | 1.42 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 1.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.25 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | 0.49 |
| Sharpe, net of the cost model ($100M) | 0.05 |
| annual return, net of 5 bps | 0.59% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.42% / 0.78% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.00 | 0.81 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.00 | 0.81 |
| residual Sharpe after momentum and reversal | 0.88 | 0.77 |
| Sharpe, gross, returns clipped at ±30% | 1.12 | 0.92 |
| rank IC x 100 | 0.08 | 0.13 |
| IC t-stat | 1.42 | 1.63 |
| P&L t-stat, gross, unsmoothed | 3.25 | 2.60 |
| Sharpe, gross, best-net half-life | 0.99 | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 | 0.32 |
| best-net half-life | 40 | 40 |
| style R² | 0.10 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.00 | **0.88** | 0.03 | 0.03 | 0.02 |
| unsmoothed (h0) | 1.00 | 0.88 | 0.03 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.04 | 0.07 | -0.03 | 0.02 | 0.13 | 0.08 | -0.14 | -0.08 | 0.09 | -0.07 | 0.01 | -0.06 | 0.01 | 0.07 | 0.10 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.06 | 1.00 | 0.08% | 0.84% | 6.7% |
| 2 | 0.21 | 0.91 | 0.25% | 0.56% | 4.5% |
| 5 | 0.25 | 0.88 | 0.29% | 0.48% | 3.8% |
| 10 | 0.31 | 0.89 | 0.36% | 0.42% | 3.4% |
| 20 | 0.41 | 0.95 | 0.48% | 0.38% | 3.0% |
| 40 | 0.49 | 0.99 | 0.59% | 0.35% | 2.7% |
| 60 | 0.48 | 0.96 | 0.59% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.08 | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.05 | 0.05 | 0.05 | 0.04 | 0.05 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 1.59 | 0.36 | 1.59 | 0.36 | 2.28 | 1.71 |
| 2013 | 0.16 | 0.38 | -0.94 | 0.38 | -0.94 | -0.90 | -1.49 |
| 2014 | 0.35 | 1.38 | 0.16 | 1.38 | 0.16 | 0.33 | -0.26 |
| 2015 | -0.22 | -0.91 | -1.97 | -0.91 | -1.97 | -0.80 | -1.42 |
| 2016 | 0.15 | 2.00 | 1.04 | 2.00 | 1.04 | 2.00 | 1.50 |
| 2017 | -0.14 | 1.14 | 0.07 | 1.14 | 0.07 | 2.28 | 1.73 |
| 2018 | 0.12 | 1.17 | 0.10 | 1.17 | 0.10 | 0.43 | -0.13 |
| 2019 | 0.01 | 0.51 | -0.49 | 0.51 | -0.49 | 1.18 | 0.62 |
| 2020 | 0.17 | 0.81 | 0.26 | 0.81 | 0.26 | 0.64 | 0.29 |
| 2021 | 0.08 | 2.11 | 1.32 | 2.11 | 1.32 | 2.30 | 1.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.00

- Top 1% of name-days: -1% of the gross P&L (11% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 1.28% against 1.17%).
- Against the market: long side 0.56% a year (Sharpe 0.85), short side 0.62% (Sharpe 0.98; positive = its names lagged the market); long share 47%. Raw: long 8.41%, short -7.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.06% | -0.08 | 0.32 |
| mid | 49% | 0.58% | 0.79 | 0.34 |
| high | 56% | 0.66% | 1.04 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.036% | -3.1% | 2517 |
| IMMU@2004-01-02 |  | 0.033% | 2.9% | 926 |
| IRBT@2005-11-09 | IRBT | -0.029% | -2.5% | 2517 |
| X@2004-01-02 | X | 0.027% | 2.3% | 2517 |
| ESPR@2013-06-26 | ESPR | -0.025% | -2.1% | 1762 |
| SGMS@2004-01-02 | SGMS | -0.024% | -2.0% | 2517 |
| YELL@2004-01-02 | YRCW | 0.023% | 2.0% | 1386 |
| CCw@2015-06-19 | CC | 0.022% | 1.9% | 1385 |
| AGIO@2013-07-24 | AGIO | 0.022% | 1.9% | 1868 |
| IMGN@2004-01-02 | IMGN | -0.022% | -1.9% | 1508 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00056 | 295.4% | -0.1664% | -1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00068 | 230.9% | 0.1569% | 1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00078 | 193.5% | -0.1512% | -1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00079 | 170.8% | 0.1352% | 1.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00047 | 281.1% | -0.1331% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00072 | 171.6% | -0.1239% | -1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00081 | 145.0% | -0.1171% | -1.0% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00099 | 110.5% | -0.1093% | -0.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00082 | 130.0% | 0.1068% | 0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00085 | 121.7% | -0.1030% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | 0.09 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **60,986**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
