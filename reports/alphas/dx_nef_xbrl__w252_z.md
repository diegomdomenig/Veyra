# dx_nef_xbrl__w252_z

Net external financing: minus (TTM equity issued - repurchases + debt issued - debt repaid) / assets, averaged over w sessions (missing flows = 0 where CFO is reported) [w=252, z].

Family D, catalogue idea CA6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 1.33 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, best half-life | 0.21 |
| **Sharpe, net of 5 bps/side** | **-0.03** |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.42% |
| long leg / short leg excess return a year | 0.51% / -0.07% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.06 | -0.26 | 0.17 | -0.05 | -0.09 | -0.26 | 0.07 | -0.28 | 0.05 | 0.11 | 0.12 | 0.38 | 0.20 | -0.23 | 0.30 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.21 | -0.09% | 0.29% | 2.3% |
| 2 | -0.03 | 0.21 | -0.06% | 0.27% | 2.1% |
| 5 | -0.03 | 0.21 | -0.06% | 0.26% | 2.1% |
| 10 | -0.03 | 0.20 | -0.07% | 0.26% | 2.0% |
| 20 | -0.05 | 0.19 | -0.10% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.12 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.14 | 0.14 | 0.13 | 0.12 | 0.12 | 0.12 | 0.11 | 0.11 | 0.12 | 0.12 | 0.12 | 0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.24 | -0.88 | -1.16 |
| 2013 | -0.21 | -0.08 | -0.34 |
| 2014 | 0.24 | 1.59 | 1.32 |
| 2015 | -0.31 | 0.13 | -0.09 |
| 2016 | 0.57 | 1.21 | 1.01 |
| 2017 | -0.15 | -1.31 | -1.56 |
| 2018 | 0.28 | 0.49 | 0.25 |
| 2019 | 0.33 | 0.16 | -0.05 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.18 | 0.04 |
