# dx_secondary_supply_recovery__h10_z

Long for 10 sessions after a share offering becomes public (EDGAR offering / resale prospectus, no note programmes), sized by the day-0 fall against the industry [h=10, z].

Family D, catalogue idea F10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.19 |
| IC t-stat (Newey-West, 10 lags) | -0.54 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0014 / -0.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.60 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.21 |
| Sharpe, gross, best half-life | -0.11 |
| **Sharpe, net of 5 bps/side** | **-0.57** |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -0.70 |
| annual return, net of 5 bps | -1.21% |
| daily turnover | 5.8% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year | 0.24% / -0.49% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.05 | 0.07 | -0.08 | 0.01 | 0.05 | 0.08 | -0.09 | 0.01 | 0.04 | 0.03 | 0.02 | -0.12 | 0.05 | 0.04 | 0.05 | -0.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.29 | -0.21 | -5.11% | 4.02% | 31.9% |
| 2 | -0.89 | -0.09 | -2.96% | 2.42% | 19.2% |
| 5 | -0.79 | -0.12 | -2.23% | 1.64% | 13.0% |
| 10 | -0.68 | -0.12 | -1.64% | 1.11% | 8.8% |
| 20 | -0.57 | -0.11 | -1.21% | 0.73% | 5.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | 0.01 | -0.10 | -0.10 | -0.22 | -0.30 | -0.27 | -0.26 | -0.45 | -0.29 | -0.18 | -0.21 | -0.06 | 0.08 | 0.11 | -0.03 | -0.02 | -0.20 | -0.15 | -0.15 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.05 | 2.44 | 1.88 |
| 2013 | 0.31 | -1.77 | -2.38 |
| 2014 | -0.61 | -1.88 | -2.43 |
| 2015 | -0.81 | -0.37 | -0.83 |
| 2016 | 1.18 | -0.11 | -0.46 |
| 2017 | -0.17 | -0.01 | -0.49 |
| 2018 | -0.49 | -0.27 | -0.65 |
| 2019 | -0.40 | 1.00 | 0.48 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | -0.12 | 0.03 |
