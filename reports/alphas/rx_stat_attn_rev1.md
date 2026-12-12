# rx_stat_attn_rev1

Correlation peers: own-minus-peer 1d return times the attention gap (mean log peer 63d trade count - log own): names traded more than their peers revert toward them, less-traded ones continue (revert/propagate).

Family B, catalogue idea B2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.58 |
| IC t-stat (Newey-West, 10 lags) | 4.04 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, best half-life | -0.50 |
| **Sharpe, net of 5 bps/side** | **-3.22** |
| Sharpe, net, traded one session later | -3.32 |
| Sharpe, net of the cost model ($100M) | -4.71 |
| annual return, net of 5 bps | -4.86% |
| daily turnover | 30.6% |
| cost-model cost a year | 6.13% |
| long leg / short leg excess return a year | 0.06% / -0.80% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.01 | 0.03 | -0.00 | -0.02 | 0.04 | -0.03 | 0.01 | 0.01 | -0.02 | -0.02 | 0.03 | -0.05 | -0.02 | 0.02 | 0.01 | -3.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -12.38 | 0.96 | -15.07% | 15.98% | 126.8% |
| 2 | -7.31 | 0.32 | -10.18% | 10.37% | 82.3% |
| 5 | -5.35 | -0.12 | -7.63% | 7.20% | 57.1% |
| 10 | -4.17 | -0.35 | -6.03% | 5.28% | 41.9% |
| 20 | -3.22 | -0.50 | -4.86% | 3.85% | 30.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.12 | 0.03 | -0.13 | 0.01 | -0.02 | -0.03 | -0.04 | -0.06 | 0.04 | 0.04 | -0.05 | 0.08 | -0.04 | -0.10 | 0.04 | -0.08 | -0.10 | -0.05 | 0.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.60 | 0.41 | -2.36 |
| 2013 | 0.83 | 0.29 | -2.72 |
| 2014 | 0.52 | -0.93 | -3.76 |
| 2015 | 0.40 | 0.60 | -2.06 |
| 2016 | 0.13 | -2.23 | -4.67 |
| 2017 | 0.24 | -1.04 | -4.17 |
| 2018 | 0.14 | -0.58 | -3.04 |
| 2019 | -0.34 | -0.35 | -2.99 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.11 | 0.98 |
