# dx_insider_silence__h120_rank

Routine sellers (same calendar month in each of the 3 previous years) who have not sold by the 5th session of the next month, minus silent routine buyers, over the routine insiders due; summed over the last h sessions [h=120, rank].

Family D, catalogue idea IN3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0058 |
| IC information ratio, annualised | -1.53 |
| IC t-stat (Newey-West, 10 lags) | -4.68 |
| years with positive IC | 0% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, best half-life | 0.48 |
| **Sharpe, net of 5 bps/side** | **0.07** |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 0.10% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.39% |
| long leg / short leg excess return a year | 1.52% / -0.85% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.06 | 0.01 | 0.01 | 0.05 | 0.07 | -0.00 | 0.07 | 0.13 | -0.05 | -0.11 | -0.23 | -0.04 | -0.21 | 0.06 | 0.10 | 0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.49 | 0.01% | 0.43% | 3.4% |
| 2 | 0.05 | 0.49 | 0.06% | 0.37% | 2.9% |
| 5 | 0.07 | 0.48 | 0.10% | 0.32% | 2.5% |
| 10 | 0.03 | 0.42 | 0.05% | 0.29% | 2.3% |
| 20 | -0.06 | 0.32 | -0.08% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.58 | -0.58 | -0.58 | -0.58 | -0.57 | -0.55 | -0.54 | -0.53 | -0.54 | -0.53 | -0.52 | -0.51 | -0.50 | -0.51 | -0.49 | -0.50 | -0.49 | -0.48 | -0.50 | -0.51 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.43 | -0.61 | -0.96 |
| 2013 | -0.99 | -0.80 | -1.20 |
| 2014 | -0.48 | 3.11 | 2.64 |
| 2015 | -1.11 | 1.82 | 1.37 |
| 2016 | -0.15 | -0.26 | -0.67 |
| 2017 | -0.06 | 0.54 | 0.09 |
| 2018 | -0.52 | 1.88 | 1.50 |
| 2019 | -0.90 | -1.17 | -1.59 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.54 | -0.77 | -0.42 |
