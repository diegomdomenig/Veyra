# r2_pa26_sparse_basket_coint__1530_lag

__1530 with the coefficients of the previous rebuild.

Family PX-A, catalogue idea PA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.63 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.74 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 13% / 3% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.02 |
| IC t-stat (Newey-West, 10 lags) | -0.05 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.95 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.50 |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -1.27 |
| annual return, net of 5 bps | -0.51% |
| daily turnover | 8.4% |
| cost-model cost a year | 2.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / 0.08% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 53% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.64 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.72 | 0.64 |
| residual Sharpe after momentum and reversal | 0.63 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.62 |
| rank IC x 100 | -0.00 | -0.06 |
| IC t-stat | -0.05 | -0.56 |
| P&L t-stat, gross, unsmoothed | 1.95 | 1.80 |
| Sharpe, gross, best-net half-life | 0.46 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.23 |
| best-net half-life | 10 | 10 |
| style R² | 0.44 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.72 | **0.63** | -0.15 | 0.22 | 0.33 |
| unsmoothed (h0) | 0.72 | 0.60 | -0.14 | 0.23 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.23 | -0.05 | -0.05 | 0.07 | 0.19 | -0.54 | -0.15 | -0.12 | -0.32 | 0.20 | 0.21 | 0.15 | 0.15 | -0.09 | 0.44 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.29 | 0.72 | -2.58% | 3.76% | 29.8% |
| 2 | -0.50 | 0.72 | -0.95% | 2.05% | 16.3% |
| 5 | -0.52 | 0.53 | -0.88% | 1.53% | 12.1% |
| 10 | -0.30 | 0.46 | -0.51% | 1.05% | 8.4% |
| 20 | -0.32 | 0.21 | -0.58% | 0.72% | 5.7% |
| 40 | -0.50 | -0.09 | -0.95% | 0.52% | 4.1% |
| 60 | -0.53 | -0.18 | -1.05% | 0.45% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | -0.10 | -0.10 | -0.13 | -0.15 | -0.16 | -0.17 | -0.18 | -0.22 | -0.19 | -0.20 | -0.21 | -0.23 | -0.21 | -0.21 | -0.22 | -0.24 | -0.25 | -0.29 | -0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 2.88 | 1.52 | 2.46 | 0.01 | 2.57 | 1.82 |
| 2013 | -0.10 | 0.77 | -1.27 | 0.87 | -2.64 | 0.54 | -0.60 |
| 2014 | 0.05 | 0.26 | -1.52 | 0.38 | -2.82 | 1.14 | 0.09 |
| 2015 | -0.26 | -0.03 | -1.80 | -0.22 | -3.44 | -0.88 | -1.82 |
| 2016 | 0.53 | 1.44 | -0.09 | 1.88 | -0.65 | 1.17 | 0.28 |
| 2017 | 0.10 | 0.63 | -1.22 | 0.22 | -2.99 | -0.34 | -1.38 |
| 2018 | -0.40 | -1.15 | -2.98 | -0.48 | -3.59 | -1.68 | -2.64 |
| 2019 | -0.20 | -1.78 | -3.23 | -2.23 | -4.59 | -0.76 | -1.59 |
| 2020 | 0.17 | 1.68 | 1.04 | 1.84 | 0.81 | 1.29 | 0.83 |
| 2021 | -0.19 | 1.35 | 0.20 | 1.14 | -0.81 | 0.57 | -0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.72

