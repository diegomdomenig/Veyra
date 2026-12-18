# r2_ps55_rev_gate_illiq_shock__1530_iprev_s10

__1530_gate_iprev with the spread over the 10 newest terms.

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.04** |
| Sharpe, gross, unsmoothed | 2.04 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.00 / 2.00 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.11 / 2.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 29% / 11% / 6% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 2.59 |
| IC t-stat (Newey-West, 10 lags) | 7.94 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 7.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 6.13 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -8.08 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -1.73 |
| annual return, net of 5 bps | -0.08% |
| daily turnover | 12.1% |
| cost-model cost a year | 4.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.90% / 0.82% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.04 | 2.00 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.04 | 2.00 |
| residual Sharpe after momentum and reversal | 2.00 | 1.99 |
| Sharpe, gross, returns clipped at ±30% | 2.11 | 2.05 |
| rank IC x 100 | 0.38 | 0.40 |
| IC t-stat | 7.94 | 7.58 |
| P&L t-stat, gross, unsmoothed | 6.13 | 5.96 |
| Sharpe, gross, best-net half-life | 1.06 | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | -0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.04 | **2.00** | -0.00 | 0.02 | 0.00 |
| unsmoothed (h0) | 2.04 | 2.00 | -0.00 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.07 | 0.15 | -0.06 | -0.02 | 0.02 | 0.14 | 0.04 | -0.03 | 0.11 | -0.05 | -0.02 | -0.07 | -0.05 | 0.04 | 0.07 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.08 | 2.04 | -8.70% | 10.64% | 84.5% |
| 2 | -3.90 | 1.73 | -4.65% | 6.46% | 51.3% |
| 5 | -2.39 | 1.42 | -2.96% | 4.48% | 35.5% |
| 10 | -1.52 | 1.23 | -1.96% | 3.28% | 26.1% |
| 20 | -0.84 | 1.11 | -1.14% | 2.40% | 19.0% |
| 40 | -0.28 | 1.09 | -0.42% | 1.78% | 14.2% |
| 60 | -0.05 | 1.06 | -0.08% | 1.53% | 12.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.18 | 0.09 | 0.03 | 0.02 | 0.00 | -0.00 | -0.04 | -0.05 | -0.06 | 0.03 | 0.00 | 0.00 | -0.03 | -0.02 | 0.01 | 0.02 | -0.00 | -0.01 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.64 | 2.63 | -9.37 | 2.63 | -9.37 | 1.06 | 0.18 |
| 2013 | 0.61 | 4.05 | -9.78 | 4.05 | -9.78 | 1.11 | -0.71 |
| 2014 | 0.30 | 1.49 | -10.48 | 1.49 | -10.48 | 1.86 | 0.96 |
| 2015 | 0.29 | 0.90 | -9.26 | 0.90 | -9.26 | -0.28 | -1.66 |
| 2016 | 0.46 | 2.25 | -7.27 | 2.25 | -7.27 | 2.96 | 1.64 |
| 2017 | 0.28 | 2.84 | -9.99 | 2.84 | -9.99 | 0.07 | -1.47 |
| 2018 | 0.13 | 1.23 | -10.64 | 1.23 | -10.64 | 2.44 | 0.97 |
| 2019 | 0.36 | 2.18 | -8.99 | 2.18 | -8.99 | -0.39 | -1.58 |
| 2020 | 0.51 | 2.56 | -3.90 | 2.56 | -3.90 | 0.45 | -0.47 |
| 2021 | 0.26 | 1.24 | -7.75 | 1.24 | -7.75 | 1.58 | 0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.04

- Top 1% of name-days: 29% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 2.11 (return a year 2.17% against 2.20%).
- Against the market: long side 1.01% a year (Sharpe 1.53), short side 1.18% (Sharpe 1.89; positive = its names lagged the market); long share 46%. Raw: long 8.90%, short -6.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 1.32% | 1.89 | 0.33 |
| mid | 19% | 0.41% | 0.61 | 0.34 |
| high | 21% | 0.47% | 0.76 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.043% | 2.0% | 2004 |
| MBI@2004-01-02 | MBI | 0.032% | 1.5% | 2517 |
| ARIA@2004-01-02 |  | 0.032% | 1.5% | 1249 |
| GLNG@2004-01-02 | GLNG | 0.031% | 1.4% | 2517 |
| UNT@2004-01-02 | UNT | -0.030% | -1.4% | 1929 |
| SNTA@2007-02-06 | MDGL | 0.027% | 1.2% | 1319 |
| IMMU@2004-01-02 |  | -0.025% | -1.1% | 920 |
| QUAD@2010-07-06 | QUAD | 0.025% | 1.1% | 1972 |
| SGMS@2004-01-02 | SGMS | 0.025% | 1.1% | 2517 |
| ITCI@2014-01-31 | ITCI | -0.025% | -1.1% | 1595 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00093 | 281.1% | 0.2617% | 1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00095 | 193.5% | -0.1848% | -0.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00118 | 124.5% | 0.1471% | 0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00095 | 145.0% | 0.1372% | 0.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00100 | 130.0% | -0.1300% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00098 | 130.4% | -0.1280% | -0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00055 | 230.9% | 0.1273% | 0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00041 | 295.4% | -0.1205% | -0.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00108 | 99.8% | -0.1078% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00086 | 119.6% | 0.1026% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.64 | 0.36 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **60,314**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
