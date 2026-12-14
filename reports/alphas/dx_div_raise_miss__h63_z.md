# dx_div_raise_miss__h63_z

Missed habitual raise: at a regular ex-date where the firm raised around the same date in at least 2 of the last 3 years, the raise minus the median of those raises; held h sessions [h=63, z].

Family D, catalogue idea CA12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.08 |
| IC t-stat (Newey-West, 10 lags) | 0.25 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | -0.00 |
| Sharpe, gross, best half-life | -0.03 |
| **Sharpe, net of 5 bps/side** | **-0.47** |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | -0.84% |
| daily turnover | 4.3% |
| cost-model cost a year | 0.61% |
| long leg / short leg excess return a year | 0.29% / -0.33% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.10 | 0.12 | -0.08 | 0.06 | 0.09 | 0.24 | 0.03 | 0.17 | -0.08 | -0.20 | -0.07 | -0.10 | -0.13 | 0.07 | 0.12 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.63 | -0.00 | -1.16% | 0.91% | 7.2% |
| 2 | -0.52 | -0.03 | -0.94% | 0.64% | 5.1% |
| 5 | -0.47 | -0.03 | -0.84% | 0.54% | 4.3% |
| 10 | -0.47 | -0.05 | -0.81% | 0.48% | 3.8% |
| 20 | -0.55 | -0.15 | -0.90% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.05 | 0.09 | 0.11 | 0.11 | 0.09 | 0.08 | 0.04 | 0.08 | 0.10 | 0.13 | 0.17 | 0.18 | 0.21 | 0.19 | 0.18 | 0.20 | 0.22 | 0.23 | 0.23 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.11 | -0.55 | -0.98 |
| 2013 | -0.11 | -0.15 | -0.64 |
| 2014 | 0.48 | -0.31 | -0.81 |
| 2015 | 0.08 | 1.83 | 1.44 |
| 2016 | -0.27 | -0.95 | -1.36 |
| 2017 | -0.15 | 0.82 | 0.27 |
| 2018 | 0.27 | 0.20 | -0.28 |
| 2019 | -0.12 | -0.98 | -1.37 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | -0.07 | 0.17 |
