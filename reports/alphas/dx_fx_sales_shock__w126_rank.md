# dx_fx_sales_shock__w126_rank

Currency shock to foreign sales: sum over the 10-K geographic revenue mix of share x the log change of that currency against the dollar (FRED H.10, as published) over the last w observations; up = the sales currencies strengthened [w=126, rank].

Family D, catalogue idea SG2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.02 |
| IC t-stat (Newey-West, 10 lags) | -0.04 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, best half-life | -0.23 |
| **Sharpe, net of 5 bps/side** | **-0.57** |
| Sharpe, net, traded one session later | -0.56 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -1.05% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.51% |
| long leg / short leg excess return a year | 0.30% / -0.73% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 44% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.03 | 0.07 | -0.04 | 0.02 | 0.06 | 0.19 | -0.02 | 0.08 | 0.02 | -0.08 | -0.10 | -0.08 | -0.06 | 0.08 | 0.05 | -0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.01 | -0.05 | -1.88% | 1.54% | 12.2% |
| 2 | -0.80 | -0.22 | -1.44% | 0.81% | 6.4% |
| 5 | -0.71 | -0.26 | -1.29% | 0.57% | 4.5% |
| 10 | -0.67 | -0.28 | -1.22% | 0.45% | 3.6% |
| 20 | -0.57 | -0.23 | -1.05% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.01 | -0.01 | -0.02 | -0.01 | -0.01 | -0.05 | -0.03 | 0.00 | -0.02 | -0.03 | -0.05 | -0.09 | -0.07 | -0.07 | -0.09 | -0.07 | -0.01 | -0.03 | -0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.36 | 0.43 | 0.09 |
| 2013 | 0.28 | 1.45 | 1.07 |
| 2014 | 0.17 | -1.71 | -2.10 |
| 2015 | 0.25 | 0.12 | -0.22 |
| 2016 | -0.10 | -0.69 | -1.05 |
| 2017 | -0.48 | -2.88 | -3.23 |
| 2018 | 0.54 | 1.35 | 1.05 |
| 2019 | -0.35 | -0.34 | -0.70 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.08 | -0.01 |
