# r2_ps6_rev_ex_jump__1530_k10

__1530 over day t and t-1 .. t-9 (k = 10).

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.94 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.53 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.99 / 0.99 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 49% / 12% / 2% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.42 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.49 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.77 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | 0.39% |
| daily turnover | 12.2% |
| cost-model cost a year | 3.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.13% / 1.05% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 0.66 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.94 | 0.66 |
| residual Sharpe after momentum and reversal | 0.53 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.99 | 0.69 |
| rank IC x 100 | 0.19 | 0.25 |
| IC t-stat | 1.42 | 1.44 |
| P&L t-stat, gross, unsmoothed | 2.49 | 1.92 |
| Sharpe, gross, best-net half-life | 0.75 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.07 |
| best-net half-life | 10 | 10 |
| style R² | 0.47 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.94 | **0.53** | -0.00 | 0.69 | 0.67 |
| unsmoothed (h0) | 0.94 | 0.53 | -0.00 | 0.69 | 0.67 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.32 | 0.05 | -0.13 | 0.08 | 0.24 | -0.24 | -0.55 | -0.07 | -0.26 | 0.15 | 0.24 | 0.17 | 0.17 | -0.03 | 0.47 | -0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.77 | 0.94 | -2.43% | 5.16% | 41.0% |
| 2 | -0.09 | 0.89 | -0.28% | 2.69% | 21.3% |
| 5 | 0.07 | 0.84 | 0.20% | 1.99% | 15.8% |
| 10 | 0.13 | 0.75 | 0.39% | 1.54% | 12.2% |
| 20 | 0.07 | 0.55 | 0.21% | 1.17% | 9.3% |
| 40 | -0.04 | 0.32 | -0.14% | 0.90% | 7.1% |
| 60 | -0.12 | 0.20 | -0.38% | 0.78% | 6.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.00 | 0.04 | 0.04 | 0.04 | 0.06 | 0.04 | 0.04 | 0.04 | 0.09 | 0.12 | 0.04 | -0.06 | -0.10 | -0.15 | -0.11 | -0.09 | -0.12 | -0.11 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.35 | 0.91 | -3.03 | 0.91 | -3.03 | 1.58 | 0.48 |
| 2013 | 0.44 | 3.80 | -0.84 | 3.80 | -0.84 | 1.28 | -0.04 |
| 2014 | -0.09 | -0.19 | -2.93 | -0.19 | -2.93 | -0.83 | -1.63 |
| 2015 | -0.04 | 0.36 | -2.11 | 0.36 | -2.11 | -0.17 | -0.88 |
| 2016 | 0.14 | 0.34 | -2.33 | 0.34 | -2.33 | 1.59 | 0.73 |
| 2017 | 1.03 | 2.96 | -0.42 | 2.96 | -0.42 | 2.06 | 0.96 |
| 2018 | -0.05 | 0.35 | -2.91 | 0.35 | -2.91 | 0.04 | -0.93 |
| 2019 | 0.17 | 0.98 | -1.79 | 0.98 | -1.79 | 2.36 | 1.49 |
| 2020 | 0.63 | 1.93 | 1.19 | 1.93 | 1.19 | 0.77 | 0.49 |
| 2021 | 0.03 | 0.20 | -1.32 | 0.20 | -1.32 | 0.95 | 0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.94

- Top 1% of name-days: 49% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 3.01% against 2.98%).
- Against the market: long side 1.36% a year (Sharpe 0.84), short side 1.61% (Sharpe 0.98; positive = its names lagged the market); long share 46%. Raw: long 9.25%, short -6.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 1.03% | 0.85 | 0.33 |
| mid | 36% | 1.08% | 0.82 | 0.34 |
| high | 29% | 0.86% | 0.69 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.040% | 1.3% | 1742 |
| CLF@2004-01-02 | CLF | -0.035% | -1.2% | 2223 |
| INSM@2004-01-02 | INSM | 0.032% | 1.1% | 2054 |
| ICPT@2012-10-11 | ICPT | -0.030% | -1.0% | 2013 |
| SNTA@2007-02-06 | MDGL | 0.028% | 0.9% | 1319 |
| UNFI@2004-01-02 | UNFI | -0.028% | -0.9% | 2517 |
| UAUA@2006-02-02 | UAL | 0.028% | 0.9% | 2517 |
| TGTX@2013-05-30 | TGTX | 0.027% | 0.9% | 1563 |
| SUPN@2012-05-01 | SUPN | 0.027% | 0.9% | 1638 |
| CLNE@2007-05-25 | CLNE | -0.026% | -0.9% | 1136 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00098 | 281.1% | -0.2759% | -0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00164 | 121.7% | -0.2000% | -0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00081 | 193.5% | 0.1562% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00104 | 145.0% | 0.1515% | 0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00047 | 295.4% | 0.1374% | 0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00075 | 171.6% | 0.1284% | 0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00095 | 124.5% | 0.1177% | 0.4% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00103 | 106.0% | -0.1086% | -0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00102 | 99.8% | -0.1015% | -0.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00105 | 96.0% | -0.1008% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.16 | 0.44 |

## Trials

Trials in this window, every evaluation counted: **8,402**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
