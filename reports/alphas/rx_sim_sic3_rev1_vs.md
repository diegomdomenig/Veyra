# rx_sim_sic3_rev1_vs

SIC3 peers (top 25, baseline for the text graphs): minus vol-scaled own-minus-peer residual return of the day (peer-spread reversal).

Family B, catalogue idea B5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0080 |
| IC information ratio, annualised | 2.45 |
| IC t-stat (Newey-West, 10 lags) | 5.28 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.23 |
| Sharpe, gross, best half-life | 0.94 |
| **Sharpe, net of 5 bps/side** | **-0.65** |
| Sharpe, net, traded one session later | -0.92 |
| Sharpe, net of the cost model ($100M) | -1.27 |
| annual return, net of 5 bps | -1.60% |
| daily turnover | 29.2% |
| cost-model cost a year | 5.21% |
| long leg / short leg excess return a year | 1.50% / 0.84% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 89% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.30 | 0.02 | -0.11 | -0.04 | 0.11 | -0.47 | -0.49 | -0.19 | -0.13 | 0.16 | 0.28 | 0.16 | 0.26 | -0.10 | 0.55 | -1.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.25 | 1.23 | -14.81% | 16.77% | 133.1% |
| 2 | -3.37 | 1.62 | -6.94% | 10.03% | 79.6% |
| 5 | -1.70 | 1.65 | -3.65% | 6.92% | 54.9% |
| 10 | -0.95 | 1.41 | -2.14% | 5.07% | 40.2% |
| 20 | -0.65 | 0.94 | -1.60% | 3.68% | 29.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.80 | 0.09 | 0.05 | 0.06 | -0.11 | 0.03 | 0.12 | 0.09 | 0.04 | -0.01 | 0.04 | 0.24 | -0.02 | -0.08 | -0.14 | -0.13 | 0.05 | 0.15 | -0.11 | 0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.48 | 2.23 | 0.48 |
| 2013 | 1.04 | 1.96 | -0.25 |
| 2014 | 1.38 | -0.30 | -1.75 |
| 2015 | 1.04 | -0.36 | -1.65 |
| 2016 | 0.40 | 2.84 | 1.17 |
| 2017 | 0.41 | 0.86 | -0.96 |
| 2018 | 0.73 | -0.01 | -1.46 |
| 2019 | 0.89 | 1.20 | -0.28 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | 0.73 | 1.15 |
