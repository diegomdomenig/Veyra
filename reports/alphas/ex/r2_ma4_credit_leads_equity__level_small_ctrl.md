# r2_ma4_credit_leads_equity__level_small_ctrl

Credit leads equity: stocks' within-industry exposure to the market-purged credit return (HYG - IEF) times the credit shock: control: Bw(CRD) alone in half S (the less liquid half).

Family MA, catalogue idea MA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.36** |
| Sharpe, gross, unsmoothed | -0.38 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.27 / -0.28 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | -0.39 / -0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 20% / 13% / 32% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.63 |
| IC t-stat (Newey-West, 10 lags) | -2.04 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0026 / -2.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.18 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.66 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.66 |
| Sharpe, net, traded one session later | -0.66 |
| Sharpe, net of the cost model ($100M) | -1.05 |
| annual return, net of 5 bps | -1.29% |
| daily turnover | 2.5% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.51% / -1.23% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.36 | 0.03 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.38 | 0.03 |
| residual Sharpe after momentum and reversal | -0.27 | -0.04 |
| Sharpe, gross, returns clipped at ±30% | -0.39 | -0.00 |
| rank IC x 100 | -0.14 | -0.19 |
| IC t-stat | -2.04 | -2.22 |
| P&L t-stat, gross, unsmoothed | -1.18 | 0.09 |
| Sharpe, gross, best-net half-life | -0.37 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.66 | -0.17 |
| best-net half-life | 10 | 10 |
| style R² | 0.33 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.36 | **-0.27** | -0.19 | 0.03 | 0.20 |
| unsmoothed (h0) | -0.38 | -0.28 | -0.20 | 0.02 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.23 | -0.12 | 0.09 | -0.10 | 0.09 | -0.40 | -0.09 | -0.36 | -0.01 | 0.23 | 0.33 | 0.25 | 0.30 | -0.21 | 0.33 | -0.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.75 | -0.38 | -1.51% | 0.50% | 4.0% |
| 2 | -0.69 | -0.37 | -1.37% | 0.39% | 3.1% |
| 5 | -0.66 | -0.36 | -1.30% | 0.35% | 2.8% |
| 10 | -0.66 | -0.37 | -1.29% | 0.32% | 2.5% |
| 20 | -0.69 | -0.42 | -1.35% | 0.29% | 2.3% |
| 40 | -0.75 | -0.48 | -1.44% | 0.27% | 2.1% |
| 60 | -0.77 | -0.50 | -1.46% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.14 | -0.13 | -0.12 | -0.12 | -0.13 | -0.12 | -0.12 | -0.11 | -0.11 | -0.11 | -0.11 | -0.11 | -0.11 | -0.12 | -0.12 | -0.12 | -0.13 | -0.12 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | 1.27 | 0.83 | 1.20 | 0.63 | 1.23 | 0.82 |
| 2013 | -0.01 | 0.18 | -0.33 | 0.28 | -0.37 | 0.13 | -0.35 |
| 2014 | -0.02 | -0.36 | -0.78 | -0.35 | -0.87 | -0.28 | -0.68 |
| 2015 | -0.80 | -2.16 | -2.40 | -2.14 | -2.45 | -2.20 | -2.43 |
| 2016 | 0.11 | 0.83 | 0.61 | 0.61 | 0.32 | 0.88 | 0.66 |
| 2017 | -0.05 | -0.88 | -1.25 | -1.02 | -1.50 | -0.87 | -1.23 |
| 2018 | -0.01 | -0.33 | -0.69 | -0.47 | -0.93 | -0.36 | -0.71 |
| 2019 | -0.23 | -0.52 | -0.85 | -0.53 | -0.93 | -0.50 | -0.82 |
| 2020 | -0.15 | -0.37 | -0.62 | -0.05 | -0.35 | -0.45 | -0.70 |
| 2021 | -0.04 | -0.64 | -0.96 | -0.81 | -1.20 | -0.62 | -0.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.36

