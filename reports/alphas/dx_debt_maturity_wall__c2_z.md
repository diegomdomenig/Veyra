# dx_debt_maturity_wall__c2_z

Debt maturity wall: minus (debt due within 12 months - cash) / market cap for firms with TTM operating income / interest expense under c; 0 for the others with a maturity table [c=2, z].

Family D, catalogue idea FN12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0062 |
| IC information ratio, annualised | -0.97 |
| IC t-stat (Newey-West, 10 lags) | -2.87 |
| years with positive IC | 25% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0019 / -0.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.35 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.12 |
| Sharpe, gross, best half-life | -0.03 |
| **Sharpe, net of 5 bps/side** | **-0.14** |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | -0.80% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year | -1.66% / 1.50% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 52% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.03 | -0.01 | 0.00 | 0.00 | -0.02 | 0.07 | 0.01 | 0.05 | 0.00 | 0.01 | -0.03 | -0.04 | -0.10 | 0.10 | 0.03 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | -0.12 | -1.69% | 0.66% | 5.3% |
| 2 | -0.19 | -0.06 | -1.09% | 0.49% | 3.9% |
| 5 | -0.16 | -0.04 | -0.95% | 0.45% | 3.6% |
| 10 | -0.15 | -0.03 | -0.85% | 0.43% | 3.4% |
| 20 | -0.14 | -0.03 | -0.80% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.62 | -0.57 | -0.55 | -0.51 | -0.52 | -0.54 | -0.51 | -0.55 | -0.55 | -0.59 | -0.56 | -0.55 | -0.56 | -0.56 | -0.55 | -0.61 | -0.60 | -0.63 | -0.66 | -0.61 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.92 | -1.33 | -1.47 |
| 2013 | -0.83 | 0.95 | 0.76 |
| 2014 | 0.29 | 0.24 | 0.11 |
| 2015 | -1.73 | -0.36 | -0.43 |
| 2016 | 0.22 | 0.52 | 0.35 |
| 2017 | -0.63 | 2.26 | 2.11 |
| 2018 | -0.06 | -0.72 | -0.87 |
| 2019 | -1.28 | -0.14 | -0.25 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.47 | -0.70 | -0.64 |
