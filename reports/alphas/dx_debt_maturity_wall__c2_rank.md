# dx_debt_maturity_wall__c2_rank

Debt maturity wall: minus (debt due within 12 months - cash) / market cap for firms with TTM operating income / interest expense under c; 0 for the others with a maturity table [c=2, rank].

Family D, catalogue idea FN12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0050 |
| IC information ratio, annualised | -0.83 |
| IC t-stat (Newey-West, 10 lags) | -2.42 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, best half-life | 0.10 |
| **Sharpe, net of 5 bps/side** | **-0.07** |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.16 |
| annual return, net of 5 bps | -0.26% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year | -1.00% / 1.37% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 52% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.03 | 0.01 | -0.00 | 0.02 | 0.01 | 0.04 | 0.01 | 0.07 | 0.00 | -0.00 | -0.03 | -0.02 | -0.12 | 0.06 | 0.02 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.22 | -0.02 | -0.90% | 0.58% | 4.6% |
| 2 | -0.17 | 0.02 | -0.63% | 0.44% | 3.5% |
| 5 | -0.14 | 0.03 | -0.54% | 0.41% | 3.3% |
| 10 | -0.12 | 0.05 | -0.46% | 0.39% | 3.1% |
| 20 | -0.07 | 0.10 | -0.26% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.50 | -0.46 | -0.45 | -0.39 | -0.39 | -0.38 | -0.38 | -0.41 | -0.39 | -0.43 | -0.40 | -0.37 | -0.40 | -0.42 | -0.40 | -0.43 | -0.46 | -0.49 | -0.51 | -0.48 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.13 | -1.67 | -1.85 |
| 2013 | -0.92 | 0.56 | 0.35 |
| 2014 | 0.17 | -0.53 | -0.72 |
| 2015 | -0.66 | -0.19 | -0.32 |
| 2016 | 0.29 | 0.41 | 0.23 |
| 2017 | -0.70 | 2.96 | 2.79 |
| 2018 | -0.06 | 0.16 | -0.03 |
| 2019 | -0.96 | -0.23 | -0.37 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.29 | -0.44 | -0.68 |
