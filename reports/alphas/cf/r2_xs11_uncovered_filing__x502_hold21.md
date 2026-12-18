# r2_xs11_uncovered_filing__x502_hold21

As __x502 (hard items other than a bare 5.02), held flat 21 sessions.

Family XS, catalogue idea XS11; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.01** |
| Sharpe, gross, unsmoothed | -0.01 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.00 / 0.00 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.43 / 0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 7487% / 12% / 9828% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.98 |
| IC t-stat (Newey-West, 10 lags) | 1.52 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 0.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.01 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.54 |
| Sharpe, net, traded one session later | -0.66 |
| Sharpe, net of the cost model ($100M) | -3.23 |
| annual return, net of 5 bps | -3.45% |
| daily turnover | 25.0% |
| cost-model cost a year | 20.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -2.25% / 2.39% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.01 | 0.03 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.01 | 0.03 |
| residual Sharpe after momentum and reversal | 0.00 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.34 |
| rank IC x 100 | 0.13 | 0.10 |
| IC t-stat | 1.52 | 1.07 |
| P&L t-stat, gross, unsmoothed | -0.01 | 0.04 |
| Sharpe, gross, best-net half-life | -0.01 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 | -0.43 |
| best-net half-life | 0 | 0 |
| style R² | 0.07 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.01 | **0.00** | -0.02 | -0.03 | 0.00 |
| unsmoothed (h0) | -0.01 | 0.00 | -0.02 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.16 | -0.09 | -0.05 | -0.04 | -0.09 | -0.01 | -0.05 | 0.04 | 0.14 | -0.01 | 0.05 | 0.14 | 0.09 | -0.10 | 0.07 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | -0.01 | -3.45% | 3.15% | 25.0% |
| 2 | -0.63 | -0.28 | -4.12% | 2.01% | 15.9% |
| 5 | -0.88 | -0.59 | -5.40% | 1.51% | 12.0% |
| 10 | -1.21 | -0.94 | -6.05% | 1.11% | 8.8% |
| 20 | -1.47 | -1.19 | -5.55% | 0.78% | 6.2% |
| 40 | -1.43 | -1.17 | -4.40% | 0.56% | 4.4% |
| 60 | -1.42 | -1.17 | -4.05% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.06 | 0.05 | -0.09 | -0.10 | -0.06 | -0.07 | -0.07 | -0.14 | -0.11 | -0.10 | -0.10 | -0.18 | -0.25 | -0.18 | -0.13 | -0.09 | -0.18 | -0.09 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.13 | 0.27 | -0.43 | 0.27 | -0.43 | 0.27 | -0.43 |
| 2023 | 0.14 | -0.19 | -0.64 | -0.19 | -0.64 | -0.19 | -0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.01

- Top 1% of name-days: 7487% of the gross P&L (12% of the absolute contributions); top 10 names: 9828%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 2.14% against -0.04%).
- Against the market: long side -2.25% a year (Sharpe -0.58), short side 2.39% (Sharpe 0.44; positive = its names lagged the market); long share -1520%. Raw: long -1.67%, short 1.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2915% | -1.26% | -0.23 | 0.34 |
| mid | 945% | -0.41% | -0.11 | 0.38 |
| high | -3759% | 1.63% | 0.68 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 | PRVB | -2.369% | 5458.8% | 27 |
| ASAN@2020-09-30 | ASAN | -0.840% | 1936.2% | 21 |
| VRM@2020-06-09 | VRM | 0.813% | -1872.6% | 35 |
| SRAQ@2016-04-15 | PR | -0.762% | 1755.6% | 125 |
| ENTA@2013-03-21 | ENTA | -0.712% | 1641.8% | 42 |
| CLB@2004-01-02 | CLB | 0.693% | -1598.0% | 63 |
| GSAH@2018-07-30 | VRT | -0.593% | 1367.7% | 93 |
| NE@2021-06-09 | NE | -0.517% | 1190.6% | 84 |
| VST@2017-05-10 | VST | 0.508% | -1170.5% | 179 |
| MYGN@2004-01-02 | MYGN | -0.485% | 1118.6% | 63 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.02242 | 259.7% | -5.8220% | 6748.9% |  |
| 2023-05-09 | ENTA@2013-03-21 | ENTA | 0.04389 | -25.7% | -1.1263% | 1305.6% |  |
| 2022-03-01 | VRM@2020-06-09 | VRM | -0.02304 | -46.5% | 1.0724% | -1243.1% |  |
| 2022-02-15 | IPOA@2017-09-29 | SPCE | -0.03105 | 31.9% | -0.9917% | 1149.6% |  |
| 2023-08-04 | DEPO@2004-01-02 | ASRT | -0.02080 | -45.6% | 0.9486% | -1099.6% |  |
| 2023-02-16 | FRHC@2019-10-15 | FRHC | 0.03846 | 23.9% | 0.9194% | -1065.8% |  |
| 2023-12-08 | MDRX@2004-01-02 | MDRX | -0.03328 | -20.0% | 0.6660% | -772.1% |  |
| 2022-05-09 | LPI@2011-12-15 | LPI | 0.03969 | -14.2% | -0.5627% | 652.3% |  |
| 2023-07-31 | NVAX@2004-01-02 | NVAX | 0.04263 | 13.2% | 0.5614% | -650.8% |  |
| 2022-03-08 | NOVA@2019-07-25 | NOVA | 0.03440 | 15.8% | 0.5428% | -629.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.17 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **1,156**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
