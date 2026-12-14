# dx_secondary_supply_recovery__h3_rank

Long for 3 sessions after a share offering becomes public (EDGAR offering / resale prospectus, no note programmes), sized by the day-0 fall against the industry [h=3, rank].

Family D, catalogue idea F10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -0.36 |
| IC t-stat (Newey-West, 10 lags) | -0.93 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.23 |
| Sharpe, gross, best half-life | -0.32 |
| **Sharpe, net of 5 bps/side** | **-1.03** |
| Sharpe, net, traded one session later | -0.96 |
| Sharpe, net of the cost model ($100M) | -1.25 |
| annual return, net of 5 bps | -1.68% |
| daily turnover | 7.2% |
| cost-model cost a year | 1.28% |
| long leg / short leg excess return a year | -0.22% / -0.32% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.07 | 0.00 | -0.06 | 0.00 | 0.04 | 0.02 | -0.09 | -0.02 | 0.04 | 0.04 | 0.04 | -0.07 | 0.10 | -0.02 | 0.04 | -1.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.26 | -0.23 | -10.63% | 9.31% | 73.9% |
| 2 | -1.81 | -0.28 | -5.60% | 4.49% | 35.6% |
| 5 | -1.45 | -0.23 | -3.26% | 2.49% | 19.8% |
| 10 | -1.25 | -0.30 | -2.30% | 1.50% | 11.9% |
| 20 | -1.03 | -0.32 | -1.68% | 0.91% | 7.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | 0.05 | 0.07 | 0.15 | -0.05 | -0.11 | -0.00 | -0.30 | -0.27 | -0.06 | -0.17 | -0.56 | -0.34 | 0.01 | 0.20 | 0.13 | 0.03 | -0.22 | -0.29 | -0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.29 | 1.57 | 0.71 |
| 2013 | 0.40 | -2.25 | -3.13 |
| 2014 | -0.47 | -1.25 | -1.94 |
| 2015 | -1.22 | -0.43 | -1.09 |
| 2016 | 2.26 | -0.05 | -0.62 |
| 2017 | -0.28 | -0.66 | -1.45 |
| 2018 | -0.73 | -0.58 | -1.24 |
| 2019 | -1.61 | 0.97 | 0.20 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.46 | -0.06 | -0.12 |
