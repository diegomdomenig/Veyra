# dx_sbc_adjusted_quality__k50_rank

Cash profitability after stock compensation: (TTM CFO + R&D - k% x TTM stock-based compensation) / assets a year earlier (cash_prof corrected; missing SBC = 0) [k=50, rank].

Family D, catalogue idea FN11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0077 |
| IC information ratio, annualised | 2.12 |
| IC t-stat (Newey-West, 10 lags) | 5.90 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 1.06 |
| Sharpe, gross, best half-life | 1.06 |
| **Sharpe, net of 5 bps/side** | **0.77** |
| Sharpe, net, traded one session later | 0.68 |
| Sharpe, net of the cost model ($100M) | 0.68 |
| annual return, net of 5 bps | 1.55% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.52% |
| long leg / short leg excess return a year | 1.29% / 0.83% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.12 | -0.01 | 0.06 | 0.05 | 0.10 | 0.30 | 0.11 | 0.21 | -0.01 | -0.15 | -0.46 | 0.21 | -0.42 | 0.18 | 0.41 | 0.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.77 | 1.06 | 1.55% | 0.34% | 2.7% |
| 2 | 0.76 | 1.02 | 1.52% | 0.28% | 2.2% |
| 5 | 0.73 | 0.99 | 1.47% | 0.27% | 2.1% |
| 10 | 0.72 | 0.97 | 1.44% | 0.26% | 2.0% |
| 20 | 0.70 | 0.95 | 1.40% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.77 | 0.74 | 0.73 | 0.71 | 0.71 | 0.72 | 0.71 | 0.72 | 0.70 | 0.70 | 0.68 | 0.67 | 0.66 | 0.66 | 0.65 | 0.65 | 0.65 | 0.65 | 0.65 | 0.64 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.22 | -0.61 | -0.92 |
| 2013 | -0.12 | -0.50 | -0.83 |
| 2014 | 1.24 | 2.89 | 2.57 |
| 2015 | 0.75 | 1.60 | 1.29 |
| 2016 | 0.58 | 1.36 | 1.09 |
| 2017 | 1.49 | 1.60 | 1.31 |
| 2018 | 1.77 | 2.66 | 2.41 |
| 2019 | 0.21 | -0.61 | -0.88 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.87 | 0.51 | 0.94 |
