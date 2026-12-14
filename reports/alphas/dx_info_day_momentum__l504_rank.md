# dx_info_day_momentum__l504_rank

Momentum of high-volume days minus momentum of the other days (L-1 months, skip 1), over volatility [L=504, rank].

Family D, catalogue idea P3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.09 |
| IC t-stat (Newey-West, 10 lags) | -0.24 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, best half-life | 0.20 |
| **Sharpe, net of 5 bps/side** | **-0.10** |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | -0.17% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.31% |
| long leg / short leg excess return a year | 0.18% / 0.18% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.06 | 0.22 | -0.05 | 0.06 | 0.06 | 0.65 | -0.03 | 0.30 | 0.00 | -0.23 | -0.20 | -0.33 | -0.18 | 0.10 | 0.51 | -0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.35 | 0.22 | -0.60% | 0.72% | 5.7% |
| 2 | -0.16 | 0.22 | -0.27% | 0.38% | 3.0% |
| 5 | -0.13 | 0.20 | -0.23% | 0.30% | 2.4% |
| 10 | -0.13 | 0.18 | -0.21% | 0.27% | 2.1% |
| 20 | -0.10 | 0.20 | -0.17% | 0.25% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.04 | -0.05 | -0.05 | -0.05 | -0.05 | -0.06 | -0.06 | -0.07 | -0.06 | -0.07 | -0.06 | -0.05 | -0.06 | -0.06 | -0.07 | -0.06 | -0.05 | -0.05 | -0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.14 | 1.09 | 0.77 |
| 2013 | -0.08 | 1.19 | 0.82 |
| 2014 | 0.11 | 0.83 | 0.49 |
| 2015 | 0.12 | 0.53 | 0.28 |
| 2016 | -0.44 | -1.05 | -1.35 |
| 2017 | -0.32 | -0.47 | -0.79 |
| 2018 | 0.11 | -0.39 | -0.66 |
| 2019 | 0.13 | 0.17 | -0.11 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.09 | -0.10 |
