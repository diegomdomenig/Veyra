# r2_ps6_rev_ex_jump__g1

PS6 with gamma = 1: follow jump days at full weight.

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.95 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.72 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.97 / 0.97 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.06 |
| IC t-stat (Newey-West, 10 lags) | 0.19 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.35 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.62 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | -0.16% |
| daily turnover | 13.3% |
| cost-model cost a year | 4.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.03% / 0.74% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 0.78 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.95 | 0.78 |
| residual Sharpe after momentum and reversal | 0.72 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 0.79 |
| rank IC x 100 | 0.03 | 0.14 |
| IC t-stat | 0.19 | 0.75 |
| P&L t-stat, gross, unsmoothed | 2.35 | 1.99 |
| Sharpe, gross, best-net half-life | 0.55 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | 0.00 |
| best-net half-life | 20 | 20 |
| style R² | 0.53 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.95 | **0.72** | 0.02 | 0.74 | 0.90 |
| unsmoothed (h0) | 0.95 | 0.72 | 0.02 | 0.74 | 0.90 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.33 | 0.02 | -0.12 | 0.06 | 0.20 | -0.42 | -0.48 | -0.17 | -0.28 | 0.19 | 0.29 | 0.22 | 0.08 | -0.11 | 0.53 | -0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.62 | 0.95 | -4.77% | 7.33% | 58.1% |
| 2 | -0.61 | 0.87 | -1.82% | 4.16% | 33.0% |
| 5 | -0.26 | 0.81 | -0.80% | 2.99% | 23.7% |
| 10 | -0.07 | 0.74 | -0.22% | 2.25% | 17.9% |
| 20 | -0.05 | 0.55 | -0.16% | 1.67% | 13.3% |
| 40 | -0.13 | 0.30 | -0.46% | 1.25% | 9.9% |
| 60 | -0.19 | 0.17 | -0.70% | 1.07% | 8.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.06 | 0.03 | -0.04 | -0.07 | -0.08 | -0.06 | -0.02 | 0.03 | 0.12 | 0.08 | 0.05 | 0.01 | -0.04 | -0.06 | -0.05 | -0.14 | -0.15 | -0.16 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 1.97 | -3.29 | 1.97 | -3.29 | 1.59 | 0.66 |
| 2013 | 0.44 | 3.46 | -2.47 | 3.46 | -2.47 | 0.72 | -0.48 |
| 2014 | -0.14 | -0.18 | -4.42 | -0.18 | -4.42 | -0.91 | -1.67 |
| 2015 | -0.16 | 0.69 | -2.92 | 0.69 | -2.92 | -0.70 | -1.33 |
| 2016 | -0.49 | -0.73 | -4.46 | -0.73 | -4.46 | 1.10 | 0.22 |
| 2017 | 0.37 | 1.73 | -2.72 | 1.73 | -2.72 | 1.56 | 0.57 |
| 2018 | -0.01 | 0.48 | -3.56 | 0.48 | -3.56 | -0.29 | -1.14 |
| 2019 | -0.48 | -0.29 | -4.07 | -0.29 | -4.07 | 2.11 | 1.30 |
| 2020 | 0.55 | 2.28 | 1.15 | 2.28 | 1.15 | 0.61 | 0.34 |
| 2021 | 0.14 | 0.60 | -1.58 | 0.60 | -1.58 | 0.97 | 0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.95

- Top 1% of name-days: 67% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 2.77% against 2.81%).
- Against the market: long side 1.42% a year (Sharpe 0.91), short side 1.40% (Sharpe 0.92; positive = its names lagged the market); long share 50%. Raw: long 9.26%, short -6.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.57% | 0.48 | 0.33 |
| mid | 43% | 1.20% | 0.97 | 0.34 |
| high | 37% | 1.04% | 0.86 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | -0.041% | -1.4% | 588 |
| MGNX@2013-10-10 | MGNX | 0.035% | 1.2% | 1742 |
| ICPT@2004-01-02 | ICPT | -0.034% | -1.2% | 2013 |
| BWS@2004-01-02 | CAL | 0.029% | 1.0% | 2517 |
| NAHC@2005-04-21 | HOLI | 0.028% | 1.0% | 2390 |
| CLVS@2011-11-16 | CLVS | 0.027% | 1.0% | 1913 |
| LRN@2007-12-13 | LRN | -0.027% | -1.0% | 2517 |
| WFR@2004-01-02 | SUNE | 0.027% | 1.0% | 671 |
| BZH@2004-01-02 | BZH | 0.026% | 0.9% | 2307 |
| UAUA@2006-02-02 | UAL | 0.026% | 0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00079 | 281.1% | -0.2223% | -0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00145 | 121.7% | -0.1759% | -0.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00161 | 99.8% | -0.1602% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00092 | 171.6% | 0.1577% | 0.6% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00055 | 229.0% | -0.1253% | -0.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00089 | 140.1% | 0.1253% | 0.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00059 | 199.7% | -0.1183% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00078 | 145.0% | 0.1131% | 0.4% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.00173 | -61.9% | 0.1070% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00097 | 109.7% | 0.1069% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | 0.07 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **2,144**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
