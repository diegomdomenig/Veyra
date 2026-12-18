# r2_ps56_rev_gate_ac_lag__1530_r123

z at 15:30 times clip(mean(rho_1, rho_2, rho_3))/0.3.

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.24** |
| Sharpe, gross, unsmoothed | 1.24 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.24 / 1.24 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.21 / 1.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 10% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 1.87 |
| IC t-stat (Newey-West, 10 lags) | 5.67 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 5.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.92 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.96 |
| Sharpe, net of 5 bps/side, best-gross half-life | -10.52 |
| Sharpe, net, traded one session later | -1.18 |
| Sharpe, net of the cost model ($100M) | -3.64 |
| annual return, net of 5 bps | -1.56% |
| daily turnover | 18.2% |
| cost-model cost a year | 6.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / 0.42% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.24 | 0.99 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.24 | 0.99 |
| residual Sharpe after momentum and reversal | 1.24 | 1.03 |
| Sharpe, gross, returns clipped at ±30% | 1.21 | 0.99 |
| rank IC x 100 | 0.34 | 0.38 |
| IC t-stat | 5.67 | 5.53 |
| P&L t-stat, gross, unsmoothed | 3.92 | 3.53 |
| Sharpe, gross, best-net half-life | 0.60 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.96 | -0.93 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.24 | **1.24** | 0.00 | -0.00 | 0.00 |
| unsmoothed (h0) | 1.24 | 1.24 | 0.00 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.11 | -0.05 | 0.01 | 0.03 | 0.06 | -0.32 | -0.14 | -0.06 | -0.12 | 0.12 | 0.14 | 0.08 | 0.09 | -0.02 | 0.15 | -1.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.52 | 1.24 | -14.38% | 15.83% | 125.6% |
| 2 | -5.76 | 1.05 | -8.88% | 10.25% | 81.3% |
| 5 | -4.02 | 0.82 | -6.05% | 7.04% | 55.8% |
| 10 | -2.82 | 0.79 | -4.20% | 5.12% | 40.6% |
| 20 | -1.85 | 0.77 | -2.78% | 3.69% | 29.3% |
| 40 | -1.21 | 0.67 | -1.90% | 2.70% | 21.4% |
| 60 | -0.96 | 0.60 | -1.56% | 2.29% | 18.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.04 | 0.04 | 0.03 | -0.07 | -0.17 | 0.01 | -0.03 | 0.01 | -0.05 | -0.01 | -0.03 | 0.05 | 0.04 | 0.03 | -0.04 | 0.04 | -0.06 | 0.04 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 0.77 | -16.63 | 0.77 | -16.63 | 2.76 | 0.97 |
| 2013 | 0.48 | 1.80 | -17.88 | 1.80 | -17.88 | 0.93 | -1.45 |
| 2014 | 0.60 | 2.65 | -16.24 | 2.65 | -16.24 | 0.58 | -0.94 |
| 2015 | 0.11 | 0.32 | -17.25 | 0.32 | -17.25 | -0.30 | -2.13 |
| 2016 | 0.21 | 1.23 | -11.82 | 1.23 | -11.82 | 1.18 | -0.93 |
| 2017 | 0.24 | -0.65 | -18.26 | -0.65 | -18.26 | -0.33 | -2.16 |
| 2018 | 0.11 | 1.21 | -15.75 | 1.21 | -15.75 | 1.01 | -0.82 |
| 2019 | 0.50 | 2.57 | -12.69 | 2.57 | -12.69 | -0.32 | -1.75 |
| 2020 | 0.61 | 1.81 | -3.64 | 1.81 | -3.64 | 0.61 | -0.44 |
| 2021 | 0.34 | 1.33 | -9.06 | 1.33 | -9.06 | 0.50 | -0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.24

- Top 1% of name-days: 10% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.21 (return a year 1.56% against 1.69%).
- Against the market: long side 0.47% a year (Sharpe 0.61), short side 1.22% (Sharpe 1.57; positive = its names lagged the market); long share 28%. Raw: long 8.35%, short -6.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | 1.17% | 1.46 | 0.33 |
| mid | 16% | 0.27% | 0.37 | 0.33 |
| high | 15% | 0.26% | 0.38 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NLNK@2011-11-11 | NLNK | 0.048% | 2.8% | 1049 |
| CLVS@2011-11-16 | CLVS | -0.033% | -1.9% | 1913 |
| LXU@2004-01-02 | LXU | -0.030% | -1.7% | 1576 |
| SGMO@2004-01-02 | SGMO | 0.028% | 1.7% | 1808 |
| SWIR@2004-01-02 | SWIR | -0.027% | -1.6% | 1870 |
| CEMP@2012-02-03 | CEMP | -0.027% | -1.6% | 483 |
| PETD@2004-01-02 | PDCE | 0.027% | 1.6% | 2517 |
| DXPE@2004-01-02 | DXPE | -0.027% | -1.6% | 2161 |
| AVII@2004-01-02 | SRPT | 0.026% | 1.6% | 2327 |
| LE@2014-04-07 | LE | 0.026% | 1.5% | 1701 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00132 | 134.8% | 0.1774% | 1.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00059 | 281.1% | 0.1662% | 1.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00081 | 168.1% | 0.1364% | 0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00102 | 121.7% | 0.1240% | 0.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00095 | 130.0% | -0.1231% | -0.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00110 | 108.0% | 0.1186% | 0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00095 | 119.6% | -0.1135% | -0.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00076 | 146.0% | -0.1109% | -0.7% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00162 | 67.9% | -0.1098% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00083 | 130.4% | 0.1087% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.26 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **67,055**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
