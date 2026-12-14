# dx_debt_maturity_wall__c6_z

Debt maturity wall: minus (debt due within 12 months - cash) / market cap for firms with TTM operating income / interest expense under c; 0 for the others with a maturity table [c=6, z].

Family D, catalogue idea FN12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0022 |
| IC information ratio, annualised | -0.45 |
| IC t-stat (Newey-West, 10 lags) | -1.22 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 90% |
| event IC (scored names only), mean / t-stat | 0.0036 / 1.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.36 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.13 |
| Sharpe, gross, best half-life | -0.08 |
| **Sharpe, net of 5 bps/side** | **-0.29** |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | -0.91% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.66% |
| long leg / short leg excess return a year | -1.05% / 0.77% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 51% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.02 | 0.01 | -0.02 | 0.03 | -0.01 | 0.10 | -0.01 | 0.05 | 0.03 | -0.03 | -0.07 | -0.11 | -0.10 | 0.11 | 0.04 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.37 | -0.13 | -1.22% | 0.54% | 4.3% |
| 2 | -0.29 | -0.08 | -0.91% | 0.40% | 3.1% |
| 5 | -0.31 | -0.12 | -0.97% | 0.36% | 2.9% |
| 10 | -0.33 | -0.14 | -1.00% | 0.34% | 2.7% |
| 20 | -0.35 | -0.16 | -1.05% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.22 | -0.20 | -0.19 | -0.16 | -0.19 | -0.22 | -0.18 | -0.20 | -0.21 | -0.21 | -0.23 | -0.26 | -0.28 | -0.30 | -0.31 | -0.34 | -0.34 | -0.34 | -0.37 | -0.35 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.03 | -1.86 | -2.11 |
| 2013 | -0.47 | 1.34 | 1.04 |
| 2014 | -0.21 | -1.16 | -1.41 |
| 2015 | -0.32 | -1.12 | -1.27 |
| 2016 | 0.59 | 0.49 | 0.25 |
| 2017 | -0.51 | 2.51 | 2.28 |
| 2018 | 0.30 | -0.51 | -0.75 |
| 2019 | -1.13 | 0.74 | 0.56 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.26 | -0.11 |
