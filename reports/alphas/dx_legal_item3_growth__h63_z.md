# dx_legal_item3_growth__h63_z

Legal proceedings growth: minus (rank of the log change in Item 3 words + rank of the change in its litigious-word share) against the previous 10-K, held h sessions [h=63, z].

Family D, catalogue idea TX3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0038 |
| IC information ratio, annualised | -0.60 |
| IC t-stat (Newey-West, 10 lags) | -1.62 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | -0.60 |
| Sharpe, gross, best half-life | -0.33 |
| **Sharpe, net of 5 bps/side** | **-0.69** |
| Sharpe, net, traded one session later | -0.61 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | -1.04% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.40% |
| long leg / short leg excess return a year | 0.20% / -0.68% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 23% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.03 | -0.06 | 0.05 | -0.01 | -0.09 | -0.05 | 0.06 | -0.01 | 0.05 | -0.01 | 0.02 | 0.09 | 0.03 | -0.08 | 0.03 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.99 | -0.60 | -4.91% | 1.68% | 13.3% |
| 2 | -0.77 | -0.37 | -1.14% | 0.34% | 2.7% |
| 5 | -0.71 | -0.34 | -1.07% | 0.31% | 2.5% |
| 10 | -0.69 | -0.33 | -1.04% | 0.30% | 2.3% |
| 20 | -0.70 | -0.34 | -1.04% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.38 | -0.33 | -0.38 | -0.42 | -0.33 | -0.25 | -0.07 | -0.04 | 0.08 | 0.06 | 0.05 | 0.03 | 0.05 | -0.19 | -0.16 | 0.01 | 0.07 | 0.21 | 0.14 | 0.10 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.38 | -0.95 | -1.33 |
| 2013 | -0.23 | -1.44 | -1.84 |
| 2014 | -0.53 | -0.80 | -1.19 |
| 2015 | -0.67 | 0.47 | 0.11 |
| 2016 | 1.48 | 0.08 | -0.27 |
| 2017 | -0.81 | 0.53 | 0.14 |
| 2018 | -0.13 | -1.26 | -1.65 |
| 2019 | -0.76 | 0.32 | 0.03 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.48 | -0.24 | -0.28 |
