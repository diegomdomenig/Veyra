# r2_ma4_credit_leads_equity__level_hyp_ctrl

Credit leads equity: stocks' within-industry exposure to the market-purged credit return (HYG - IEF) times the credit shock: control: the exposure to HYG purged of SPY and TLT alone, no shock.

Family MA, catalogue idea MA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.34** |
| Sharpe, gross, unsmoothed | -0.34 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.36 / -0.36 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.35 / -0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -8% / 11% / 36% |
| rank IC (1 session ahead), mean | -0.0025 |
| IC information ratio, annualised | -0.84 |
| IC t-stat (Newey-West, 10 lags) | -2.87 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0025 / -2.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.09 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.66 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.69 |
| Sharpe, net, traded one session later | -0.68 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -1.10% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / -0.96% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.34 | 0.09 |
| best-gross half-life | 0 | 10 |
| Sharpe, gross, unsmoothed | -0.34 | 0.08 |
| residual Sharpe after momentum and reversal | -0.36 | -0.03 |
| Sharpe, gross, returns clipped at ±30% | -0.35 | 0.07 |
| rank IC x 100 | -0.25 | -0.26 |
| IC t-stat | -2.87 | -2.03 |
| P&L t-stat, gross, unsmoothed | -1.09 | 0.25 |
| Sharpe, gross, best-net half-life | -0.35 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.66 | -0.10 |
| best-net half-life | 10 | 10 |
| style R² | 0.28 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.34 | **-0.36** | -0.11 | 0.07 | 0.11 |
| unsmoothed (h0) | -0.34 | -0.36 | -0.11 | 0.07 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.13 | 0.04 | 0.10 | -0.16 | 0.23 | -0.28 | -0.20 | -0.25 | -0.01 | 0.10 | 0.24 | 0.10 | 0.27 | -0.08 | 0.28 | -0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.69 | -0.34 | -1.16% | 0.35% | 2.8% |
| 2 | -0.67 | -0.34 | -1.12% | 0.31% | 2.4% |
| 5 | -0.66 | -0.34 | -1.10% | 0.29% | 2.3% |
| 10 | -0.66 | -0.35 | -1.10% | 0.27% | 2.1% |
| 20 | -0.68 | -0.38 | -1.12% | 0.25% | 2.0% |
| 40 | -0.72 | -0.42 | -1.18% | 0.24% | 1.9% |
| 60 | -0.76 | -0.45 | -1.22% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.25 | -0.25 | -0.25 | -0.24 | -0.25 | -0.25 | -0.24 | -0.25 | -0.24 | -0.23 | -0.24 | -0.24 | -0.24 | -0.24 | -0.25 | -0.26 | -0.25 | -0.26 | -0.26 | -0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.28 | 0.10 | -0.41 | 0.10 | -0.41 | 0.23 | -0.22 |
| 2013 | -0.31 | 0.12 | -0.47 | 0.12 | -0.47 | -0.04 | -0.56 |
| 2014 | 0.11 | 0.28 | -0.31 | 0.28 | -0.31 | 0.08 | -0.42 |
| 2015 | -1.07 | -1.56 | -1.82 | -1.56 | -1.82 | -1.55 | -1.77 |
| 2016 | 0.09 | 0.71 | 0.46 | 0.71 | 0.46 | 0.64 | 0.43 |
| 2017 | -0.13 | -1.31 | -1.71 | -1.31 | -1.71 | -1.30 | -1.64 |
| 2018 | -0.20 | 0.38 | -0.11 | 0.38 | -0.11 | 0.23 | -0.19 |
| 2019 | -0.45 | -1.07 | -1.63 | -1.07 | -1.63 | -0.88 | -1.36 |
| 2020 | -0.21 | -0.21 | -0.53 | -0.21 | -0.53 | -0.20 | -0.50 |
| 2021 | -0.09 | -0.77 | -1.10 | -0.77 | -1.10 | -0.72 | -1.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.34

- Top 1% of name-days: -8% of the gross P&L (11% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe -0.35 (return a year -0.59% against -0.56%).
- Against the market: long side 0.44% a year (Sharpe 0.38), short side -0.99% (Sharpe -0.81; positive = its names lagged the market); long share -79%. Raw: long 8.30%, short -8.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | -0.33% | -0.36 | 0.31 |
| mid | 37% | -0.21% | -0.24 | 0.33 |
| high | 5% | -0.03% | -0.03 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BYD@2004-01-02 | BYD | -0.036% | 6.4% | 2517 |
| LE@2014-04-07 | LE | -0.036% | 6.4% | 1383 |
| CLR@2007-05-15 | CLR | -0.035% | 6.2% | 2517 |
| GES@2004-01-02 | GES | -0.033% | 5.8% | 2517 |
| PTCT@2013-06-20 | PTCT | -0.032% | 5.6% | 1509 |
| ASGN@2004-01-02 | ASGN | -0.031% | 5.5% | 2412 |
| NTLA@2016-05-06 | NTLA | -0.031% | 5.5% | 732 |
| ETSY@2015-04-16 | ETSY | 0.030% | -5.3% | 1131 |
| LORL@2005-12-08 | LORL | 0.029% | -5.2% | 2390 |
| RRR@2016-04-27 | RRR | -0.028% | 5.0% | 858 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00097 | 171.6% | 0.1668% | -3.0% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00178 | 88.3% | -0.1576% | 2.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00096 | 146.0% | -0.1401% | 2.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00078 | 172.2% | -0.1350% | 2.4% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00157 | -84.5% | 0.1323% | -2.3% | yes |
| 2016-11-02 | CEMP@2012-02-03 | CEMP | -0.00179 | -60.9% | 0.1088% | -1.9% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00124 | -86.4% | 0.1067% | -1.9% | yes |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00081 | 114.4% | -0.0926% | 1.6% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00093 | 91.1% | -0.0848% | 1.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00070 | 120.1% | 0.0841% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.25 | -0.41 |

## Trials

Trials in this window, every evaluation counted: **14,926**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
