# dx_bac_smax__w630_rank

Minus the correlation of 3-session returns with the market's over W sessions (betting against correlation) [W=630, rank].

Family D, catalogue idea V6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.02 |
| IC t-stat (Newey-West, 10 lags) | 0.04 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, best half-life | 0.33 |
| **Sharpe, net of 5 bps/side** | **0.12** |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 0.31% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.37% |
| long leg / short leg excess return a year | 0.93% / -0.05% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.16 | 0.39 | -0.20 | 0.10 | 0.28 | 0.43 | 0.03 | 0.29 | -0.18 | -0.26 | -0.32 | -0.40 | -0.40 | 0.23 | 0.60 | 0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.22 | -0.28% | 0.59% | 4.6% |
| 2 | -0.03 | 0.22 | -0.07% | 0.37% | 3.0% |
| 5 | 0.02 | 0.24 | 0.05% | 0.32% | 2.5% |
| 10 | 0.07 | 0.28 | 0.17% | 0.30% | 2.3% |
| 20 | 0.12 | 0.33 | 0.31% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.00 | -0.02 | -0.03 | -0.03 | -0.02 | -0.03 | -0.02 | -0.02 | -0.02 | -0.01 | -0.01 | -0.01 | 0.00 | 0.00 | -0.01 | -0.00 | 0.00 | -0.01 | -0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.51 | -0.15 | -0.44 |
| 2013 | -0.50 | 0.67 | 0.31 |
| 2014 | 0.50 | 1.25 | 1.04 |
| 2015 | 0.53 | 0.61 | 0.41 |
| 2016 | -1.00 | -1.41 | -1.58 |
| 2017 | -0.07 | 0.20 | -0.06 |
| 2018 | 1.13 | 2.04 | 1.81 |
| 2019 | -0.02 | 0.16 | 0.00 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.32 | 0.04 | 0.32 |
