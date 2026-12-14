# dx_overnight_var_share__w252_rank

Share of squared overnight log returns in the total over W sessions [W=252, rank].

Family D, catalogue idea V7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0022 |
| IC information ratio, annualised | -0.79 |
| IC t-stat (Newey-West, 10 lags) | -2.39 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | -0.16 |
| Sharpe, gross, best half-life | -0.19 |
| **Sharpe, net of 5 bps/side** | **-0.55** |
| Sharpe, net, traded one session later | -0.54 |
| Sharpe, net of the cost model ($100M) | -0.63 |
| annual return, net of 5 bps | -0.82% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.39% |
| long leg / short leg excess return a year | -0.17% / -0.07% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.10 | -0.27 | 0.03 | 0.01 | 0.17 | -0.19 | 0.06 | -0.07 | -0.07 | 0.04 | -0.06 | 0.07 | -0.07 | -0.07 | 0.17 | -0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.67 | -0.16 | -1.00% | 0.51% | 4.0% |
| 2 | -0.59 | -0.20 | -0.89% | 0.35% | 2.7% |
| 5 | -0.57 | -0.20 | -0.85% | 0.30% | 2.4% |
| 10 | -0.55 | -0.19 | -0.82% | 0.28% | 2.2% |
| 20 | -0.56 | -0.21 | -0.83% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.22 | -0.23 | -0.21 | -0.21 | -0.22 | -0.22 | -0.21 | -0.21 | -0.20 | -0.20 | -0.20 | -0.21 | -0.22 | -0.21 | -0.21 | -0.19 | -0.18 | -0.18 | -0.18 | -0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.16 | -0.48 | -0.86 |
| 2013 | 0.05 | -0.09 | -0.47 |
| 2014 | -0.34 | -1.05 | -1.44 |
| 2015 | -0.25 | 0.48 | 0.15 |
| 2016 | 0.34 | 0.58 | 0.27 |
| 2017 | -0.38 | -0.80 | -1.21 |
| 2018 | -0.41 | -0.94 | -1.34 |
| 2019 | -0.63 | 0.15 | -0.16 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.28 | -0.24 |
