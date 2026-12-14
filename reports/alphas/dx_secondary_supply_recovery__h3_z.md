# dx_secondary_supply_recovery__h3_z

Long for 3 sessions after a share offering becomes public (EDGAR offering / resale prospectus, no note programmes), sized by the day-0 fall against the industry [h=3, z].

Family D, catalogue idea F10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.07 |
| IC t-stat (Newey-West, 10 lags) | 0.09 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, best half-life | -0.24 |
| **Sharpe, net of 5 bps/side** | **-0.66** |
| Sharpe, net, traded one session later | -0.58 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | -0.95% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.50% |
| long leg / short leg excess return a year | -0.06% / -0.29% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 15% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.01 | -0.06 | -0.02 | 0.01 | -0.03 | -0.01 | -0.06 | -0.02 | 0.00 | 0.05 | 0.04 | -0.00 | 0.14 | -0.07 | 0.04 | -0.84 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.74 | 0.14 | -1.98% | 2.10% | 16.6% |
| 2 | -0.72 | -0.12 | -1.43% | 0.95% | 7.6% |
| 5 | -0.69 | -0.17 | -1.13% | 0.59% | 4.7% |
| 10 | -0.68 | -0.22 | -1.02% | 0.43% | 3.4% |
| 20 | -0.66 | -0.24 | -0.95% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.72 | 0.75 | -0.18 | 0.09 | 0.56 | -0.55 | -1.28 | -0.98 | -0.47 | -0.29 | 0.77 | -0.33 | -0.36 | -0.08 | -0.12 | -0.00 | 0.09 | -0.55 | -0.31 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.14 | 0.64 | 0.14 |
| 2013 | 2.49 | 0.34 | -0.07 |
| 2014 | 0.85 | -1.59 | -1.98 |
| 2015 | 0.34 | 0.83 | 0.35 |
| 2016 | 1.25 | -0.18 | -0.54 |
| 2017 | -2.08 | -2.52 | -3.00 |
| 2018 | 0.03 | -0.59 | -1.02 |
| 2019 | -0.78 | 0.69 | 0.34 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.57 | -0.30 | 0.20 |
