# dx_legal_item3_growth__h126_z

Legal proceedings growth: minus (rank of the log change in Item 3 words + rank of the change in its litigious-word share) against the previous 10-K, held h sessions [h=126, z].

Family D, catalogue idea TX3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0039 |
| IC information ratio, annualised | -0.89 |
| IC t-stat (Newey-West, 10 lags) | -2.53 |
| years with positive IC | 0% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.66 |
| Sharpe, gross, best half-life | -0.39 |
| **Sharpe, net of 5 bps/side** | **-0.75** |
| Sharpe, net, traded one session later | -0.68 |
| Sharpe, net of the cost model ($100M) | -0.82 |
| annual return, net of 5 bps | -1.11% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.39% |
| long leg / short leg excess return a year | 0.12% / -0.70% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 45% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.03 | -0.06 | 0.05 | 0.00 | -0.10 | -0.10 | 0.06 | -0.02 | 0.06 | 0.01 | 0.03 | 0.11 | 0.05 | -0.10 | 0.05 | -0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.03 | -0.66 | -3.33% | 0.94% | 7.5% |
| 2 | -0.81 | -0.42 | -1.21% | 0.34% | 2.7% |
| 5 | -0.77 | -0.40 | -1.16% | 0.31% | 2.5% |
| 10 | -0.75 | -0.39 | -1.13% | 0.30% | 2.3% |
| 20 | -0.75 | -0.39 | -1.11% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.39 | -0.40 | -0.38 | -0.35 | -0.30 | -0.27 | -0.25 | -0.24 | -0.23 | -0.21 | -0.20 | -0.22 | -0.25 | -0.25 | -0.23 | -0.23 | -0.22 | -0.24 | -0.26 | -0.25 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.70 | -1.08 | -1.45 |
| 2013 | -0.62 | -1.29 | -1.69 |
| 2014 | -0.69 | -1.08 | -1.46 |
| 2015 | -0.14 | 0.04 | -0.31 |
| 2016 | -0.30 | 0.09 | -0.24 |
| 2017 | -0.07 | 0.42 | 0.05 |
| 2018 | -0.15 | -1.12 | -1.49 |
| 2019 | -0.44 | 0.44 | 0.14 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.29 | -0.28 | -0.13 |
