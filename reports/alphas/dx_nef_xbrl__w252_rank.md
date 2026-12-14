# dx_nef_xbrl__w252_rank

Net external financing: minus (TTM equity issued - repurchases + debt issued - debt repaid) / assets, averaged over w sessions (missing flows = 0 where CFO is reported) [w=252, rank].

Family D, catalogue idea CA6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.78 |
| IC t-stat (Newey-West, 10 lags) | 2.29 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, best half-life | 0.33 |
| **Sharpe, net of 5 bps/side** | **0.02** |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.02% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.32% |
| long leg / short leg excess return a year | 0.60% / -0.11% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.04 | -0.29 | 0.15 | -0.04 | -0.12 | -0.32 | 0.10 | -0.29 | 0.08 | 0.16 | 0.10 | 0.40 | 0.16 | -0.25 | 0.34 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.01 | 0.32 | -0.01% | 0.26% | 2.1% |
| 2 | 0.02 | 0.33 | 0.02% | 0.24% | 1.9% |
| 5 | 0.01 | 0.33 | 0.02% | 0.23% | 1.8% |
| 10 | 0.00 | 0.32 | 0.01% | 0.23% | 1.8% |
| 20 | -0.02 | 0.30 | -0.02% | 0.23% | 1.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.21 | 0.22 | 0.22 | 0.22 | 0.23 | 0.22 | 0.23 | 0.23 | 0.23 | 0.22 | 0.22 | 0.22 | 0.22 | 0.21 | 0.21 | 0.21 | 0.22 | 0.22 | 0.22 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.42 | -0.62 | -1.02 |
| 2013 | 0.02 | -0.50 | -0.87 |
| 2014 | 0.33 | 1.63 | 1.27 |
| 2015 | -0.17 | 0.19 | -0.10 |
| 2016 | 0.63 | 1.42 | 1.16 |
| 2017 | 0.04 | -0.85 | -1.19 |
| 2018 | 0.13 | 0.30 | -0.02 |
| 2019 | 0.28 | 0.49 | 0.22 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.27 | 0.18 |
