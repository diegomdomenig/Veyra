# dx_congress_cluster__w120_rank

Congress cluster: net number of member-days with reported purchases minus sales of the stock (periodic transaction reports, dated the session after filing) over w sessions; no leadership weight (no committee/leadership table) [w=120, rank].

Family D, catalogue idea GV5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.26 |
| IC t-stat (Newey-West, 10 lags) | -0.62 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, best half-life | 0.09 |
| **Sharpe, net of 5 bps/side** | **-0.30** |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | -0.30% |
| daily turnover | 1.8% |
| cost-model cost a year | 0.23% |
| long leg / short leg excess return a year | 0.50% / -0.41% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 70% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.05 | -0.08 | -0.08 | 0.03 | 0.11 | -0.10 | -0.02 | 0.01 | -0.04 | 0.02 | 0.03 | 0.08 | 0.02 | -0.02 | 0.05 | -0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.52 | 0.08 | -0.54% | 0.44% | 3.5% |
| 2 | -0.42 | 0.07 | -0.43% | 0.33% | 2.6% |
| 5 | -0.39 | 0.06 | -0.40% | 0.29% | 2.3% |
| 10 | -0.35 | 0.07 | -0.36% | 0.25% | 2.0% |
| 20 | -0.30 | 0.09 | -0.30% | 0.23% | 1.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.06 | -0.03 | -0.04 | -0.06 | -0.07 | -0.07 | -0.08 | -0.06 | -0.06 | -0.04 | -0.03 | -0.03 | -0.04 | -0.02 | -0.01 | -0.03 | 0.00 | 0.01 | 0.00 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | n/a | n/a |
| 2013 | nan | n/a | n/a |
| 2014 | -0.02 | -0.68 | -1.08 |
| 2015 | 0.11 | 0.60 | 0.10 |
| 2016 | 0.16 | 0.40 | 0.03 |
| 2017 | -0.26 | 0.11 | -0.47 |
| 2018 | -0.27 | -0.64 | -1.11 |
| 2019 | -0.06 | 0.60 | 0.12 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | -0.01 | -0.04 |
