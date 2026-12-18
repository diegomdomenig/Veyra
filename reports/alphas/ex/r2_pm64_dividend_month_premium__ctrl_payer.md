# r2_pm64_dividend_month_premium__ctrl_payer

Control: regular dividend payer (1) against non-payers (0).

Family PM, catalogue idea PM64; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.22** |
| Sharpe, gross, unsmoothed | -0.22 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.03 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.23 / -0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -62% / 11% / 33% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.09 |
| IC t-stat (Newey-West, 10 lags) | -0.27 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 51% |
| event IC (scored names only), mean / t-stat | -0.0042 / -1.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.69 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.46 |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -1.05% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.08% / -0.49% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.22 | -0.07 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | -0.22 | -0.09 |
| residual Sharpe after momentum and reversal | 0.03 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | -0.23 | -0.01 |
| rank IC x 100 | -0.03 | 0.44 |
| IC t-stat | -0.27 | 2.80 |
| P&L t-stat, gross, unsmoothed | -0.69 | -0.27 |
| Sharpe, gross, best-net half-life | -0.24 | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 | -0.21 |
| best-net half-life | 5 | 60 |
| style R² | 0.75 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.22 | **0.03** | -0.30 | -0.01 | 0.36 |
| unsmoothed (h0) | -0.22 | 0.03 | -0.30 | -0.01 | 0.36 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.09 | -0.38 | -0.05 | 0.06 | -0.28 | -0.53 | 0.05 | -0.46 | 0.03 | 0.62 | 0.41 | 0.45 | 0.38 | -0.44 | 0.75 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.46 | -0.22 | -1.07% | 0.32% | 2.5% |
| 2 | -0.46 | -0.23 | -1.05% | 0.27% | 2.1% |
| 5 | -0.46 | -0.24 | -1.05% | 0.25% | 2.0% |
| 10 | -0.46 | -0.24 | -1.05% | 0.24% | 1.9% |
| 20 | -0.47 | -0.25 | -1.06% | 0.24% | 1.9% |
| 40 | -0.49 | -0.26 | -1.07% | 0.24% | 1.9% |
| 60 | -0.50 | -0.27 | -1.07% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.04 | -0.03 | -0.03 | -0.03 | -0.02 | -0.02 | -0.02 | -0.01 | -0.01 | -0.01 | -0.01 | -0.02 | -0.01 | -0.01 | -0.01 | -0.01 | -0.00 | -0.00 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | -0.18 | -0.66 | -0.18 | -0.66 | -0.24 | -0.66 |
| 2013 | 0.03 | -1.04 | -1.54 | -1.04 | -1.54 | -1.21 | -1.64 |
| 2014 | 0.06 | -0.65 | -1.10 | -0.65 | -1.10 | -0.59 | -0.99 |
| 2015 | -0.06 | -0.12 | -0.44 | -0.12 | -0.44 | -0.12 | -0.41 |
| 2016 | 1.04 | 2.96 | 2.70 | 2.96 | 2.70 | 2.94 | 2.70 |
| 2017 | -0.29 | -0.85 | -1.17 | -0.85 | -1.17 | -0.85 | -1.13 |
| 2018 | -0.41 | -1.11 | -1.42 | -1.11 | -1.42 | -1.17 | -1.44 |
| 2019 | 0.00 | 0.04 | -0.22 | 0.04 | -0.22 | -0.00 | -0.24 |
| 2020 | -1.13 | -1.65 | -1.80 | -1.65 | -1.80 | -1.69 | -1.82 |
| 2021 | 0.37 | 0.81 | 0.60 | 0.81 | 0.60 | 0.85 | 0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.22

- Top 1% of name-days: -62% of the gross P&L (11% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe -0.23 (return a year -0.52% against -0.51%).
- Against the market: long side -0.07% a year (Sharpe -0.04), short side -0.47% (Sharpe -0.47; positive = its names lagged the market); long share 12%. Raw: long 7.81%, short -8.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -71% | 0.36% | 0.38 | 0.33 |
| mid | 79% | -0.40% | -0.41 | 0.34 |
| high | 92% | -0.47% | -0.47 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.052% | 10.2% | 2517 |
| SCST@2004-01-02 | SAIA | -0.042% | 8.3% | 2517 |
| SIVB@2004-01-02 | SIVB | -0.041% | 8.1% | 2517 |
| NFLX@2004-01-02 | NFLX | -0.036% | 7.1% | 2517 |
| NVDA@2004-01-02 | NVDA | 0.035% | -7.0% | 2517 |
| DDS@2004-01-02 | DDS | 0.033% | -6.5% | 2517 |
| WLT@2004-01-02 | WLT | -0.031% | 6.2% | 670 |
| TDG@2006-03-15 | TDG | -0.031% | 6.1% | 2517 |
| ENSG@2007-11-09 | ENSG | 0.030% | -6.0% | 2517 |
| AMZN@2004-01-02 | AMZN | -0.030% | 6.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00125 | 92.6% | -0.1155% | 2.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00079 | 124.5% | 0.0986% | -1.9% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00118 | 83.0% | 0.0976% | -1.9% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.00146 | 62.4% | 0.0912% | -1.8% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00104 | 81.4% | 0.0845% | -1.7% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.00095 | 81.1% | 0.0769% | -1.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00038 | 199.7% | 0.0761% | -1.5% |  |
| 2021-06-02 | PETS@2004-01-23 | PETS | 0.00129 | 58.4% | 0.0756% | -1.5% |  |
| 2020-09-24 | OMI@2004-01-02 | OMI | 0.00156 | 47.3% | 0.0739% | -1.5% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.00123 | -59.5% | -0.0731% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | -0.02 | -0.30 |

## Trials

Trials in this window, every evaluation counted: **58,074**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
