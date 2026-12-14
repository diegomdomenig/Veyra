# dx_innov_efficiency__w126_rank

Innovation efficiency: patent grants over the last w sessions (annualised) per $M of R&D capital (5 years of TTM R&D, 20% a year depreciation) [w=126, rank].

Family D, catalogue idea PT1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.20 |
| IC t-stat (Newey-West, 10 lags) | 0.58 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, best half-life | 0.40 |
| **Sharpe, net of 5 bps/side** | **0.10** |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.03 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.68% |
| long leg / short leg excess return a year | 1.61% / -0.74% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 35% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.03 | -0.05 | -0.03 | -0.10 | 0.13 | -0.02 | 0.02 | -0.03 | -0.01 | -0.03 | -0.01 | 0.02 | -0.07 | -0.01 | 0.04 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.10 | 0.40 | 0.22% | 0.39% | 3.1% |
| 2 | 0.08 | 0.34 | 0.16% | 0.30% | 2.4% |
| 5 | 0.07 | 0.32 | 0.14% | 0.27% | 2.2% |
| 10 | 0.06 | 0.31 | 0.13% | 0.26% | 2.1% |
| 20 | 0.05 | 0.29 | 0.10% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.05 | 0.06 | 0.06 | 0.07 | 0.07 | 0.05 | 0.06 | 0.07 | 0.07 | 0.07 | 0.06 | 0.05 | 0.04 | 0.05 | 0.06 | 0.08 | 0.08 | 0.09 | 0.10 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.44 | -0.13 | -0.44 |
| 2013 | -0.06 | -0.25 | -0.55 |
| 2014 | 0.14 | 0.16 | -0.14 |
| 2015 | -0.52 | -0.37 | -0.65 |
| 2016 | 0.53 | 0.61 | 0.34 |
| 2017 | 0.39 | -0.25 | -0.58 |
| 2018 | 0.12 | 1.37 | 1.09 |
| 2019 | 0.41 | 2.26 | 1.91 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | 0.29 | 0.09 |
