# sue_rev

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
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, best half-life | 0.84 |
| **Sharpe, net of 5 bps/side** | **0.60** |
| Sharpe, net, traded one session later | 0.58 |
| Sharpe, net of the cost model ($100M) | 0.56 |
| annual return, net of 5 bps | 1.33% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.37% |
| long leg / short leg excess return a year | 1.62% / 0.24% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 77% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.13 | 0.17 | -0.02 | 0.07 | 0.12 | 0.59 | 0.03 | 0.46 | -0.03 | -0.31 | -0.38 | -0.26 | -0.38 | 0.42 | 0.68 | 0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.22 | 0.63 | 0.49% | 0.68% | 5.4% |
| 2 | 0.53 | 0.79 | 1.18% | 0.34% | 2.7% |
| 5 | 0.57 | 0.82 | 1.27% | 0.31% | 2.4% |
| 10 | 0.60 | 0.84 | 1.33% | 0.29% | 2.3% |
| 20 | 0.59 | 0.83 | 1.32% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.84 | 0.83 | 0.85 | 0.87 | 0.86 | 0.87 | 0.87 | 0.89 | 0.89 | 0.89 | 0.88 | 0.89 | 0.86 | 0.84 | 0.83 | 0.82 | 0.81 | 0.81 | 0.82 | 0.81 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.57 | 0.21 | -0.07 |
| 2013 | 0.14 | -0.44 | -0.77 |
| 2014 | 0.84 | 2.25 | 1.94 |
| 2015 | 1.62 | 1.96 | 1.76 |
| 2016 | -0.24 | -1.46 | -1.65 |
| 2017 | 1.60 | 2.57 | 2.32 |
| 2018 | 1.37 | 2.50 | 2.24 |
| 2019 | 0.79 | -0.12 | -0.33 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.04 | 0.74 | 0.75 |
