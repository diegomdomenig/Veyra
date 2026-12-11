# sue_rev.vol

Standardised unexpected revenue (seasonal random walk over 8 quarters), for 63 sessions after the filing.

Family D, catalogue idea D12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0084 |
| IC information ratio, annualised | 1.85 |
| IC t-stat (Newey-West, 10 lags) | 4.98 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, best half-life | 1.01 |
| **Sharpe, net of 5 bps/side** | **0.69** |
| Sharpe, net, traded one session later | 0.67 |
| Sharpe, net of the cost model ($100M) | 0.68 |
| annual return, net of 5 bps | 1.27% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.35% |
| long leg / short leg excess return a year | 1.80% / 0.05% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 77% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.13 | 0.16 | 0.00 | 0.06 | 0.10 | 0.59 | 0.03 | 0.47 | -0.02 | -0.31 | -0.37 | -0.26 | -0.36 | 0.38 | 0.65 | 0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.27 | 0.79 | 0.51% | 0.70% | 5.6% |
| 2 | 0.64 | 0.98 | 1.17% | 0.38% | 3.0% |
| 5 | 0.68 | 1.00 | 1.24% | 0.35% | 2.8% |
| 10 | 0.69 | 1.01 | 1.27% | 0.33% | 2.6% |
| 20 | 0.67 | 0.98 | 1.24% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.84 | 0.83 | 0.85 | 0.87 | 0.86 | 0.87 | 0.87 | 0.89 | 0.89 | 0.89 | 0.88 | 0.89 | 0.86 | 0.84 | 0.83 | 0.82 | 0.81 | 0.81 | 0.82 | 0.81 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.57 | 0.68 | 0.32 |
| 2013 | 0.14 | -0.32 | -0.77 |
| 2014 | 0.84 | 2.27 | 1.84 |
| 2015 | 1.62 | 2.06 | 1.79 |
| 2016 | -0.24 | -1.41 | -1.66 |
| 2017 | 1.60 | 3.10 | 2.73 |
| 2018 | 1.37 | 2.80 | 2.46 |
| 2019 | 0.79 | 0.05 | -0.21 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.04 | 0.74 | 0.75 |
