# dx_debt_maturity_wall__c3_z

Debt maturity wall: minus (debt due within 12 months - cash) / market cap for firms with TTM operating income / interest expense under c; 0 for the others with a maturity table [c=3, z].

Family D, catalogue idea FN12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0036 |
| IC information ratio, annualised | -0.64 |
| IC t-stat (Newey-West, 10 lags) | -1.79 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, best half-life | -0.05 |
| **Sharpe, net of 5 bps/side** | **-0.24** |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | -0.71% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.52% |
| long leg / short leg excess return a year | -1.59% / 1.46% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 52% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.02 | 0.01 | -0.03 | 0.04 | 0.02 | 0.07 | 0.01 | 0.07 | 0.00 | -0.03 | -0.07 | -0.06 | -0.10 | 0.12 | 0.03 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | -0.18 | -1.36% | 0.52% | 4.1% |
| 2 | -0.27 | -0.06 | -0.82% | 0.39% | 3.1% |
| 5 | -0.26 | -0.06 | -0.78% | 0.36% | 2.9% |
| 10 | -0.25 | -0.05 | -0.75% | 0.34% | 2.7% |
| 20 | -0.24 | -0.05 | -0.71% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.36 | -0.34 | -0.34 | -0.28 | -0.32 | -0.34 | -0.32 | -0.34 | -0.34 | -0.35 | -0.34 | -0.32 | -0.35 | -0.35 | -0.34 | -0.34 | -0.34 | -0.35 | -0.36 | -0.34 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.36 | -2.26 | -2.48 |
| 2013 | -0.66 | 0.85 | 0.59 |
| 2014 | 0.44 | -1.26 | -1.48 |
| 2015 | -0.55 | -0.81 | -0.96 |
| 2016 | 0.39 | 0.55 | 0.34 |
| 2017 | -0.94 | 2.86 | 2.67 |
| 2018 | 0.53 | -0.79 | -1.01 |
| 2019 | -1.73 | 0.54 | 0.37 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.27 | -0.34 | -0.32 |
