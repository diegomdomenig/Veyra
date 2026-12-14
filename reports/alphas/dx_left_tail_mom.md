# dx_left_tail_mom

Expected shortfall (mean of the worst 5% daily log returns) over the last W sessions (left-tail momentum) [W=252, rank].

Family D, catalogue idea V1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.65 |
| IC t-stat (Newey-West, 10 lags) | 1.79 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, best half-life | 0.40 |
| **Sharpe, net of 5 bps/side** | **0.04** |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.03 |
| annual return, net of 5 bps | 0.07% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.54% |
| long leg / short leg excess return a year | 0.50% / 0.14% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.10 | -0.25 | 0.14 | -0.15 | -0.25 | 0.20 | 0.04 | -0.01 | 0.36 | 0.07 | 0.08 | 0.03 | 0.10 | -0.17 | 0.37 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 0.42 | -0.28% | 0.81% | 6.4% |
| 2 | 0.02 | 0.43 | 0.04% | 0.50% | 4.0% |
| 5 | 0.04 | 0.40 | 0.07% | 0.41% | 3.3% |
| 10 | 0.03 | 0.37 | 0.05% | 0.37% | 2.9% |
| 20 | 0.02 | 0.35 | 0.03% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.25 | 0.26 | 0.26 | 0.27 | 0.28 | 0.27 | 0.27 | 0.26 | 0.26 | 0.27 | 0.26 | 0.27 | 0.26 | 0.24 | 0.23 | 0.23 | 0.23 | 0.24 | 0.23 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.38 | -0.22 | -0.59 |
| 2013 | 0.37 | -0.42 | -0.86 |
| 2014 | 0.04 | 0.02 | -0.38 |
| 2015 | 1.08 | 2.11 | 1.76 |
| 2016 | -0.14 | 0.45 | 0.16 |
| 2017 | -0.04 | 0.73 | 0.31 |
| 2018 | 0.08 | 0.36 | -0.00 |
| 2019 | 0.15 | -0.04 | -0.39 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.42 | 0.16 |
