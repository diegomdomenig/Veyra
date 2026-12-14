# dx_gov_obligation_growth__w126_z

Federal obligation growth: log of USAspending obligations known over the last w sessions against the same window a year earlier, for firms with obligations over 10% of revenue [w=126, z].

Family D, catalogue idea GV2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | n/a |
| IC information ratio, annualised | n/a |
| IC t-stat (Newey-West, 10 lags) | n/a |
| years with positive IC | 0% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.48 |
| Sharpe, gross, best half-life | -0.38 |
| **Sharpe, net of 5 bps/side** | **-0.54** |
| Sharpe, net, traded one session later | -0.59 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | -3.70% |
| daily turnover | 6.9% |
| cost-model cost a year | 2.53% |
| long leg / short leg excess return a year | -0.31% / -2.19% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 2% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.00 | 0.00 | 0.01 | -0.03 | -0.00 | -0.01 | -0.05 | -0.02 | 0.02 | -0.00 | -0.06 | 0.02 | -0.01 | 0.03 | 0.01 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.72 | -0.48 | -5.83% | 1.74% | 13.8% |
| 2 | -0.54 | -0.38 | -3.70% | 0.87% | 6.9% |
| 5 | -0.55 | -0.42 | -3.85% | 0.72% | 5.7% |
| 10 | -0.57 | -0.44 | -3.94% | 0.65% | 5.2% |
| 20 | -0.61 | -0.48 | -4.12% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | -1.35 | -1.49 |
| 2013 | nan | 0.19 | -0.00 |
| 2014 | nan | 0.51 | 0.30 |
| 2015 | nan | -1.68 | -1.79 |
| 2016 | nan | 1.17 | 0.98 |
| 2017 | nan | 0.01 | -0.21 |
| 2018 | nan | -0.68 | -0.87 |
| 2019 | nan | 0.36 | 0.15 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |
