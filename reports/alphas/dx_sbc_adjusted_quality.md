# dx_sbc_adjusted_quality

Cash profitability after stock compensation: (TTM CFO + R&D - k% x TTM stock-based compensation) / assets a year earlier (cash_prof corrected; missing SBC = 0) [k=100, rank].

Family D, catalogue idea FN11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0075 |
| IC information ratio, annualised | 2.19 |
| IC t-stat (Newey-West, 10 lags) | 6.07 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 1.06 |
| Sharpe, gross, best half-life | 1.06 |
| **Sharpe, net of 5 bps/side** | **0.76** |
| Sharpe, net, traded one session later | 0.66 |
| Sharpe, net of the cost model ($100M) | 0.66 |
| annual return, net of 5 bps | 1.46% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.51% |
| long leg / short leg excess return a year | 1.27% / 0.76% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.12 | -0.05 | 0.08 | 0.04 | 0.07 | 0.25 | 0.11 | 0.16 | 0.01 | -0.11 | -0.42 | 0.28 | -0.38 | 0.15 | 0.38 | 0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.76 | 1.06 | 1.46% | 0.34% | 2.7% |
| 2 | 0.74 | 1.02 | 1.42% | 0.28% | 2.2% |
| 5 | 0.71 | 0.98 | 1.37% | 0.27% | 2.1% |
| 10 | 0.69 | 0.96 | 1.33% | 0.26% | 2.0% |
| 20 | 0.67 | 0.93 | 1.28% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.75 | 0.72 | 0.71 | 0.70 | 0.69 | 0.70 | 0.69 | 0.70 | 0.68 | 0.68 | 0.67 | 0.66 | 0.65 | 0.64 | 0.63 | 0.64 | 0.64 | 0.63 | 0.63 | 0.62 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.22 | -0.61 | -0.92 |
| 2013 | -0.10 | -0.53 | -0.87 |
| 2014 | 1.22 | 2.79 | 2.46 |
| 2015 | 0.68 | 1.56 | 1.23 |
| 2016 | 0.69 | 1.92 | 1.62 |
| 2017 | 1.43 | 1.38 | 1.09 |
| 2018 | 1.68 | 2.59 | 2.33 |
| 2019 | 0.18 | -0.74 | -1.03 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.87 | 0.50 | 0.91 |
