# r2_fq46_intangible_adj_bp__xbp_vs

__xbp sized by inverse volatility.

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.03 / 1.03 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.89 / 0.89 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 11% / 19% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.08 |
| IC t-stat (Newey-West, 10 lags) | -0.23 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.83 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.34 |
| Sharpe, net, traded one session later | 0.44 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 0.61% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.08% / 0.14% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.64.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.58 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.96 | 0.58 |
| residual Sharpe after momentum and reversal | 1.03 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.48 |
| rank IC x 100 | -0.02 | -0.27 |
| IC t-stat | -0.23 | -2.41 |
| P&L t-stat, gross, unsmoothed | 2.83 | 1.78 |
| Sharpe, gross, best-net half-life | 0.93 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 | 0.26 |
| best-net half-life | 2 | 2 |
| style R² | 0.25 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.96 | **1.03** | 0.03 | -0.04 | 0.03 |
| unsmoothed (h0) | 0.96 | 1.03 | 0.03 | -0.04 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.03 | 0.26 | -0.02 | 0.06 | 0.08 | 0.08 | 0.15 | 0.09 | -0.09 | -0.12 | -0.13 | -0.29 | -0.36 | 0.12 | 0.25 | 1.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.34 | 0.96 | 0.45% | 0.56% | 4.4% |
| 2 | 0.47 | 0.93 | 0.61% | 0.35% | 2.8% |
| 5 | 0.47 | 0.91 | 0.61% | 0.32% | 2.5% |
| 10 | 0.46 | 0.89 | 0.59% | 0.30% | 2.4% |
| 20 | 0.45 | 0.87 | 0.57% | 0.30% | 2.3% |
| 40 | 0.45 | 0.88 | 0.57% | 0.29% | 2.3% |
| 60 | 0.46 | 0.89 | 0.57% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.02 | -0.02 | -0.03 | -0.03 | -0.03 | -0.03 | -0.04 | -0.04 | -0.04 | -0.04 | -0.04 | -0.04 | -0.05 | -0.05 | -0.05 | -0.05 | -0.05 | -0.05 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | -0.30 | -1.20 | -0.30 | -1.20 | -0.29 | -0.94 |
| 2013 | -0.25 | 0.64 | -0.30 | 0.64 | -0.30 | 0.67 | -0.01 |
| 2014 | 0.06 | 1.01 | 0.16 | 1.01 | 0.16 | 1.05 | 0.42 |
| 2015 | -0.30 | -0.05 | -0.90 | -0.05 | -0.90 | -0.20 | -0.82 |
| 2016 | 0.08 | 0.92 | 0.24 | 0.92 | 0.24 | 0.91 | 0.39 |
| 2017 | -0.07 | 1.05 | 0.32 | 1.05 | 0.32 | 1.07 | 0.52 |
| 2018 | 0.52 | 2.62 | 1.95 | 2.62 | 1.95 | 2.56 | 2.05 |
| 2019 | -0.53 | -0.99 | -1.68 | -0.99 | -1.68 | -1.02 | -1.56 |
| 2020 | 0.16 | 1.69 | 1.31 | 1.69 | 1.31 | 1.62 | 1.33 |
| 2021 | 0.39 | 1.97 | 1.43 | 1.97 | 1.43 | 1.99 | 1.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.96

- Top 1% of name-days: 61% of the gross P&L (11% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 1.14% against 1.26%).
- Against the market: long side 1.08% a year (Sharpe 0.91), short side 0.17% (Sharpe 0.12; positive = its names lagged the market); long share 86%. Raw: long 8.97%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | 0.91% | 1.14 | 0.31 |
| mid | -2% | -0.02% | -0.03 | 0.33 |
| high | 29% | 0.37% | 0.62 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | 0.047% | 3.8% | 2517 |
| MSFT@2004-01-02 | MSFT | 0.045% | 3.6% | 2517 |
| RRR@2004-01-02 | CHE | 0.043% | 3.4% | 2517 |
| NDAQ@2005-02-10 | NDAQ | -0.042% | -3.3% | 2517 |
| DE@2004-01-02 | DE | 0.038% | 3.1% | 2517 |
| WWE@2004-01-02 | WWE | 0.036% | 2.9% | 2517 |
| EXPO@2004-01-02 | EXPO | 0.036% | 2.8% | 2517 |
| PAYX@2004-01-02 | PAYX | 0.034% | 2.7% | 2517 |
| GRMN@2004-01-02 | GRMN | 0.034% | 2.7% | 2517 |
| STC@2004-01-02 | STC | -0.033% | -2.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00103 | 171.6% | 0.1759% | 1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00065 | 230.9% | 0.1493% | 1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00058 | 193.5% | 0.1115% | 0.9% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00118 | 92.6% | 0.1089% | 0.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00084 | 130.0% | 0.1087% | 0.9% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00099 | -87.3% | 0.0861% | 0.7% | yes |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | 0.00099 | 80.4% | 0.0800% | 0.6% |  |
| 2020-03-19 | EBIX@2004-01-02 | EBIX | -0.00136 | 58.6% | -0.0798% | -0.6% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | -0.00116 | 66.0% | -0.0763% | -0.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00065 | 114.4% | -0.0744% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | 0.05 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **50,038**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
