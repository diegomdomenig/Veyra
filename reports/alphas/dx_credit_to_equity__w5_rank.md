# dx_credit_to_equity__w5_rank

Credit to equity: beta of the SIC2-relative return on the credit return (HYG minus IEF, residual on SPY) x that credit return over the last 5 sessions x leverage rank (liabilities/assets) [w=5, rank].

Family D, catalogue idea L9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.62 |
| IC t-stat (Newey-West, 10 lags) | 1.90 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, best half-life | 0.35 |
| **Sharpe, net of 5 bps/side** | **-0.61** |
| Sharpe, net, traded one session later | -0.74 |
| Sharpe, net of the cost model ($100M) | -1.22 |
| annual return, net of 5 bps | -1.35% |
| daily turnover | 15.0% |
| cost-model cost a year | 3.28% |
| long leg / short leg excess return a year | 0.49% / 0.29% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 88% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.14 | 0.06 | 0.05 | -0.04 | -0.02 | 0.17 | 0.08 | 0.08 | 0.02 | -0.05 | -0.16 | -0.11 | -0.18 | 0.09 | 0.09 | -0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.89 | 0.51 | -4.60% | 5.56% | 44.1% |
| 2 | -1.85 | 0.07 | -4.41% | 4.32% | 34.3% |
| 5 | -1.48 | 0.07 | -3.51% | 3.41% | 27.1% |
| 10 | -1.06 | 0.21 | -2.48% | 2.71% | 21.5% |
| 20 | -0.61 | 0.35 | -1.35% | 1.89% | 15.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.07 | -0.19 | -0.02 | -0.26 | -0.26 | -0.12 | -0.13 | -0.16 | -0.29 | -0.17 | 0.04 | -0.04 | 0.08 | -0.07 | -0.01 | -0.01 | 0.02 | 0.12 | 0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.00 | 0.77 | -0.69 |
| 2013 | -0.32 | -0.24 | -1.80 |
| 2014 | 0.29 | 0.18 | -1.11 |
| 2015 | 0.40 | -0.77 | -1.78 |
| 2016 | 0.45 | 2.03 | 1.44 |
| 2017 | 0.42 | -1.08 | -1.99 |
| 2018 | 0.50 | 0.89 | -0.22 |
| 2019 | 0.42 | 0.48 | -0.12 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.24 | 0.17 |
