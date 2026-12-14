# dx_gov_obligation_growth__w252_rank

Federal obligation growth: log of USAspending obligations known over the last w sessions against the same window a year earlier, for firms with obligations over 10% of revenue [w=252, rank].

Family D, catalogue idea GV2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | n/a |
| IC information ratio, annualised | n/a |
| IC t-stat (Newey-West, 10 lags) | n/a |
| years with positive IC | 0% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.12 |
| Sharpe, gross, best half-life | -0.03 |
| **Sharpe, net of 5 bps/side** | **-0.17** |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | -0.99% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.55% |
| long leg / short leg excess return a year | 0.69% / -0.69% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 2% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.02 | 0.01 | -0.01 | -0.01 | -0.00 | -0.07 | -0.07 | -0.06 | -0.00 | 0.02 | -0.05 | -0.02 | 0.02 | 0.04 | 0.02 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.46 | -0.12 | -2.98% | 1.97% | 15.6% |
| 2 | -0.26 | -0.07 | -1.55% | 0.90% | 7.1% |
| 5 | -0.22 | -0.06 | -1.29% | 0.71% | 5.6% |
| 10 | -0.19 | -0.04 | -1.13% | 0.63% | 5.0% |
| 20 | -0.17 | -0.03 | -0.99% | 0.59% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | 0.01 | -0.11 |
| 2013 | nan | -0.52 | -0.67 |
| 2014 | nan | 0.30 | 0.13 |
| 2015 | nan | -1.46 | -1.57 |
| 2016 | nan | 0.83 | 0.69 |
| 2017 | nan | 1.46 | 1.28 |
| 2018 | nan | 0.69 | 0.55 |
| 2019 | nan | -1.07 | -1.27 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |
