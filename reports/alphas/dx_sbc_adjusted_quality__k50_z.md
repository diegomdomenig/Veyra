# dx_sbc_adjusted_quality__k50_z

Cash profitability after stock compensation: (TTM CFO + R&D - k% x TTM stock-based compensation) / assets a year earlier (cash_prof corrected; missing SBC = 0) [k=50, z].

Family D, catalogue idea FN11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0071 |
| IC information ratio, annualised | 2.21 |
| IC t-stat (Newey-West, 10 lags) | 5.71 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 1.10 |
| Sharpe, gross, best half-life | 1.10 |
| **Sharpe, net of 5 bps/side** | **0.84** |
| Sharpe, net, traded one session later | 0.75 |
| Sharpe, net of the cost model ($100M) | 0.74 |
| annual return, net of 5 bps | 2.03% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.60% |
| long leg / short leg excess return a year | 1.65% / 0.98% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.11 | 0.03 | 0.03 | 0.06 | 0.11 | 0.32 | 0.12 | 0.23 | -0.05 | -0.15 | -0.42 | 0.17 | -0.41 | 0.20 | 0.38 | 0.95 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.84 | 1.10 | 2.03% | 0.37% | 2.9% |
| 2 | 0.83 | 1.06 | 1.99% | 0.30% | 2.4% |
| 5 | 0.80 | 1.02 | 1.92% | 0.29% | 2.3% |
| 10 | 0.77 | 0.99 | 1.85% | 0.27% | 2.2% |
| 20 | 0.73 | 0.95 | 1.74% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.71 | 0.68 | 0.66 | 0.65 | 0.65 | 0.65 | 0.64 | 0.65 | 0.64 | 0.63 | 0.61 | 0.60 | 0.59 | 0.59 | 0.58 | 0.59 | 0.59 | 0.59 | 0.59 | 0.58 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.31 | -0.56 | -0.85 |
| 2013 | -0.21 | -0.16 | -0.45 |
| 2014 | 1.40 | 3.23 | 2.95 |
| 2015 | 0.76 | 1.71 | 1.46 |
| 2016 | 0.65 | 0.92 | 0.69 |
| 2017 | 1.11 | 1.19 | 0.93 |
| 2018 | 1.55 | 2.51 | 2.29 |
| 2019 | 0.08 | -0.29 | -0.54 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.84 | 0.44 | 0.86 |