- Top 1% of name-days: 20% of the gross P&L (13% of the absolute contributions); top 10 names: 32%.
- Returns clipped at ±30%: gross Sharpe -0.39 (return a year -0.75% against -0.71%).
- Against the market: long side 0.53% a year (Sharpe 0.22), short side -1.23% (Sharpe -0.55; positive = its names lagged the market); long share -76%. Raw: long 8.40%, short -9.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | -0.45% | -0.31 | 0.65 |
| mid | 37% | -0.26% | -0.22 | 0.35 |
| high | 0% | -0.00% | -0.02 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RRR@2016-04-27 | RRR | -0.066% | 9.4% | 858 |
| GES@2004-01-02 | GES | -0.057% | 8.1% | 2036 |
| CTRN@2005-05-18 | CTRN | 0.055% | -7.8% | 2517 |
| FCBP@2004-01-02 | PACW | 0.055% | -7.7% | 2167 |
| XENT@2014-07-24 | XENT | -0.055% | 7.7% | 1299 |
| ABG@2004-01-02 | ABG | -0.053% | 7.5% | 2517 |
| PTCT@2013-06-20 | PTCT | -0.053% | 7.4% | 1498 |
| POL@2004-01-02 | AVNT | -0.052% | 7.3% | 2517 |
| OFG@2004-01-02 | OFG | 0.051% | -7.3% | 2517 |
| BWS@2004-01-02 | CAL | -0.051% | 7.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00390 | 88.3% | -0.3442% | 4.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00167 | 171.6% | 0.2865% | -4.1% |  |
| 2016-11-02 | CEMP@2012-02-03 | CEMP | -0.00395 | -60.9% | 0.2403% | -3.4% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00232 | 91.1% | -0.2112% | 3.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00168 | 120.1% | 0.2023% | -2.9% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00233 | 84.2% | 0.1958% | -2.8% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00245 | 74.1% | -0.1818% | 2.6% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | -0.00287 | -62.8% | 0.1805% | -2.6% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00211 | 83.9% | -0.1768% | 2.5% |  |
| 2016-10-17 | PTCT@2013-06-20 | PTCT | -0.00426 | -39.9% | 0.1700% | -2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.38

- Top 1% of name-days: 10% of the gross P&L (11% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe -0.40 (return a year -0.79% against -0.76%).
- Against the market: long side 0.59% a year (Sharpe 0.24), short side -1.33% (Sharpe -0.60; positive = its names lagged the market); long share -79%. Raw: long 8.46%, short -9.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | -0.45% | -0.31 | 0.65 |
| mid | 40% | -0.30% | -0.26 | 0.35 |
| high | 0% | -0.00% | -0.33 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | -0.066% | 8.7% | 1066 |
| RRR@2016-04-27 | RRR | -0.062% | 8.3% | 828 |
| XENT@2014-07-24 | XENT | -0.062% | 8.2% | 1299 |
| ABG@2004-01-02 | ABG | -0.059% | 7.8% | 2253 |
| BWS@2004-01-02 | CAL | -0.055% | 7.3% | 2517 |
| FCBP@2004-01-02 | PACW | 0.054% | -7.2% | 1126 |
| GES@2004-01-02 | GES | -0.054% | 7.1% | 1742 |
| CTRN@2005-05-18 | CTRN | 0.053% | -7.1% | 2517 |
| OFG@2004-01-02 | OFG | 0.052% | -6.9% | 2517 |
| POL@2004-01-02 | AVNT | -0.052% | 6.9% | 2382 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00376 | 88.3% | -0.3317% | 4.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00166 | 171.6% | 0.2841% | -3.8% |  |
| 2016-11-02 | CEMP@2012-02-03 | CEMP | -0.00384 | -60.9% | 0.2339% | -3.1% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00230 | 91.1% | -0.2100% | 2.8% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00244 | 84.2% | 0.2053% | -2.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00169 | 120.1% | 0.2035% | -2.7% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00262 | 74.1% | -0.1939% | 2.6% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00312 | -61.3% | 0.1910% | -2.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00106 | 172.2% | -0.1833% | 2.4% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | -0.00274 | -62.8% | 0.1723% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | -0.22 | -2.36 |

## Trials

Trials in this window, every evaluation counted: **15,766**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
