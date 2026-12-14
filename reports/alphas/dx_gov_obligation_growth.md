# dx_gov_obligation_growth

Federal obligation growth: log of USAspending obligations known over the last w sessions against the same window a year earlier, for firms with obligations over 10% of revenue [w=126, rank].

Family D, catalogue idea GV2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | n/a |
| IC information ratio, annualised | n/a |
| IC t-stat (Newey-West, 10 lags) | n/a |
| years with positive IC | 0% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.33 |
| Sharpe, gross, best half-life | -0.29 |
| **Sharpe, net of 5 bps/side** | **-0.49** |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | -3.03% |
| daily turnover | 8.1% |
| cost-model cost a year | 2.73% |
| long leg / short leg excess return a year | 0.93% / -2.60% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 2% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.01 | -0.01 | 0.02 | -0.03 | -0.02 | -0.00 | -0.04 | -0.03 | 0.03 | -0.02 | -0.06 | 0.04 | -0.01 | 0.01 | 0.01 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.70 | -0.33 | -4.88% | 2.37% | 18.8% |
| 2 | -0.49 | -0.29 | -3.03% | 1.02% | 8.1% |
| 5 | -0.50 | -0.34 | -3.10% | 0.77% | 6.1% |
| 10 | -0.52 | -0.37 | -3.18% | 0.66% | 5.3% |
| 20 | -0.58 | -0.44 | -3.57% | 0.62% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | -1.19 | -1.36 |
| 2013 | nan | 1.15 | 0.92 |
| 2014 | nan | 0.40 | 0.12 |
| 2015 | nan | -1.61 | -1.76 |
| 2016 | nan | 1.24 | 1.03 |
| 2017 | nan | -0.26 | -0.54 |
| 2018 | nan | -0.46 | -0.68 |
| 2019 | nan | -0.18 | -0.43 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |
