# r2_pa59_ll_overnight_peer_gap__bal_p05

PA59 balanced legs (ON-t) with the peer leg at half the own leg's weight.

Family PX-A, catalogue idea PA59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.01** |
| Sharpe, gross, unsmoothed | 1.01 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.99 / 0.99 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.07 / 1.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -23% / 12% / 8% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.95 |
| IC t-stat (Newey-West, 10 lags) | 5.53 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0037 / 5.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -12.29 |
| Sharpe, net, traded one session later | -1.51 |
| Sharpe, net of the cost model ($100M) | -3.23 |
| annual return, net of 5 bps | -2.14% |
| daily turnover | 13.6% |
| cost-model cost a year | 4.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.39% / 0.22% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.01 | 0.75 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.01 | 0.75 |
| residual Sharpe after momentum and reversal | 0.99 | 0.77 |
| Sharpe, gross, returns clipped at ±30% | 1.07 | 0.81 |
| rank IC x 100 | 0.37 | 0.37 |
| IC t-stat | 5.53 | 4.98 |
| P&L t-stat, gross, unsmoothed | 3.01 | 2.42 |
| Sharpe, gross, best-net half-life | -0.11 | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.33 | -1.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.34 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.01 | **0.99** | -0.00 | 0.01 | 0.00 |
| unsmoothed (h0) | 1.01 | 0.99 | -0.00 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.03 | -0.17 | -0.01 | 0.03 | -0.13 | -0.50 | -0.03 | -0.30 | -0.14 | 0.21 | 0.24 | 0.22 | 0.26 | -0.22 | 0.34 | -1.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -12.29 | 1.01 | -15.52% | 16.55% | 131.3% |
| 2 | -6.85 | 0.40 | -9.22% | 9.51% | 75.5% |
| 5 | -4.83 | -0.01 | -6.50% | 6.23% | 49.4% |
| 10 | -3.51 | -0.13 | -4.78% | 4.35% | 34.5% |
| 20 | -2.40 | -0.14 | -3.45% | 3.00% | 23.8% |
| 40 | -1.65 | -0.15 | -2.56% | 2.08% | 16.5% |
| 60 | -1.33 | -0.11 | -2.14% | 1.71% | 13.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.04 | -0.06 | 0.04 | -0.06 | -0.07 | -0.10 | -0.08 | -0.04 | -0.01 | -0.11 | -0.01 | 0.01 | -0.04 | -0.15 | -0.09 | -0.06 | 0.02 | -0.05 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | -0.90 | -18.96 | -0.90 | -18.96 | 0.64 | -0.92 |
| 2013 | 0.35 | 0.42 | -18.60 | 0.42 | -18.60 | 0.13 | -1.60 |
| 2014 | 0.51 | 0.59 | -15.93 | 0.59 | -15.93 | -0.39 | -1.91 |
| 2015 | 0.58 | 0.70 | -13.93 | 0.70 | -13.93 | -0.55 | -1.63 |
| 2016 | 0.43 | 2.09 | -12.14 | 2.09 | -12.14 | 1.54 | 0.20 |
| 2017 | 0.73 | 3.32 | -12.82 | 3.32 | -12.82 | 0.09 | -1.29 |
| 2018 | 0.21 | 1.01 | -14.77 | 1.01 | -14.77 | 1.66 | 0.28 |
| 2019 | 0.41 | 1.88 | -13.46 | 1.88 | -13.46 | 0.89 | -0.53 |
| 2020 | 0.69 | 1.20 | -6.28 | 1.20 | -6.28 | -1.57 | -2.40 |
| 2021 | -0.10 | 0.00 | -11.86 | 0.00 | -11.86 | -1.85 | -2.96 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.01

- Top 1% of name-days: -23% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 1.32% against 1.27%).
- Against the market: long side 0.56% a year (Sharpe 0.75), short side 0.71% (Sharpe 0.92; positive = its names lagged the market); long share 44%. Raw: long 8.44%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.33% | 0.38 | 0.33 |
| mid | 34% | 0.43% | 0.52 | 0.33 |
| high | 41% | 0.52% | 0.77 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WATT@2014-03-28 | WATT | 0.033% | 2.6% | 542 |
| OMER@2009-10-08 | OMER | -0.030% | -2.4% | 1614 |
| ZGNX@2010-11-23 | ZGNX | 0.027% | 2.1% | 1446 |
| FD@2004-01-02 | M | 0.027% | 2.1% | 2492 |
| EXPR@2010-05-13 | EXPR | -0.026% | -2.0% | 1822 |
| BLUE@2013-06-19 | BLUE | 0.025% | 2.0% | 1740 |
| STMP@2004-01-02 | STMP | 0.025% | 2.0% | 2324 |
| IMMU@2004-01-02 | IMMU | 0.025% | 1.9% | 774 |
| PBYI@2012-10-19 | PBYI | -0.025% | -1.9% | 1824 |
| KRA@2009-12-17 | KRA | 0.024% | 1.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00135 | 172.2% | 0.2326% | 1.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00134 | 124.5% | 0.1670% | 1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00086 | 193.5% | -0.1664% | -1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00094 | 170.8% | -0.1600% | -1.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00074 | 168.1% | 0.1244% | 1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00052 | 230.9% | -0.1206% | -0.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00040 | 295.4% | -0.1194% | -0.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00118 | 99.8% | 0.1176% | 0.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00077 | 146.0% | -0.1126% | -0.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00091 | 119.6% | 0.1089% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.32 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **89,063**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
