# dx_div_raise_miss__h32_rank

Missed habitual raise: at a regular ex-date where the firm raised around the same date in at least 2 of the last 3 years, the raise minus the median of those raises; held h sessions [h=32, rank].

Family D, catalogue idea CA12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.14 |
| IC t-stat (Newey-West, 10 lags) | 0.40 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, best half-life | 0.38 |
| **Sharpe, net of 5 bps/side** | **-0.20** |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | -0.34% |
| daily turnover | 5.7% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year | 0.40% / 0.25% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.11 | 0.11 | -0.04 | 0.03 | 0.04 | 0.22 | 0.02 | 0.16 | -0.07 | -0.18 | -0.07 | -0.10 | -0.14 | 0.07 | 0.10 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.91 | 0.02 | -1.75% | 1.53% | 12.2% |
| 2 | -0.52 | 0.17 | -0.97% | 1.05% | 8.3% |
| 5 | -0.29 | 0.33 | -0.52% | 0.87% | 6.9% |
| 10 | -0.20 | 0.38 | -0.34% | 0.72% | 5.7% |
| 20 | -0.23 | 0.30 | -0.35% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.08 | 0.15 | 0.11 | 0.16 | 0.17 | 0.11 | 0.11 | 0.03 | 0.10 | 0.12 | 0.11 | 0.05 | 0.09 | 0.07 | 0.06 | 0.12 | 0.15 | 0.17 | 0.15 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.57 | 0.16 | -0.42 |
| 2013 | 0.02 | -0.26 | -0.94 |
| 2014 | -0.12 | 0.58 | -0.01 |
| 2015 | 0.34 | 1.74 | 1.24 |
| 2016 | -0.73 | -1.68 | -2.22 |
| 2017 | 0.08 | 1.15 | 0.53 |
| 2018 | 0.38 | 1.26 | 0.66 |
| 2019 | 0.03 | -0.05 | -0.60 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | -0.11 | 0.12 |
