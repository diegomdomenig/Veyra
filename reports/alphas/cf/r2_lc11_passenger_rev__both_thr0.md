# r2_lc11_passenger_rev__both_thr0

As both, any co-named company that moved more than the passenger (no threshold): the dense borrowed move.

Family LC, catalogue idea LC11; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.63 / 0.10 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.62 / -0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 34% / 32% / -70% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.00 |
| IC t-stat (Newey-West, 10 lags) | 0.00 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0061 / 0.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.19 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.28 |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -1.57 |
| annual return, net of 5 bps | -0.72% |
| daily turnover | 7.6% |
| cost-model cost a year | 2.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.79% / 1.28% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.74 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.13 | 0.03 |
| residual Sharpe after momentum and reversal | 0.63 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.64 |
| rank IC x 100 | 0.00 | -0.36 |
| IC t-stat | 0.00 | -0.88 |
| P&L t-stat, gross, unsmoothed | 0.19 | 0.04 |
| Sharpe, gross, best-net half-life | 0.29 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.38 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.66 | **0.63** | 0.03 | 0.11 | 0.04 |
| unsmoothed (h0) | 0.13 | 0.10 | -0.01 | 0.22 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.09 | -0.02 | 0.05 | -0.05 | 0.17 | -0.07 | -0.05 | 0.06 | -0.18 | -0.09 | 0.01 | 0.00 | -0.06 | 0.03 | 0.08 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.35 | 0.13 | -20.59% | 20.97% | 166.4% |
| 2 | -2.28 | 0.63 | -6.63% | 8.20% | 65.1% |
| 5 | -1.28 | 0.66 | -3.00% | 4.29% | 34.1% |
| 10 | -0.98 | 0.42 | -1.98% | 2.59% | 20.5% |
| 20 | -0.87 | 0.15 | -1.60% | 1.62% | 12.9% |
| 40 | -0.68 | 0.13 | -1.16% | 1.12% | 8.9% |
| 60 | -0.43 | 0.29 | -0.72% | 0.95% | 7.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | -0.68 | 0.20 | 0.57 | -0.11 | 0.89 | 0.30 | 0.36 | -0.43 | 0.04 | -0.14 | 0.69 | 0.22 | -0.48 | -0.70 | -0.38 | 0.51 | -0.34 | 0.13 | -0.94 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.73 | 0.91 | -0.98 | 0.63 | -4.05 | 0.24 | -0.44 |
| 2023 | -0.74 | 0.39 | -1.60 | -0.33 | -4.62 | 0.35 | -0.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.66

- Top 1% of name-days: 34% of the gross P&L (32% of the absolute contributions); top 10 names: -70%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.41% against 1.54%).
- Against the market: long side 1.07% a year (Sharpe 0.49), short side 0.55% (Sharpe 0.25; positive = its names lagged the market); long share 66%. Raw: long 1.96%, short -0.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.36% | 0.26 | 0.22 |
| mid | 109% | 1.69% | 1.15 | 0.29 |
| high | -32% | -0.50% | -0.25 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MSTR@2004-01-02 | MSTR | -0.582% | -37.7% | 501 |
| MARA@2014-07-28 | MARA | -0.460% | -29.8% | 481 |
| GME@2004-01-02 | GME | 0.374% | 24.2% | 501 |
| SNAP@2017-03-02 | SNAP | -0.368% | -23.9% | 501 |
| VIA.B@2004-01-02 | PARA | 0.342% | 22.1% | 501 |
| APPY@2007-08-28 | RIOT | -0.314% | -20.3% | 421 |
| TDSC@2004-01-02 | DDD | -0.298% | -19.3% | 458 |
| ARVN@2018-09-27 | ARVN | -0.295% | -19.1% | 501 |
| ICPT@2012-10-11 |  | 0.269% | 17.4% | 482 |
| CGC@2018-05-24 | CGC | 0.257% | 16.7% | 104 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.00664 | 79.2% | 0.5258% | 17.1% |  |
| 2023-12-06 | ARVN@2018-09-27 | ARVN | -0.01118 | 30.8% | -0.3440% | -11.2% |  |
| 2023-08-14 | X@2004-01-02 | X | 0.00713 | 36.8% | 0.2625% | 8.6% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | -0.00373 | 68.4% | -0.2552% | -8.3% |  |
| 2022-07-19 | MARA@2014-07-28 | MARA | -0.00776 | 32.2% | -0.2496% | -8.1% |  |
| 2022-11-03 | ETSY@2015-04-16 | ETSY | 0.01724 | 14.3% | 0.2459% | 8.0% |  |
| 2023-06-08 | EXPI@2018-05-21 | EXPI | 0.01186 | 20.7% | 0.2452% | 8.0% |  |
| 2022-08-03 | VTIQ@2018-06-11 | NKLA | -0.03237 | 7.5% | -0.2419% | -7.9% |  |
| 2023-04-26 | SPAQ@2018-10-02 | FSR | 0.01040 | 22.0% | 0.2293% | 7.5% |  |
| 2023-12-27 | CLSK@2020-01-24 | CLSK | -0.01555 | 14.4% | -0.2239% | -7.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.13

