# dx_fx_sales_shock__w126_z

Currency shock to foreign sales: sum over the 10-K geographic revenue mix of share x the log change of that currency against the dollar (FRED H.10, as published) over the last w observations; up = the sales currencies strengthened [w=126, z].

Family D, catalogue idea SG2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.08 |
| IC t-stat (Newey-West, 10 lags) | -0.20 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, best half-life | -0.30 |
| **Sharpe, net of 5 bps/side** | **-0.62** |
| Sharpe, net, traded one session later | -0.62 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | -1.22% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.51% |
| long leg / short leg excess return a year | 0.13% / -0.73% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 44% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.02 | 0.04 | -0.04 | 0.03 | 0.05 | 0.17 | -0.03 | 0.07 | 0.02 | -0.07 | -0.09 | -0.05 | -0.05 | 0.06 | 0.04 | -0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.91 | -0.02 | -1.85% | 1.55% | 12.3% |
| 2 | -0.83 | -0.29 | -1.62% | 0.80% | 6.3% |
| 5 | -0.76 | -0.35 | -1.50% | 0.56% | 4.4% |
| 10 | -0.72 | -0.37 | -1.41% | 0.45% | 3.5% |
| 20 | -0.62 | -0.30 | -1.22% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.03 | -0.04 | -0.05 | -0.02 | -0.03 | -0.08 | -0.07 | -0.05 | -0.06 | -0.06 | -0.08 | -0.09 | -0.07 | -0.08 | -0.10 | -0.08 | -0.02 | -0.03 | -0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.45 | 0.50 | 0.17 |
| 2013 | 0.30 | 1.19 | 0.86 |
| 2014 | 0.20 | -1.59 | -1.94 |
| 2015 | 0.16 | 0.11 | -0.20 |
| 2016 | -0.15 | -0.36 | -0.69 |
| 2017 | -0.37 | -3.07 | -3.41 |
| 2018 | 0.48 | 1.05 | 0.78 |
| 2019 | -0.40 | -0.85 | -1.20 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | 0.10 | -0.05 |
