# dx_gov_obligation_growth__w252_z

Federal obligation growth: log of USAspending obligations known over the last w sessions against the same window a year earlier, for firms with obligations over 10% of revenue [w=252, z].

Family D, catalogue idea GV2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | n/a |
| IC information ratio, annualised | n/a |
| IC t-stat (Newey-West, 10 lags) | n/a |
| years with positive IC | 0% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.25 |
| Sharpe, gross, best half-life | -0.03 |
| **Sharpe, net of 5 bps/side** | **-0.15** |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | -1.07% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.86% |
| long leg / short leg excess return a year | 0.96% / -0.99% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 2% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.00 | 0.01 | 0.01 | -0.02 | -0.01 | -0.05 | -0.07 | -0.05 | 0.02 | 0.03 | -0.05 | -0.01 | 0.01 | 0.04 | 0.02 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.45 | -0.25 | -4.00% | 1.56% | 12.4% |
| 2 | -0.32 | -0.17 | -2.31% | 0.81% | 6.4% |
| 5 | -0.27 | -0.14 | -1.94% | 0.70% | 5.5% |
| 10 | -0.21 | -0.09 | -1.54% | 0.64% | 5.1% |
| 20 | -0.15 | -0.03 | -1.07% | 0.62% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | -0.07 | -0.19 |
| 2013 | nan | -0.90 | -1.05 |
| 2014 | nan | 0.20 | 0.04 |
| 2015 | nan | -1.24 | -1.32 |
| 2016 | nan | 1.27 | 1.15 |
| 2017 | nan | 0.61 | 0.43 |
| 2018 | nan | 1.12 | 1.01 |
| 2019 | nan | -0.76 | -0.95 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |
