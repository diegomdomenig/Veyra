# r2_ma4_credit_leads_equity__level_baa_ctrl

Credit leads equity: stocks' within-industry exposure to the market-purged credit return (HYG - IEF) times the credit shock: control: the exposure to the purged Baa spread change alone.

Family MA, catalogue idea MA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.50** |
| Sharpe, gross, unsmoothed | -0.50 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.51 / -0.51 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.53 / -0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -3% / 11% / 25% |
| rank IC (1 session ahead), mean | -0.0030 |
| IC information ratio, annualised | -1.00 |
| IC t-stat (Newey-West, 10 lags) | -3.04 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0030 / -3.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.57 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.88 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.88 |
| Sharpe, net, traded one session later | -0.94 |
| Sharpe, net of the cost model ($100M) | -1.20 |
| annual return, net of 5 bps | -1.40% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.24% / -1.03% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 83% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.50 | 0.10 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.50 | 0.10 |
| residual Sharpe after momentum and reversal | -0.51 | 0.01 |
| Sharpe, gross, returns clipped at ±30% | -0.53 | 0.09 |
| rank IC x 100 | -0.30 | -0.21 |
| IC t-stat | -3.04 | -1.66 |
| P&L t-stat, gross, unsmoothed | -1.57 | 0.30 |
| Sharpe, gross, best-net half-life | -0.50 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.88 | -0.14 |
| best-net half-life | 0 | 0 |
| style R² | 0.34 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.50 | **-0.51** | -0.18 | 0.07 | 0.27 |
| unsmoothed (h0) | -0.50 | -0.51 | -0.18 | 0.07 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.22 | -0.14 | 0.04 | -0.09 | 0.08 | -0.44 | -0.16 | -0.25 | -0.06 | 0.26 | 0.32 | 0.27 | 0.33 | -0.15 | 0.34 | -1.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.88 | -0.50 | -1.40% | 0.35% | 2.8% |
| 2 | -0.90 | -0.55 | -1.43% | 0.31% | 2.4% |
| 5 | -0.91 | -0.58 | -1.46% | 0.28% | 2.3% |
| 10 | -0.92 | -0.60 | -1.49% | 0.27% | 2.1% |
| 20 | -0.96 | -0.65 | -1.56% | 0.25% | 2.0% |
| 40 | -1.00 | -0.71 | -1.66% | 0.24% | 1.9% |
| 60 | -1.02 | -0.73 | -1.70% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.30 | -0.30 | -0.31 | -0.30 | -0.31 | -0.31 | -0.31 | -0.31 | -0.30 | -0.30 | -0.29 | -0.30 | -0.30 | -0.30 | -0.29 | -0.30 | -0.30 | -0.30 | -0.31 | -0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | 0.16 | -0.42 | 0.16 | -0.42 | 0.16 | -0.42 |
| 2013 | 0.01 | -0.10 | -0.79 | -0.10 | -0.79 | -0.10 | -0.79 |
| 2014 | -0.57 | -2.06 | -2.63 | -2.06 | -2.63 | -2.06 | -2.63 |
| 2015 | -1.07 | -1.93 | -2.27 | -1.93 | -2.27 | -1.93 | -2.27 |
| 2016 | 0.36 | 1.14 | 0.74 | 1.14 | 0.74 | 1.14 | 0.74 |
| 2017 | 0.18 | 0.59 | 0.02 | 0.59 | 0.02 | 0.59 | 0.02 |
| 2018 | -0.49 | -1.01 | -1.40 | -1.01 | -1.40 | -1.01 | -1.40 |
| 2019 | -0.19 | 0.37 | 0.09 | 0.37 | 0.09 | 0.37 | 0.09 |
| 2020 | -0.79 | -0.96 | -1.25 | -0.96 | -1.25 | -0.96 | -1.25 |
| 2021 | -0.20 | -0.94 | -1.31 | -0.94 | -1.31 | -0.94 | -1.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.50

- Top 1% of name-days: -3% of the gross P&L (11% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe -0.53 (return a year -0.84% against -0.80%).
- Against the market: long side 0.24% a year (Sharpe 0.19), short side -1.03% (Sharpe -0.89; positive = its names lagged the market); long share -31%. Raw: long 8.10%, short -8.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | -0.32% | -0.43 | 0.31 |
| mid | 81% | -0.65% | -0.85 | 0.32 |
| high | -22% | 0.17% | 0.17 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DXCM@2005-04-14 | DXCM | -0.040% | 5.0% | 2307 |
| BYD@2004-01-02 | BYD | -0.039% | 4.8% | 2517 |
| SM@2004-01-02 | SM | 0.038% | -4.8% | 2307 |
| BLUE@2013-06-19 | BLUE | -0.035% | 4.4% | 1530 |
| TWP@2004-01-02 | TREX | -0.032% | 4.0% | 2517 |
| DAN@2008-02-01 | DAN | -0.031% | 3.9% | 2517 |
| RRR@2016-04-27 | RRR | -0.030% | 3.8% | 837 |
| EXAS@2004-01-02 | EXAS | -0.030% | 3.8% | 2454 |
| PENN@2004-01-02 | PENN | -0.030% | 3.7% | 2517 |
| WLL@2004-01-02 | WLL | 0.029% | -3.7% | 2077 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00115 | 171.6% | 0.1981% | -2.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00055 | 230.9% | 0.1259% | -1.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00072 | 170.8% | 0.1235% | -1.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00058 | 172.2% | -0.0999% | 1.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00087 | 112.2% | -0.0976% | 1.2% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00108 | 84.4% | 0.0913% | -1.1% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00091 | -89.9% | -0.0814% | 1.0% | yes |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00087 | 92.6% | 0.0810% | -1.0% |  |
| 2020-03-19 | IMAX@2004-01-02 | IMAX | 0.00133 | 59.3% | 0.0792% | -1.0% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00123 | -64.1% | 0.0786% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | -0.35 | -0.38 |

## Trials

Trials in this window, every evaluation counted: **15,514**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
