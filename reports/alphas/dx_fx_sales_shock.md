# dx_fx_sales_shock

Currency shock to foreign sales: sum over the 10-K geographic revenue mix of share x the log change of that currency against the dollar (FRED H.10, as published) over the last w observations; up = the sales currencies strengthened [w=63, rank].

Family D, catalogue idea SG2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.49 |
| IC t-stat (Newey-West, 10 lags) | 1.20 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, best half-life | 0.18 |
| **Sharpe, net of 5 bps/side** | **-0.37** |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.49 |
| annual return, net of 5 bps | -0.66% |
| daily turnover | 5.7% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year | 1.05% / -0.72% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 44% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.00 | 0.07 | -0.06 | 0.05 | 0.02 | 0.15 | 0.02 | 0.08 | -0.00 | -0.07 | -0.06 | -0.05 | -0.07 | 0.05 | 0.03 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.04 | 0.14 | -1.92% | 1.93% | 15.3% |
| 2 | -0.47 | 0.24 | -0.83% | 1.00% | 8.0% |
| 5 | -0.37 | 0.18 | -0.66% | 0.72% | 5.7% |
| 10 | -0.43 | 0.04 | -0.77% | 0.59% | 4.7% |
| 20 | -0.55 | -0.14 | -0.99% | 0.50% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.21 | 0.20 | 0.20 | 0.22 | 0.21 | 0.21 | 0.17 | 0.15 | 0.12 | 0.07 | 0.11 | 0.06 | 0.02 | 0.07 | 0.06 | 0.05 | 0.10 | 0.08 | 0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.24 | -0.91 | -1.43 |
| 2013 | -0.11 | 0.13 | -0.56 |
| 2014 | 0.34 | -0.04 | -0.56 |
| 2015 | 0.33 | 0.54 | -0.06 |
| 2016 | -0.43 | -0.38 | -0.94 |
| 2017 | 0.96 | 1.34 | 0.78 |
| 2018 | 0.77 | 1.95 | 1.50 |
| 2019 | -0.24 | -0.86 | -1.41 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.29 | 0.08 |
