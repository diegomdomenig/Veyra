# dx_sbc_adjusted_quality__k100_z

Cash profitability after stock compensation: (TTM CFO + R&D - k% x TTM stock-based compensation) / assets a year earlier (cash_prof corrected; missing SBC = 0) [k=100, z].

Family D, catalogue idea FN11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0068 |
| IC information ratio, annualised | 2.24 |
| IC t-stat (Newey-West, 10 lags) | 5.83 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 1.06 |
| Sharpe, gross, best half-life | 1.06 |
| **Sharpe, net of 5 bps/side** | **0.80** |
| Sharpe, net, traded one session later | 0.70 |
| Sharpe, net of the cost model ($100M) | 0.69 |
| annual return, net of 5 bps | 1.87% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.61% |
| long leg / short leg excess return a year | 1.55% / 0.92% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.10 | -0.03 | 0.07 | 0.05 | 0.07 | 0.24 | 0.12 | 0.16 | -0.02 | -0.11 | -0.35 | 0.28 | -0.33 | 0.15 | 0.32 | 0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.80 | 1.06 | 1.87% | 0.36% | 2.9% |
| 2 | 0.78 | 1.02 | 1.82% | 0.30% | 2.4% |
| 5 | 0.75 | 0.98 | 1.75% | 0.29% | 2.3% |
| 10 | 0.72 | 0.95 | 1.67% | 0.27% | 2.2% |
| 20 | 0.68 | 0.90 | 1.56% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.68 | 0.65 | 0.63 | 0.62 | 0.62 | 0.62 | 0.61 | 0.62 | 0.61 | 0.60 | 0.58 | 0.57 | 0.56 | 0.56 | 0.56 | 0.56 | 0.57 | 0.56 | 0.56 | 0.55 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.30 | -0.54 | -0.84 |
| 2013 | -0.17 | -0.14 | -0.43 |
| 2014 | 1.31 | 3.09 | 2.81 |
| 2015 | 0.66 | 1.56 | 1.30 |
| 2016 | 0.75 | 1.51 | 1.26 |
| 2017 | 1.05 | 0.69 | 0.43 |
| 2018 | 1.44 | 2.34 | 2.11 |
| 2019 | 0.08 | -0.28 | -0.54 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.82 | 0.41 | 0.82 |
