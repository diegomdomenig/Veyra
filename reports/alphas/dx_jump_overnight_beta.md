# dx_jump_overnight_beta

Jump beta: 5-minute beta on SPY over SPY jump buckets (to 15:30) in the last W sessions [W=252, rank].

Family D, catalogue idea M3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.37 |
| IC t-stat (Newey-West, 10 lags) | -1.17 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.53 |
| Sharpe, gross, best half-life | -0.39 |
| **Sharpe, net of 5 bps/side** | **-0.71** |
| Sharpe, net, traded one session later | -0.65 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | -1.23% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.43% |
| long leg / short leg excess return a year | -0.46% / -0.25% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 97% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.14 | 0.14 | -0.09 | -0.01 | 0.22 | 0.10 | -0.04 | 0.14 | -0.19 | -0.17 | -0.03 | -0.08 | -0.11 | 0.13 | 0.15 | -0.92 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.07 | -0.53 | -1.92% | 0.72% | 5.8% |
| 2 | -0.95 | -0.56 | -1.70% | 0.46% | 3.6% |
| 5 | -0.88 | -0.53 | -1.56% | 0.38% | 3.0% |
| 10 | -0.81 | -0.48 | -1.41% | 0.33% | 2.6% |
| 20 | -0.71 | -0.39 | -1.23% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.13 | -0.13 | -0.13 | -0.15 | -0.14 | -0.13 | -0.15 | -0.13 | -0.13 | -0.14 | -0.14 | -0.12 | -0.12 | -0.11 | -0.10 | -0.09 | -0.10 | -0.11 | -0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.34 | 0.68 | 0.28 |
| 2013 | -0.31 | -0.70 | -1.08 |
| 2014 | 0.07 | 0.11 | -0.24 |
| 2015 | -0.08 | -0.25 | -0.57 |
| 2016 | -0.51 | -1.70 | -1.98 |
| 2017 | 0.03 | -0.62 | -0.91 |
| 2018 | 0.31 | 0.84 | 0.59 |
| 2019 | -0.15 | -1.54 | -1.89 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.49 | -0.19 | 0.27 |
