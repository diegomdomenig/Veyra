# r2_nw71_busy_day_distraction__quiet

Contrast: z[k] on events with B <= 0.2 only (quiet days; the thesis says these drift least).

Family NW, catalogue idea NW71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.02** |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.05 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.05 / 0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1277% / 18% / -187% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.21 |
| IC t-stat (Newey-West, 10 lags) | -0.41 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.05 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.52 |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -0.74 |
| annual return, net of 5 bps | -1.32% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.65% / 0.07% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 44% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.22.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.02 | 0.02 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.02 | 0.02 |
| residual Sharpe after momentum and reversal | 0.05 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.05 | 0.07 |
| rank IC x 100 | -0.03 | -0.02 |
| IC t-stat | -0.41 | -0.27 |
| P&L t-stat, gross, unsmoothed | -0.05 | 0.07 |
| Sharpe, gross, best-net half-life | -0.16 | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.42 |
| best-net half-life | 40 | 2 |
| style R² | 0.09 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.02 | **0.05** | -0.01 | -0.11 | 0.01 |
| unsmoothed (h0) | -0.02 | 0.05 | -0.01 | -0.11 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.09 | 0.06 | -0.04 | 0.01 | 0.09 | 0.19 | -0.08 | 0.01 | 0.11 | -0.07 | -0.06 | -0.01 | 0.02 | 0.08 | 0.09 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.52 | -0.02 | -2.82% | 2.62% | 20.8% |
| 2 | -0.47 | -0.09 | -2.30% | 1.71% | 13.6% |
| 5 | -0.41 | -0.09 | -1.96% | 1.39% | 11.0% |
| 10 | -0.37 | -0.09 | -1.88% | 1.25% | 9.9% |
| 20 | -0.57 | -0.35 | -2.53% | 0.76% | 6.1% |
| 40 | -0.37 | -0.16 | -1.32% | 0.49% | 3.9% |
| 60 | -0.64 | -0.41 | -1.85% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.00 | -0.06 | -0.09 | -0.07 | -0.03 | -0.05 | -0.02 | -0.05 | -0.02 | -0.03 | 0.01 | 0.00 | 0.03 | -0.01 | -0.00 | 0.03 | -0.02 | 0.06 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 0.59 | -0.05 | 0.59 | -0.05 | 0.46 | 0.12 |
| 2013 | -0.08 | -0.51 | -1.33 | -0.51 | -1.33 | -1.22 | -1.56 |
| 2014 | -0.09 | 0.52 | -0.08 | 0.52 | -0.08 | -0.63 | -0.83 |
| 2015 | 0.11 | -1.01 | -1.66 | -1.01 | -1.66 | -0.45 | -0.73 |
| 2016 | -0.32 | -1.35 | -1.87 | -1.35 | -1.87 | -0.70 | -0.98 |
| 2017 | 0.02 | 0.20 | -0.29 | 0.20 | -0.29 | 1.90 | 1.62 |
| 2018 | 0.15 | 0.98 | 0.54 | 0.98 | 0.54 | 0.30 | 0.07 |
| 2019 | -0.12 | -1.16 | -1.68 | -1.16 | -1.68 | -1.67 | -1.90 |
| 2020 | -0.06 | 0.30 | -0.03 | 0.30 | -0.03 | -1.52 | -1.70 |
| 2021 | -0.12 | 0.37 | 0.07 | 0.37 | 0.07 | 0.91 | 0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.02

- Top 1% of name-days: 1277% of the gross P&L (18% of the absolute contributions); top 10 names: -187%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.25% against -0.09%).
- Against the market: long side 0.02% a year (Sharpe 0.00), short side -0.14% (Sharpe -0.03; positive = its names lagged the market); long share -15%. Raw: long 3.63%, short -3.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1284% | 1.11% | 0.32 | 0.10 |
| mid | -176% | 0.15% | 0.04 | 0.14 |
| high | 1560% | -1.34% | -0.45 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ATRA@2014-10-16 | ATRA | 0.539% | -625.3% | 39 |
| RETA@2016-05-26 | RETA | 0.531% | -615.7% | 8 |
| LOXO@2014-08-01 | LOXO | -0.487% | 564.7% | 43 |
| AVII@2004-01-02 | SRPT | -0.332% | 384.8% | 143 |
| BBIO@2019-06-27 | BBIO | -0.325% | 376.7% | 23 |
| TSLA@2010-06-29 | TSLA | 0.251% | -291.5% | 362 |
| TDSC@2004-01-02 | DDD | -0.249% | 288.5% | 133 |
| INSY@2013-05-02 | INSY | 0.248% | -288.0% | 79 |
| ITCI@2014-01-31 | ITCI | -0.243% | 282.1% | 31 |
| NLNK@2011-11-11 | NLNK | 0.227% | -263.8% | 77 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-09 | RETA@2016-05-26 | RETA | -0.10638 | -46.5% | 4.9474% | -574.7% |  |
| 2017-06-05 | LOXO@2014-08-01 | LOXO | -0.11156 | 43.2% | -4.8151% | 559.3% |  |
| 2018-01-12 | ATRA@2014-10-16 | ATRA | 0.12096 | 27.5% | 3.3312% | -387.0% |  |
| 2014-10-22 | TDSC@2004-01-02 | DDD | 0.21128 | -15.5% | -3.2680% | 379.6% |  |
| 2017-06-08 | NLNK@2011-11-11 | NLNK | -0.06649 | -41.2% | 2.7423% | -318.6% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.02566 | 87.0% | -2.2328% | 259.4% |  |
| 2019-10-07 | AKCA@2017-07-14 | AKCA | -0.06789 | 31.3% | -2.1268% | 247.1% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.02815 | 73.9% | -2.0786% | 241.5% |  |
| 2021-12-31 | BBIO@2019-06-27 | BBIO | -0.13930 | 14.6% | -2.0393% | 236.9% |  |
| 2018-01-02 | INSY@2013-05-02 | INSY | 0.08362 | 19.9% | 1.6603% | -192.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.00 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **81,153**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
