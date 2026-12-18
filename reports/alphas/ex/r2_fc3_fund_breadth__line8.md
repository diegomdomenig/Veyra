# r2_fc3_fund_breadth__line8

Diagnostic: signal 8 alone as a magnitude (G4(revenue) - G4(receivables)), state from t_Q.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.42 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.42 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -13% / 12% / 28% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 1.20 |
| IC t-stat (Newey-West, 10 lags) | 3.81 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 3.87 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.52 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.49 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.42% / 0.09% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 55% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.46 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.49 | 0.46 |
| residual Sharpe after momentum and reversal | 0.42 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.41 |
| rank IC x 100 | 0.24 | 0.27 |
| IC t-stat | 3.81 | 3.95 |
| P&L t-stat, gross, unsmoothed | 1.52 | 1.45 |
| Sharpe, gross, best-net half-life | 0.35 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | 0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.49 | **0.42** | 0.06 | 0.00 | 0.03 |
| unsmoothed (h0) | 0.49 | 0.42 | 0.06 | 0.00 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.06 | -0.05 | -0.00 | -0.02 | -0.02 | 0.17 | 0.01 | -0.05 | 0.07 | -0.02 | -0.03 | 0.03 | 0.02 | 0.10 | 0.07 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.05 | 0.49 | -0.07% | 0.53% | 4.2% |
| 2 | -0.17 | 0.31 | -0.24% | 0.45% | 3.6% |
| 5 | -0.22 | 0.23 | -0.33% | 0.42% | 3.3% |
| 10 | -0.20 | 0.23 | -0.30% | 0.40% | 3.1% |
| 20 | -0.17 | 0.25 | -0.25% | 0.37% | 3.0% |
| 40 | -0.12 | 0.28 | -0.17% | 0.34% | 2.7% |
| 60 | -0.04 | 0.35 | -0.05% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.21 | 0.18 | 0.18 | 0.17 | 0.16 | 0.16 | 0.16 | 0.16 | 0.15 | 0.14 | 0.13 | 0.13 | 0.14 | 0.12 | 0.10 | 0.11 | 0.10 | 0.10 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.58 | 2.57 | 1.92 | 2.57 | 1.92 | 1.47 | 1.04 |
| 2013 | 0.59 | 1.76 | 1.17 | 1.76 | 1.17 | 1.84 | 1.41 |
| 2014 | 0.23 | 1.82 | 1.27 | 1.82 | 1.27 | 1.76 | 1.34 |
| 2015 | 0.00 | -2.20 | -2.72 | -2.20 | -2.72 | -0.44 | -0.81 |
| 2016 | 0.36 | 0.29 | -0.21 | 0.29 | -0.21 | -0.61 | -0.98 |
| 2017 | 0.54 | 2.00 | 1.50 | 2.00 | 1.50 | 0.61 | 0.28 |
| 2018 | 0.29 | -0.44 | -1.01 | -0.44 | -1.01 | -0.98 | -1.40 |
| 2019 | -0.12 | 0.41 | -0.14 | 0.41 | -0.14 | -0.74 | -1.14 |
| 2020 | -0.11 | -1.50 | -1.96 | -1.50 | -1.96 | -0.59 | -0.94 |
| 2021 | 0.07 | 1.09 | 0.58 | 1.09 | 0.58 | 1.87 | 1.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.49

- Top 1% of name-days: -13% of the gross P&L (12% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.59% against 0.71%).
- Against the market: long side 0.73% a year (Sharpe 0.44), short side -0.03% (Sharpe -0.02; positive = its names lagged the market); long share 105%. Raw: long 8.60%, short -7.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.06% | 0.06 | 0.34 |
| mid | 61% | 0.43% | 0.47 | 0.33 |
| high | 30% | 0.22% | 0.28 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WLL@2004-01-02 | WLL | 0.069% | 9.7% | 1985 |
| LPSN@2004-01-02 | LPSN | -0.060% | -8.4% | 2404 |
| NTLA@2016-05-06 | NTLA | 0.052% | 7.4% | 860 |
| TLRY@2018-07-19 | TLRY | 0.049% | 6.9% | 521 |
| ITMN@2004-01-02 |  | -0.048% | -6.8% | 568 |
| NKTR@2004-01-02 | NKTR | 0.048% | 6.7% | 2476 |
| EDMC@2009-10-02 | EDMC | 0.046% | 6.5% | 147 |
| Z@2011-07-20 | Z | 0.046% | 6.5% | 2172 |
| ESI@2004-01-02 | ESI | 0.044% | 6.3% | 691 |
| REGN@2004-01-02 | REGN | -0.043% | -6.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00185 | 230.9% | 0.4266% | 6.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00203 | 172.2% | 0.3497% | 4.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00182 | 151.2% | 0.2747% | 3.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00163 | 168.1% | -0.2745% | -3.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00148 | 170.8% | -0.2524% | -3.6% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00232 | 87.0% | 0.2017% | 2.8% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00231 | 86.9% | 0.2002% | 2.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00207 | -92.8% | 0.1918% | 2.7% | yes |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00211 | -81.4% | -0.1714% | -2.4% | yes |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00179 | 95.1% | -0.1703% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.31 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **59,264**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
