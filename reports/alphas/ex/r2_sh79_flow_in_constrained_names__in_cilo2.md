# r2_sh79_flow_in_constrained_names__in_cilo2

SH79: abnormal short flow says more where shorting is costly; raw = -M_w(a) * (xr(CI) + 1), a = Z_63(q*) the abnormal FINRA short ratio (SH12; files through t-1), CI = SH77's constraint index known at t (weight 0.5 in the least to 1.5 in the most constrained stock); w = 10 unless stated; -M_10(a) inside CI's bottom two thirds only (gated): the easy-to-short subset, broader.

Family SH, catalogue idea SH79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.62 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.93 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 11% / -10% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.05 |
| IC t-stat (Newey-West, 10 lags) | 0.16 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.51 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.51 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.90 |
| annual return, net of 5 bps | -0.23% |
| daily turnover | 5.8% |
| cost-model cost a year | 1.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.01% / -0.26% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.63 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.80 | 0.63 |
| residual Sharpe after momentum and reversal | 0.62 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.75 |
| rank IC x 100 | 0.01 | 0.01 |
| IC t-stat | 0.16 | 0.22 |
| P&L t-stat, gross, unsmoothed | 2.51 | 1.96 |
| Sharpe, gross, best-net half-life | 0.60 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.80 | **0.62** | 0.02 | 0.05 | 0.05 |
| unsmoothed (h0) | 0.80 | 0.62 | 0.02 | 0.05 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.17 | -0.08 | -0.04 | 0.06 | -0.10 | 0.01 | -0.13 | -0.07 | 0.11 | 0.01 | -0.01 | 0.04 | -0.03 | -0.03 | 0.09 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.51 | 0.80 | -2.56% | 3.12% | 24.8% |
| 2 | -1.49 | 0.71 | -1.48% | 1.94% | 15.4% |
| 5 | -1.01 | 0.73 | -1.01% | 1.49% | 11.8% |
| 10 | -0.70 | 0.72 | -0.71% | 1.20% | 9.5% |
| 20 | -0.47 | 0.68 | -0.50% | 0.97% | 7.7% |
| 40 | -0.29 | 0.63 | -0.33% | 0.80% | 6.4% |
| 60 | -0.19 | 0.60 | -0.23% | 0.73% | 5.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.01 | -0.02 | -0.00 | -0.01 | 0.03 | 0.06 | 0.05 | 0.04 | 0.06 | 0.06 | 0.04 | 0.06 | 0.06 | 0.05 | 0.03 | 0.04 | 0.02 | 0.03 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | -0.10 | -3.95 | -0.10 | -3.95 | 0.98 | -0.04 |
| 2013 | 0.21 | 0.81 | -3.48 | 0.81 | -3.48 | -0.02 | -1.27 |
| 2014 | 0.38 | 2.65 | -1.21 | 2.65 | -1.21 | -0.18 | -0.66 |
| 2015 | 0.11 | 1.28 | -2.29 | 1.28 | -2.29 | 1.07 | 0.11 |
| 2016 | -0.15 | 1.20 | -2.41 | 1.20 | -2.41 | 0.80 | -0.16 |
| 2017 | 0.09 | 2.15 | -1.76 | 2.15 | -1.76 | 0.92 | -0.07 |
| 2018 | -0.26 | 0.26 | -3.27 | 0.26 | -3.27 | 0.75 | -0.10 |
| 2019 | -0.12 | -0.52 | -3.77 | -0.52 | -3.77 | 1.57 | 0.70 |
| 2020 | -0.02 | 0.44 | -1.68 | 0.44 | -1.68 | -0.12 | -0.72 |
| 2021 | -0.05 | 0.52 | -2.36 | 0.52 | -2.36 | 1.54 | 0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.80

- Top 1% of name-days: 36% of the gross P&L (11% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 0.93% against 0.81%).
- Against the market: long side 1.09% a year (Sharpe 0.76), short side -0.28% (Sharpe -0.20; positive = its names lagged the market); long share 134%. Raw: long 8.96%, short -8.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.31% | 0.41 | 0.34 |
| mid | 9% | 0.08% | 0.12 | 0.30 |
| high | 53% | 0.43% | 0.74 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.038% | -4.6% | 10 |
| CHGO@2004-01-02 | BJRI | -0.035% | -4.3% | 1298 |
| MGNX@2013-10-10 | MGNX | -0.035% | -4.3% | 1122 |
| ENSG@2007-11-09 | ENSG | 0.034% | 4.2% | 2493 |
| FLR@2004-01-02 | FLR | -0.033% | -4.0% | 2164 |
| LXU@2004-01-02 | LXU | -0.033% | -4.0% | 989 |
| BABY@2004-01-02 | NTUS | 0.028% | 3.5% | 2242 |
| EVR@2006-08-11 | EVR | 0.028% | 3.5% | 2059 |
| NFX@2004-01-02 |  | 0.027% | 3.4% | 1360 |
| SC@2014-01-23 | SC | -0.027% | -3.3% | 1656 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00160 | 230.9% | -0.3694% | -4.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00123 | 281.1% | -0.3454% | -4.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00189 | 146.0% | -0.2766% | -3.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00167 | 112.2% | -0.1869% | -2.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00155 | 119.6% | -0.1853% | -2.3% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00166 | 101.1% | 0.1682% | 2.1% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00173 | 76.2% | -0.1315% | -1.6% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00156 | 84.2% | -0.1312% | -1.6% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00131 | -89.9% | -0.1177% | -1.4% | yes |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00125 | 92.6% | -0.1155% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.06 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **82,182**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
