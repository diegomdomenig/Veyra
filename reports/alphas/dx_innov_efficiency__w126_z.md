# dx_innov_efficiency__w126_z

Innovation efficiency: patent grants over the last w sessions (annualised) per $M of R&D capital (5 years of TTM R&D, 20% a year depreciation) [w=126, z].

Family D, catalogue idea PT1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.44 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | -0.19 |
| Sharpe, gross, best half-life | -0.19 |
| **Sharpe, net of 5 bps/side** | **-0.47** |
| Sharpe, net, traded one session later | -0.55 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -1.13% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year | 0.58% / -1.04% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 35% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.02 | -0.10 | -0.01 | -0.08 | 0.03 | -0.08 | 0.02 | -0.09 | 0.03 | 0.03 | 0.05 | 0.12 | 0.02 | -0.05 | 0.04 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.47 | -0.19 | -1.13% | 0.41% | 3.3% |
| 2 | -0.54 | -0.30 | -1.26% | 0.31% | 2.4% |
| 5 | -0.56 | -0.33 | -1.30% | 0.28% | 2.2% |
| 10 | -0.57 | -0.35 | -1.33% | 0.27% | 2.1% |
| 20 | -0.58 | -0.36 | -1.35% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.03 | 0.04 | 0.04 | 0.07 | 0.06 | 0.05 | 0.06 | 0.06 | 0.05 | 0.06 | 0.05 | 0.05 | 0.04 | 0.05 | 0.06 | 0.07 | 0.07 | 0.08 | 0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.15 | -0.58 | -0.87 |
| 2013 | 0.01 | 0.18 | -0.10 |
| 2014 | 0.40 | -0.89 | -1.18 |
| 2015 | -0.38 | -0.91 | -1.17 |
| 2016 | 0.03 | -0.15 | -0.40 |
| 2017 | 0.27 | 0.05 | -0.22 |
| 2018 | -0.08 | -0.60 | -0.86 |
| 2019 | 0.35 | 1.73 | 1.41 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.38 | -0.17 |
