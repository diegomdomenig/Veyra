# dx_fx_sales_shock__w32_z

Currency shock to foreign sales: sum over the 10-K geographic revenue mix of share x the log change of that currency against the dollar (FRED H.10, as published) over the last w observations; up = the sales currencies strengthened [w=32, z].

Family D, catalogue idea SG2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.25 |
| IC t-stat (Newey-West, 10 lags) | 0.63 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.21 |
| Sharpe, gross, best half-life | 0.05 |
| **Sharpe, net of 5 bps/side** | **-0.40** |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | -0.80% |
| daily turnover | 5.2% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year | 1.24% / -1.10% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 44% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.03 | 0.06 | -0.04 | 0.04 | 0.01 | 0.16 | 0.02 | 0.06 | 0.02 | -0.05 | -0.03 | -0.03 | -0.06 | 0.06 | 0.03 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.68 | -0.21 | -3.39% | 2.72% | 21.5% |
| 2 | -1.13 | -0.30 | -2.19% | 1.36% | 10.8% |
| 5 | -0.84 | -0.21 | -1.64% | 0.98% | 7.8% |
| 10 | -0.57 | -0.05 | -1.13% | 0.79% | 6.3% |
| 20 | -0.40 | 0.05 | -0.80% | 0.66% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.13 | 0.06 | 0.05 | 0.05 | 0.09 | 0.10 | 0.13 | 0.14 | 0.18 | 0.12 | 0.13 | 0.19 | 0.17 | 0.22 | 0.20 | 0.19 | 0.22 | 0.24 | 0.22 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.25 | -1.35 | -1.83 |
| 2013 | 0.07 | 0.94 | 0.45 |
| 2014 | 0.46 | -0.16 | -0.60 |
| 2015 | 0.60 | 1.43 | 0.91 |
| 2016 | -0.11 | -0.05 | -0.48 |
| 2017 | 0.33 | 0.46 | -0.03 |
| 2018 | -0.04 | 1.15 | 0.79 |
| 2019 | -0.37 | -1.50 | -1.98 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.34 | -0.03 |
