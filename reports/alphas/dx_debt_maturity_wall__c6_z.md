# dx_debt_maturity_wall__c6_z

Debt maturity wall: minus (debt due within 12 months - cash) / market cap for firms with TTM operating income / interest expense under c; 0 for the others with a maturity table [c=6, z].

Family D, catalogue idea FN12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.32 |
| IC t-stat (Newey-West, 10 lags) | -0.89 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | -0.17 |
| Sharpe, gross, best half-life | -0.08 |
| **Sharpe, net of 5 bps/side** | **-0.32** |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | -0.77% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.45% |
| long leg / short leg excess return a year | -1.18% / 0.96% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 51% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.00 | 0.03 | -0.04 | 0.03 | 0.02 | 0.06 | -0.01 | 0.05 | 0.03 | -0.06 | -0.04 | -0.10 | -0.08 | 0.10 | 0.03 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.47 | -0.17 | -1.14% | 0.49% | 3.9% |
| 2 | -0.33 | -0.07 | -0.79% | 0.36% | 2.9% |
| 5 | -0.32 | -0.08 | -0.77% | 0.33% | 2.7% |
| 10 | -0.32 | -0.08 | -0.77% | 0.32% | 2.5% |
| 20 | -0.34 | -0.11 | -0.82% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.14 | -0.15 | -0.12 | -0.14 | -0.16 | -0.14 | -0.15 | -0.14 | -0.16 | -0.19 | -0.22 | -0.23 | -0.26 | -0.26 | -0.28 | -0.28 | -0.27 | -0.31 | -0.29 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.05 | -1.99 | -2.24 |
| 2013 | -0.44 | 1.21 | 0.92 |
| 2014 | -0.22 | -1.43 | -1.69 |
| 2015 | 0.17 | -2.26 | -2.49 |
| 2016 | 0.61 | 0.48 | 0.26 |
| 2017 | -0.59 | 2.93 | 2.68 |
| 2018 | 0.29 | 0.12 | -0.13 |
| 2019 | -1.15 | 0.63 | 0.45 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | -0.20 | -0.08 |
