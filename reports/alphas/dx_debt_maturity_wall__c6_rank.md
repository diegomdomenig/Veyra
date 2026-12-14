# dx_debt_maturity_wall__c6_rank

Debt maturity wall: minus (debt due within 12 months - cash) / market cap for firms with TTM operating income / interest expense under c; 0 for the others with a maturity table [c=6, rank].

Family D, catalogue idea FN12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.43 |
| IC t-stat (Newey-West, 10 lags) | -1.22 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.31 |
| Sharpe, gross, best half-life | -0.21 |
| **Sharpe, net of 5 bps/side** | **-0.49** |
| Sharpe, net, traded one session later | -0.43 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | -1.04% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.47% |
| long leg / short leg excess return a year | -0.89% / 0.44% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 51% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.04 | 0.04 | -0.04 | 0.03 | 0.06 | 0.02 | -0.03 | 0.03 | 0.03 | -0.05 | -0.02 | -0.08 | -0.07 | 0.07 | 0.03 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.62 | -0.31 | -1.35% | 0.42% | 3.4% |
| 2 | -0.49 | -0.21 | -1.04% | 0.34% | 2.7% |
| 5 | -0.50 | -0.23 | -1.05% | 0.32% | 2.5% |
| 10 | -0.51 | -0.25 | -1.07% | 0.30% | 2.4% |
| 20 | -0.51 | -0.25 | -1.07% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.19 | -0.19 | -0.17 | -0.19 | -0.19 | -0.18 | -0.20 | -0.20 | -0.23 | -0.26 | -0.26 | -0.27 | -0.29 | -0.28 | -0.28 | -0.29 | -0.28 | -0.30 | -0.28 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.03 | -2.32 | -2.61 |
| 2013 | -0.20 | 0.28 | -0.08 |
| 2014 | -0.54 | -1.69 | -1.99 |
| 2015 | -0.35 | -2.53 | -2.79 |
| 2016 | 0.53 | 0.99 | 0.75 |
| 2017 | -0.17 | 3.33 | 3.04 |
| 2018 | 0.25 | 0.17 | -0.12 |
| 2019 | -1.03 | 0.54 | 0.26 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | -0.24 | -0.11 |
