# dx_sbc_adjusted_quality__k200_z

Cash profitability after stock compensation: (TTM CFO + R&D - k% x TTM stock-based compensation) / assets a year earlier (cash_prof corrected; missing SBC = 0) [k=200, z].

Family D, catalogue idea FN11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0060 |
| IC information ratio, annualised | 2.11 |
| IC t-stat (Newey-West, 10 lags) | 5.57 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.89 |
| Sharpe, gross, best half-life | 0.89 |
| **Sharpe, net of 5 bps/side** | **0.62** |
| Sharpe, net, traded one session later | 0.53 |
| Sharpe, net of the cost model ($100M) | 0.51 |
| annual return, net of 5 bps | 1.45% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.62% |
| long leg / short leg excess return a year | 1.41% / 0.64% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.08 | -0.14 | 0.12 | 0.02 | -0.03 | 0.04 | 0.11 | -0.01 | 0.04 | 0.00 | -0.20 | 0.46 | -0.14 | 0.04 | 0.28 | 0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.62 | 0.89 | 1.45% | 0.36% | 2.9% |
| 2 | 0.61 | 0.85 | 1.42% | 0.30% | 2.4% |
| 5 | 0.58 | 0.81 | 1.34% | 0.29% | 2.3% |
| 10 | 0.55 | 0.77 | 1.26% | 0.28% | 2.2% |
| 20 | 0.50 | 0.72 | 1.14% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.60 | 0.57 | 0.55 | 0.54 | 0.53 | 0.54 | 0.53 | 0.54 | 0.53 | 0.52 | 0.51 | 0.50 | 0.49 | 0.48 | 0.48 | 0.48 | 0.48 | 0.48 | 0.48 | 0.47 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.33 | -0.51 | -0.82 |
| 2013 | -0.08 | -0.16 | -0.45 |
| 2014 | 1.08 | 2.58 | 2.31 |
| 2015 | 0.37 | 0.99 | 0.73 |
| 2016 | 0.91 | 2.29 | 2.04 |
| 2017 | 1.03 | 0.20 | -0.05 |
| 2018 | 1.04 | 1.46 | 1.22 |
| 2019 | 0.12 | -0.15 | -0.41 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.78 | 0.38 | 0.67 |