- Top 1% of name-days: 70% of the gross P&L (13% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 1.35% against 1.36%).
- Against the market: long side 1.14% a year (Sharpe 1.00), short side 0.19% (Sharpe 0.16; positive = its names lagged the market); long share 85%. Raw: long 9.02%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.24% | 0.23 | 0.30 |
| mid | 47% | 0.64% | 0.66 | 0.34 |
| high | 35% | 0.48% | 0.56 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 | IMMU | 0.086% | 6.4% | 585 |
| TPNL@2018-08-10 | PAYS | -0.051% | -3.7% | 225 |
| TROX@2012-06-18 | TROX | 0.049% | 3.6% | 1066 |
| AVII@2004-01-02 | SRPT | -0.045% | -3.3% | 1465 |
| GIII@2004-01-02 | GIII | 0.043% | 3.2% | 1880 |
| ACAD@2004-05-27 | ACAD | -0.043% | -3.2% | 1422 |
| STNE@2018-10-25 | STNE | -0.041% | -3.0% | 328 |
| VIVO@2004-01-02 | VIVO | 0.038% | 2.8% | 1273 |
| ZIXI@2004-01-02 | ZIXI | 0.037% | 2.7% | 84 |
| ONCE@2015-01-30 |  | -0.036% | -2.7% | 613 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-07 | TPNL@2018-08-10 | PAYS | -0.01868 | 22.2% | -0.4151% | -3.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00368 | 99.8% | 0.3675% | 2.7% |  |
| 2020-04-01 | AXGN@2013-08-09 | AXGN | 0.02005 | -16.5% | -0.3317% | -2.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00111 | 295.4% | 0.3291% | 2.4% |  |
| 2020-04-01 | IMMU@2004-01-02 | IMMU | -0.01233 | -24.8% | 0.3055% | 2.3% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | -0.00416 | 69.1% | -0.2873% | -2.1% |  |
| 2020-04-01 | TROX@2012-06-18 | TROX | -0.01431 | -19.1% | 0.2730% | 2.0% |  |
| 2020-04-06 | TPNL@2018-08-10 | PAYS | -0.01862 | 13.7% | -0.2560% | -1.9% |  |
| 2020-04-06 | TCDA@2018-06-28 | TCDA | 0.01470 | 17.0% | 0.2495% | 1.8% |  |
| 2020-04-06 | WDAY@2012-10-12 | WDAY | 0.02009 | 12.3% | 0.2463% | 1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.72

- Top 1% of name-days: 66% of the gross P&L (13% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.32% against 1.43%).
- Against the market: long side 1.34% a year (Sharpe 1.03), short side 0.09% (Sharpe 0.07; positive = its names lagged the market); long share 94%. Raw: long 9.23%, short -7.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.65% | 0.58 | 0.30 |
| mid | 45% | 0.64% | 0.57 | 0.34 |
| high | 10% | 0.14% | 0.16 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 | IMMU | 0.218% | 15.3% | 541 |
| ZIXI@2004-01-02 | ZIXI | 0.065% | 4.6% | 77 |
| PTCT@2013-06-20 | PTCT | 0.054% | 3.8% | 1034 |
| AXK@2004-01-02 | AXDX | -0.052% | -3.6% | 495 |
| VCYT@2013-10-30 | VCYT | 0.052% | 3.6% | 520 |
| VIVO@2004-01-02 | VIVO | 0.051% | 3.5% | 1167 |
| TPNL@2018-08-10 | PAYS | -0.051% | -3.5% | 201 |
| VECO@2004-01-02 | VECO | 0.050% | 3.5% | 1239 |
| CYTK@2004-04-29 | CYTK | -0.047% | -3.3% | 619 |
| AVII@2004-01-02 | SRPT | -0.046% | -3.2% | 1380 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.01833 | 99.8% | 1.8292% | 12.8% |  |
| 2020-04-07 | TPNL@2018-08-10 | PAYS | -0.01960 | 22.2% | -0.4355% | -3.0% |  |
| 2020-03-24 | VNE@2018-07-02 | VNE | 0.01198 | 31.3% | 0.3753% | 2.6% |  |
| 2020-04-06 | TPNL@2018-08-10 | PAYS | -0.02565 | 13.7% | -0.3527% | -2.5% |  |
| 2020-04-01 | IMMU@2004-01-02 | IMMU | -0.01401 | -24.8% | 0.3471% | 2.4% |  |
| 2020-04-06 | TTMI@2004-01-02 | TTMI | 0.02578 | 13.4% | 0.3449% | 2.4% |  |
| 2020-04-02 | FRO@2004-01-02 | FRO | -0.02081 | -15.9% | 0.3306% | 2.3% |  |
| 2020-04-01 | AXGN@2013-08-09 | AXGN | 0.01975 | -16.5% | -0.3267% | -2.3% |  |
| 2020-03-20 | AXK@2004-01-02 | AXDX | 0.01139 | -28.6% | -0.3258% | -2.3% |  |
| 2020-03-18 | PATK@2004-01-02 | PATK | -0.00896 | -35.7% | 0.3199% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.05 | -0.11 |

## Trials

Trials in this window, every evaluation counted: **61,644**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
