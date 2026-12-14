# dx_div_raise_miss

Missed habitual raise: at a regular ex-date where the firm raised around the same date in at least 2 of the last 3 years, the raise minus the median of those raises; held h sessions [h=63, rank].

Family D, catalogue idea CA12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.02 |
| IC t-stat (Newey-West, 10 lags) | 0.06 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | 0.0014 / 0.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.53 |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, best half-life | 0.14 |
| **Sharpe, net of 5 bps/side** | **-0.36** |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | -0.52% |
| daily turnover | 3.8% |
| cost-model cost a year | 0.47% |
| long leg / short leg excess return a year | 0.44% / -0.22% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.11 | 0.11 | -0.06 | 0.07 | 0.08 | 0.24 | 0.02 | 0.19 | -0.07 | -0.22 | -0.07 | -0.13 | -0.14 | 0.08 | 0.12 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | 0.17 | -0.82% | 0.83% | 6.6% |
| 2 | -0.41 | 0.16 | -0.62% | 0.61% | 4.8% |
| 5 | -0.36 | 0.16 | -0.54% | 0.53% | 4.2% |
| 10 | -0.36 | 0.14 | -0.52% | 0.47% | 3.8% |
| 20 | -0.44 | 0.04 | -0.60% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.02 | 0.03 | 0.03 | 0.04 | 0.02 | 0.01 | -0.01 | -0.01 | 0.00 | 0.04 | 0.08 | 0.10 | 0.11 | 0.11 | 0.10 | 0.12 | 0.14 | 0.16 | 0.15 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.38 | 0.18 | -0.30 |
| 2013 | -0.17 | -0.67 | -1.24 |
| 2014 | 0.48 | -0.04 | -0.61 |
| 2015 | 0.31 | 1.20 | 0.75 |
| 2016 | -0.50 | -1.29 | -1.73 |
| 2017 | -0.01 | 1.06 | 0.43 |
| 2018 | 0.04 | 0.95 | 0.45 |
| 2019 | -0.45 | -0.14 | -0.60 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | -0.11 | 0.02 |
