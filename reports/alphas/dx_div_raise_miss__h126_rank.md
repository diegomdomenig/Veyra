# dx_div_raise_miss__h126_rank

Missed habitual raise: at a regular ex-date where the firm raised around the same date in at least 2 of the last 3 years, the raise minus the median of those raises; held h sessions [h=126, rank].

Family D, catalogue idea CA12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.02 |
| IC t-stat (Newey-West, 10 lags) | 0.06 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, best half-life | 0.10 |
| **Sharpe, net of 5 bps/side** | **-0.40** |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | -0.57% |
| daily turnover | 3.7% |
| cost-model cost a year | 0.47% |
| long leg / short leg excess return a year | 0.39% / -0.23% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.11 | 0.11 | -0.06 | 0.07 | 0.08 | 0.23 | 0.02 | 0.19 | -0.07 | -0.23 | -0.08 | -0.13 | -0.14 | 0.08 | 0.12 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | 0.14 | -0.83% | 0.79% | 6.2% |
| 2 | -0.45 | 0.11 | -0.68% | 0.59% | 4.7% |
| 5 | -0.40 | 0.12 | -0.59% | 0.52% | 4.1% |
| 10 | -0.40 | 0.10 | -0.57% | 0.46% | 3.7% |
| 20 | -0.48 | -0.01 | -0.66% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.02 | 0.04 | 0.01 | 0.02 | -0.00 | 0.01 | -0.01 | -0.00 | 0.03 | 0.08 | 0.11 | 0.11 | 0.12 | 0.09 | 0.09 | 0.11 | 0.12 | 0.12 | 0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.36 | 0.04 | -0.43 |
| 2013 | -0.19 | -0.72 | -1.29 |
| 2014 | 0.49 | -0.33 | -0.89 |
| 2015 | 0.28 | 1.32 | 0.87 |
| 2016 | -0.58 | -1.25 | -1.70 |
| 2017 | -0.03 | 1.08 | 0.46 |
| 2018 | 0.15 | 0.96 | 0.46 |
| 2019 | -0.41 | -0.20 | -0.66 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | -0.10 | 0.03 |
