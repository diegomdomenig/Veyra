# r2_ps6_rev_ex_jump__1530_g1

__1530 with gamma = 1.

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.12** |
| Sharpe, gross, unsmoothed | 1.12 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.88 / 0.88 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.16 / 1.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 39% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.33 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 2.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.05 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.34 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.91 |
| annual return, net of 5 bps | 0.28% |
| daily turnover | 18.1% |
| cost-model cost a year | 5.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.45% / 1.37% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.12 | 0.82 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.12 | 0.82 |
| residual Sharpe after momentum and reversal | 0.88 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 1.16 | 0.85 |
| rank IC x 100 | 0.34 | 0.47 |
| IC t-stat | 2.33 | 2.58 |
| P&L t-stat, gross, unsmoothed | 3.05 | 2.49 |
| Sharpe, gross, best-net half-life | 0.86 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | 0.07 |
| best-net half-life | 10 | 20 |
| style R² | 0.57 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.12 | **0.88** | 0.02 | 0.70 | 0.70 |
| unsmoothed (h0) | 1.12 | 0.88 | 0.02 | 0.70 | 0.70 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.34 | 0.06 | -0.11 | 0.06 | 0.22 | -0.21 | -0.67 | -0.05 | -0.24 | 0.10 | 0.22 | 0.14 | 0.04 | -0.02 | 0.57 | -0.96 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.34 | 1.12 | -4.21% | 7.48% | 59.3% |
| 2 | -0.34 | 1.05 | -1.09% | 4.23% | 33.6% |
| 5 | -0.05 | 0.96 | -0.17% | 3.03% | 24.1% |
| 10 | 0.09 | 0.86 | 0.28% | 2.28% | 18.1% |
| 20 | 0.07 | 0.66 | 0.25% | 1.69% | 13.4% |
| 40 | -0.03 | 0.40 | -0.12% | 1.26% | 10.0% |
| 60 | -0.11 | 0.26 | -0.41% | 1.08% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.03 | 0.04 | 0.02 | -0.03 | -0.08 | -0.09 | -0.07 | -0.04 | 0.05 | 0.11 | 0.08 | 0.05 | -0.00 | -0.05 | -0.06 | -0.07 | -0.15 | -0.18 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 2.83 | -2.44 | 2.83 | -2.44 | 1.59 | 0.20 |
| 2013 | 0.73 | 4.17 | -1.82 | 4.17 | -1.82 | 2.10 | 0.34 |
| 2014 | 0.26 | 0.76 | -3.32 | 0.76 | -3.32 | -0.56 | -1.62 |
| 2015 | 0.58 | 1.49 | -1.98 | 1.49 | -1.98 | -0.03 | -0.96 |
| 2016 | 0.18 | 1.09 | -2.32 | 1.09 | -2.32 | 1.08 | -0.04 |
| 2017 | 0.76 | 1.75 | -2.64 | 1.75 | -2.64 | 2.18 | 0.79 |
| 2018 | 0.03 | 0.10 | -4.07 | 0.10 | -4.07 | -0.05 | -1.31 |
| 2019 | -0.39 | -0.59 | -4.29 | -0.59 | -4.29 | 2.24 | 1.06 |
| 2020 | 0.99 | 2.21 | 1.14 | 2.21 | 1.14 | 1.18 | 0.84 |
| 2021 | 0.04 | -0.03 | -2.09 | -0.03 | -2.09 | 0.92 | 0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.12

- Top 1% of name-days: 39% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.16 (return a year 3.51% against 3.51%).
- Against the market: long side 1.67% a year (Sharpe 1.02), short side 1.85% (Sharpe 1.14; positive = its names lagged the market); long share 47%. Raw: long 9.52%, short -6.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 1.72% | 1.35 | 0.34 |
| mid | 29% | 1.03% | 0.80 | 0.34 |
| high | 22% | 0.76% | 0.62 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2004-01-02 | ICPT | -0.032% | -0.9% | 2013 |
| UAUA@2006-02-02 | UAL | 0.031% | 0.9% | 2517 |
| IPOA@2017-09-29 | SPCE | -0.029% | -0.8% | 545 |
| GCO@2004-01-02 | GCO | 0.029% | 0.8% | 2517 |
| MVIS@2004-01-02 | MVIS | -0.029% | -0.8% | 232 |
| WFR@2004-01-02 | SUNE | 0.029% | 0.8% | 671 |
| INSM@2004-01-02 | INSM | 0.027% | 0.8% | 2054 |
| WVE@2015-11-11 | WVE | 0.026% | 0.7% | 632 |
| KOP@2006-02-01 | KOP | 0.025% | 0.7% | 2496 |
| IMMU@2004-01-02 |  | -0.025% | -0.7% | 920 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00080 | 281.1% | -0.2244% | -0.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00150 | 121.7% | -0.1820% | -0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00061 | 295.4% | 0.1815% | 0.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00149 | 99.8% | -0.1483% | -0.4% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00064 | 229.0% | -0.1461% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00094 | 145.0% | 0.1362% | 0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00059 | 230.9% | -0.1361% | -0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00064 | 193.5% | 0.1233% | 0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00092 | 130.4% | 0.1194% | 0.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00095 | 124.5% | 0.1187% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.22 | 0.46 |

## Trials

Trials in this window, every evaluation counted: **2,536**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