- Top 1% of name-days: -122% of the gross P&L (52% of the absolute contributions); top 10 names: 92%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.28% against 0.63%).
- Against the market: long side 0.91% a year (Sharpe 0.23), short side -0.08% (Sharpe -0.02; positive = its names lagged the market); long share 109%. Raw: long 1.72%, short -1.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 387% | 2.42% | 0.80 | 0.24 |
| mid | -112% | -0.70% | -0.26 | 0.29 |
| high | -175% | -1.09% | -0.29 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 |  | 1.341% | 214.2% | 482 |
| LCID@2021-07-26 | LCID | -0.775% | -123.8% | 316 |
| AI@2020-12-09 | AI | 0.625% | 99.8% | 501 |
| CCL@2004-01-02 | CCL | -0.616% | -98.5% | 501 |
| APPY@2007-08-28 | RIOT | -0.595% | -95.1% | 421 |
| MARA@2014-07-28 | MARA | -0.564% | -90.2% | 481 |
| TMSTw@2014-06-19 | TMST | 0.555% | 88.7% | 397 |
| FD@2004-01-02 | M | 0.544% | 86.9% | 501 |
| SBGI@2004-01-02 | SBGI | 0.542% | 86.6% | 501 |
| ARVN@2018-09-27 | ARVN | -0.478% | -76.4% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.03369 | 79.2% | 2.6690% | 214.5% |  |
| 2022-05-09 | APPY@2007-08-28 | RIOT | 0.04014 | -19.2% | -0.7698% | -61.9% |  |
| 2023-12-06 | ARVN@2018-09-27 | ARVN | -0.02416 | 30.8% | -0.7436% | -59.8% |  |
| 2022-11-10 | CHPT@2021-03-01 | CHPT | -0.05908 | 11.3% | -0.6681% | -53.7% |  |
| 2022-06-28 | CVNA@2017-04-28 | CVNA | -0.03214 | -18.5% | 0.5933% | 47.7% |  |
| 2022-08-02 | TMSTw@2014-06-19 | TMST | -0.03312 | -17.4% | 0.5778% | 46.4% |  |
| 2022-11-16 | AAP@2004-01-02 | AAP | 0.03772 | -15.1% | -0.5681% | -45.6% |  |
| 2022-02-14 | MRNA@2018-12-07 | MRNA | 0.04735 | -11.7% | -0.5533% | -44.5% |  |
| 2023-07-10 | UPST@2020-12-16 | UPST | 0.04325 | 12.4% | 0.5351% | 43.0% |  |
| 2022-08-09 | SWAV@2019-03-07 | SWAV | -0.03130 | 17.1% | -0.5341% | -42.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.41 | -0.09 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **932**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
