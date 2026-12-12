# rx_fund_pmom12_1_out_k25

Fundamental kNN (k=25) peers in other SICs only: propagate their 12-1 month residual return.

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0049 |
| IC information ratio, annualised | 1.18 |
| IC t-stat (Newey-West, 10 lags) | 3.23 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, best half-life | 0.35 |
| **Sharpe, net of 5 bps/side** | **0.08** |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 0.20% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.49% |
| long leg / short leg excess return a year | 0.56% / 0.27% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 89% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.05 | 0.14 | -0.01 | -0.06 | 0.10 | 0.55 | -0.03 | 0.31 | 0.01 | -0.23 | -0.38 | -0.21 | -0.27 | 0.23 | 0.48 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.30 | 0.34 | -0.69% | 1.22% | 9.7% |
| 2 | -0.00 | 0.37 | -0.00% | 0.62% | 4.9% |
| 5 | 0.06 | 0.37 | 0.15% | 0.46% | 3.7% |
| 10 | 0.08 | 0.35 | 0.20% | 0.38% | 3.0% |
| 20 | 0.08 | 0.32 | 0.20% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.49 | 0.47 | 0.47 | 0.47 | 0.48 | 0.47 | 0.47 | 0.46 | 0.46 | 0.45 | 0.45 | 0.46 | 0.47 | 0.46 | 0.45 | 0.44 | 0.45 | 0.46 | 0.46 | 0.46 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.62 | -0.11 | -0.44 |
| 2013 | 0.17 | -0.15 | -0.55 |
| 2014 | -0.16 | -0.50 | -0.89 |
| 2015 | 1.07 | 1.21 | 0.98 |
| 2016 | -0.18 | -1.46 | -1.73 |
| 2017 | 0.49 | 1.13 | 0.79 |
| 2018 | 1.19 | 1.52 | 1.30 |
| 2019 | 0.70 | 0.55 | 0.37 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.59 | 0.62 |
