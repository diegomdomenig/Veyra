# dx_debt_maturity_wall__c3_z

Debt maturity wall: minus (debt due within 12 months - cash) / market cap for firms with TTM operating income / interest expense under c; 0 for the others with a maturity table [c=3, z].

Family D, catalogue idea FN12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0048 |
| IC information ratio, annualised | -0.85 |
| IC t-stat (Newey-West, 10 lags) | -2.37 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | 0.0074 / 1.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.21 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, best half-life | 0.01 |
| **Sharpe, net of 5 bps/side** | **-0.15** |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | -0.64% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year | -1.55% / 1.60% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 52% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.04 | -0.02 | -0.01 | 0.04 | -0.01 | 0.10 | 0.01 | 0.06 | 0.02 | -0.01 | -0.08 | -0.09 | -0.10 | 0.12 | 0.04 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.26 | -0.08 | -1.22% | 0.60% | 4.8% |
| 2 | -0.15 | 0.01 | -0.64% | 0.44% | 3.5% |
| 5 | -0.15 | -0.00 | -0.65% | 0.40% | 3.1% |
| 10 | -0.16 | -0.01 | -0.67% | 0.37% | 3.0% |
| 20 | -0.17 | -0.02 | -0.71% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.48 | -0.45 | -0.44 | -0.37 | -0.42 | -0.44 | -0.40 | -0.44 | -0.44 | -0.43 | -0.41 | -0.40 | -0.42 | -0.41 | -0.42 | -0.42 | -0.42 | -0.43 | -0.46 | -0.44 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.70 | -2.06 | -2.27 |
| 2013 | -0.63 | 1.25 | 0.98 |
| 2014 | 0.19 | -0.24 | -0.41 |
| 2015 | -1.20 | -0.47 | -0.58 |
| 2016 | 0.45 | 0.60 | 0.37 |
| 2017 | -0.76 | 2.64 | 2.46 |
| 2018 | 0.41 | -0.98 | -1.18 |
| 2019 | -1.60 | 0.53 | 0.38 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.36 | -0.47 | -0.39 |
