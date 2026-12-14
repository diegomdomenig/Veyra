# dx_gov_obligation_growth__w63_rank

Federal obligation growth: log of USAspending obligations known over the last w sessions against the same window a year earlier, for firms with obligations over 10% of revenue [w=63, rank].

Family D, catalogue idea GV2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | n/a |
| IC information ratio, annualised | n/a |
| IC t-stat (Newey-West, 10 lags) | n/a |
| years with positive IC | 0% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | -0.17 |
| Sharpe, gross, best half-life | 0.18 |
| **Sharpe, net of 5 bps/side** | **-0.02** |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | -0.09% |
| daily turnover | 7.1% |
| cost-model cost a year | 2.24% |
| long leg / short leg excess return a year | 2.64% / -1.50% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 2% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.00 | 0.01 | 0.01 | -0.05 | 0.00 | 0.08 | -0.01 | 0.06 | 0.02 | -0.01 | -0.06 | 0.04 | -0.06 | 0.05 | 0.02 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.64 | -0.17 | -4.07% | 2.76% | 21.9% |
| 2 | -0.12 | 0.12 | -0.71% | 1.19% | 9.4% |
| 5 | -0.02 | 0.18 | -0.09% | 0.89% | 7.1% |
| 10 | -0.02 | 0.15 | -0.13% | 0.75% | 6.0% |
| 20 | -0.16 | -0.00 | -0.95% | 0.68% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | -0.72 | -0.89 |
| 2013 | nan | 0.47 | 0.23 |
| 2014 | nan | 0.73 | 0.46 |
| 2015 | nan | 0.35 | 0.20 |
| 2016 | nan | -0.17 | -0.35 |
| 2017 | nan | 0.52 | 0.27 |
| 2018 | nan | -0.74 | -0.91 |
| 2019 | nan | 1.57 | 1.34 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |
