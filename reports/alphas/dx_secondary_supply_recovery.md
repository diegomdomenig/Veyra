# dx_secondary_supply_recovery

Long for 5 sessions after a share offering becomes public (EDGAR offering / resale prospectus, no note programmes), sized by the day-0 fall against the industry [h=5, rank].

Family D, catalogue idea F10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.11 |
| IC t-stat (Newey-West, 10 lags) | -0.30 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0024 / 0.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.93 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.33 |
| Sharpe, gross, best half-life | -0.25 |
| **Sharpe, net of 5 bps/side** | **-0.91** |
| Sharpe, net, traded one session later | -0.89 |
| Sharpe, net of the cost model ($100M) | -1.08 |
| annual return, net of 5 bps | -1.49% |
| daily turnover | 6.6% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year | -0.16% / -0.26% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.08 | 0.01 | -0.06 | 0.01 | 0.04 | 0.02 | -0.09 | -0.02 | 0.04 | 0.04 | 0.05 | -0.07 | 0.10 | -0.01 | 0.04 | -1.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.07 | -0.33 | -7.87% | 6.39% | 50.7% |
| 2 | -1.54 | -0.19 | -4.30% | 3.52% | 27.9% |
| 5 | -1.25 | -0.16 | -2.71% | 2.11% | 16.7% |
| 10 | -1.11 | -0.24 | -2.01% | 1.32% | 10.5% |
| 20 | -0.91 | -0.25 | -1.49% | 0.83% | 6.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | 0.15 | -0.03 | 0.01 | 0.03 | -0.18 | -0.07 | -0.26 | -0.38 | -0.42 | -0.19 | -0.06 | -0.04 | -0.14 | -0.06 | -0.02 | -0.07 | -0.13 | -0.10 | -0.15 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.15 | 1.79 | 0.99 |
| 2013 | 0.15 | -2.00 | -2.82 |
| 2014 | -0.21 | -1.20 | -1.84 |
| 2015 | -1.00 | -0.53 | -1.15 |
| 2016 | 2.10 | -0.06 | -0.57 |
| 2017 | -0.11 | -0.41 | -1.15 |
| 2018 | -1.20 | -0.50 | -1.11 |
| 2019 | -0.47 | 0.87 | 0.13 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | 0.09 | 0.03 |
