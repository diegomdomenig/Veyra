# r2_fc1_growth_accel_sur__acc2_op

Two-quarter operating-income acceleration: g - g[2], g = SD4(op income) / assets[4]; held 60 sessions from the 10-Q.

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.39 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.47 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -121% / 13% / -0% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.58 |
| IC t-stat (Newey-West, 10 lags) | 4.95 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 4.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.60 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | -0.34% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / -0.08% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 65% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.63 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.48 | 0.63 |
| residual Sharpe after momentum and reversal | 0.39 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.63 |
| rank IC x 100 | 0.38 | 0.45 |
| IC t-stat | 4.95 | 5.18 |
| P&L t-stat, gross, unsmoothed | 1.60 | 2.06 |
| Sharpe, gross, best-net half-life | 0.22 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | 0.01 |
| best-net half-life | 10 | 2 |
| style R² | 0.30 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.48 | **0.39** | 0.17 | -0.02 | 0.22 |
| unsmoothed (h0) | 0.48 | 0.39 | 0.17 | -0.02 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.15 | -0.02 | 0.01 | -0.03 | -0.11 | 0.44 | 0.00 | -0.02 | 0.23 | -0.16 | -0.14 | -0.12 | -0.00 | 0.12 | 0.30 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 0.48 | -0.46% | 1.04% | 8.2% |
| 2 | -0.21 | 0.37 | -0.36% | 0.75% | 6.0% |
| 5 | -0.21 | 0.29 | -0.37% | 0.63% | 5.0% |
| 10 | -0.19 | 0.22 | -0.34% | 0.48% | 3.8% |
| 20 | -0.27 | 0.11 | -0.50% | 0.44% | 3.5% |
| 40 | -0.29 | 0.05 | -0.56% | 0.40% | 3.2% |
| 60 | -0.31 | 0.00 | -0.63% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.36 | 0.32 | 0.34 | 0.32 | 0.32 | 0.30 | 0.29 | 0.28 | 0.30 | 0.30 | 0.28 | 0.28 | 0.26 | 0.27 | 0.28 | 0.29 | 0.28 | 0.28 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 0.75 | -0.03 | 0.75 | -0.03 | 0.87 | 0.40 |
| 2013 | 0.20 | -0.88 | -2.01 | -0.88 | -2.01 | -0.78 | -1.38 |
| 2014 | 0.45 | 0.77 | -0.20 | 0.77 | -0.20 | 0.89 | 0.33 |
| 2015 | 0.78 | 1.76 | 0.91 | 1.76 | 0.91 | 0.52 | 0.07 |
| 2016 | 0.23 | -0.67 | -1.57 | -0.67 | -1.57 | -0.84 | -1.39 |
| 2017 | 0.68 | 2.12 | 1.16 | 2.12 | 1.16 | 1.68 | 1.17 |
| 2018 | 0.22 | 0.58 | -0.34 | 0.58 | -0.34 | 0.85 | 0.34 |
| 2019 | -0.05 | -0.50 | -1.30 | -0.50 | -1.30 | -0.98 | -1.43 |
| 2020 | 0.27 | -0.39 | -0.85 | -0.39 | -0.85 | -0.22 | -0.46 |
| 2021 | 0.64 | 1.84 | 1.17 | 1.84 | 1.17 | 0.67 | 0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.48

- Top 1% of name-days: -121% of the gross P&L (13% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 0.76% against 0.82%).
- Against the market: long side 0.95% a year (Sharpe 0.51), short side -0.14% (Sharpe -0.08; positive = its names lagged the market); long share 117%. Raw: long 8.82%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.42% | 0.42 | 0.33 |
| mid | -3% | -0.03% | -0.03 | 0.34 |
| high | 53% | 0.43% | 0.47 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FSLR@2006-11-17 | FSLR | 0.070% | 8.5% | 2270 |
| PBYI@2012-10-19 | PBYI | -0.066% | -8.0% | 1770 |
| STRP@2013-08-01 |  | -0.064% | -7.8% | 505 |
| MU@2004-01-02 | MU | 0.059% | 7.1% | 2215 |
| AMC@2013-12-18 | AMC | 0.046% | 5.6% | 1233 |
| MPET@2004-01-02 | TELL | -0.046% | -5.6% | 456 |
| MARA@2014-07-28 | MARA | -0.045% | -5.4% | 218 |
| MGNX@2013-10-10 | MGNX | 0.044% | 5.4% | 1517 |
| INSY@2013-05-02 | INSY | -0.044% | -5.3% | 975 |
| GILD@2004-01-02 | GILD | 0.042% | 5.1% | 2302 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00132 | 295.4% | -0.3902% | -4.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00179 | 199.7% | 0.3571% | 4.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00271 | 130.4% | 0.3529% | 4.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00133 | 230.9% | 0.3078% | 3.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00172 | 151.2% | -0.2598% | -3.2% |  |
| 2021-02-08 | MARA@2014-07-28 | MARA | -0.00518 | 42.4% | -0.2197% | -2.7% |  |
| 2013-02-21 | PAY@2005-04-29 | PAY | 0.00472 | -42.8% | -0.2021% | -2.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00111 | 172.2% | 0.1918% | 2.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00147 | 130.0% | -0.1916% | -2.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00128 | 145.0% | -0.1854% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.18 | 0.59 |

## Trials

Trials in this window, every evaluation counted: **56,002**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
