# dx_div_raise_miss__h32_z

Missed habitual raise: at a regular ex-date where the firm raised around the same date in at least 2 of the last 3 years, the raise minus the median of those raises; held h sessions [h=32, z].

Family D, catalogue idea CA12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 0.93 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | -0.00 |
| Sharpe, gross, best half-life | 0.17 |
| **Sharpe, net of 5 bps/side** | **-0.32** |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | -0.62% |
| daily turnover | 5.6% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year | 0.35% / 0.01% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.13 | 0.12 | -0.05 | 0.03 | 0.06 | 0.23 | 0.06 | 0.15 | -0.08 | -0.18 | -0.06 | -0.11 | -0.14 | 0.07 | 0.11 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.91 | -0.00 | -2.03% | 1.77% | 14.0% |
| 2 | -0.54 | 0.09 | -1.18% | 1.11% | 8.8% |
| 5 | -0.36 | 0.17 | -0.77% | 0.88% | 7.0% |
| 10 | -0.32 | 0.17 | -0.62% | 0.71% | 5.6% |
| 20 | -0.36 | 0.09 | -0.64% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.22 | 0.27 | 0.22 | 0.29 | 0.29 | 0.19 | 0.25 | 0.24 | 0.28 | 0.31 | 0.32 | 0.24 | 0.33 | 0.27 | 0.27 | 0.34 | 0.37 | 0.30 | 0.22 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.66 | -0.14 | -0.66 |
| 2013 | -0.12 | -0.65 | -1.21 |
| 2014 | 0.55 | 0.53 | 0.02 |
| 2015 | -0.16 | 2.55 | 2.14 |
| 2016 | -0.27 | -1.77 | -2.20 |
| 2017 | 0.18 | 0.68 | 0.16 |
| 2018 | 0.31 | 0.87 | 0.30 |
| 2019 | 0.19 | -0.89 | -1.34 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.01 | 0.30 |
