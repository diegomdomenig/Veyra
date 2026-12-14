# dx_nef_xbrl__w63_z

Net external financing: minus (TTM equity issued - repurchases + debt issued - debt repaid) / assets, averaged over w sessions (missing flows = 0 where CFO is reported) [w=63, z].

Family D, catalogue idea CA6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.82 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, best half-life | 0.22 |
| **Sharpe, net of 5 bps/side** | **-0.03** |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | -0.07% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.45% |
| long leg / short leg excess return a year | 0.50% / -0.04% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.07 | -0.25 | 0.15 | -0.05 | -0.10 | -0.27 | 0.06 | -0.26 | 0.05 | 0.10 | 0.10 | 0.38 | 0.18 | -0.18 | 0.26 | 0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.23 | -0.08% | 0.31% | 2.5% |
| 2 | -0.03 | 0.22 | -0.07% | 0.29% | 2.3% |
| 5 | -0.03 | 0.22 | -0.07% | 0.28% | 2.2% |
| 10 | -0.04 | 0.21 | -0.08% | 0.27% | 2.2% |
| 20 | -0.04 | 0.21 | -0.07% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.08 | 0.08 | 0.08 | 0.08 | 0.09 | 0.09 | 0.09 | 0.10 | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 | 0.08 | 0.08 | 0.09 | 0.09 | 0.09 | 0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.13 | -0.33 | -0.63 |
| 2013 | -0.17 | -0.03 | -0.33 |
| 2014 | 0.19 | 1.31 | 1.02 |
| 2015 | -0.29 | 0.67 | 0.44 |
| 2016 | 0.47 | 0.59 | 0.38 |
| 2017 | -0.20 | -2.25 | -2.54 |
| 2018 | 0.18 | 0.84 | 0.59 |
| 2019 | 0.26 | 0.52 | 0.28 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.23 | -0.03 |
