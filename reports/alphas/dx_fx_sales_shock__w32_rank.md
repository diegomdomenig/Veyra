# dx_fx_sales_shock__w32_rank

Currency shock to foreign sales: sum over the 10-K geographic revenue mix of share x the log change of that currency against the dollar (FRED H.10, as published) over the last w observations; up = the sales currencies strengthened [w=32, rank].

Family D, catalogue idea SG2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.32 |
| IC t-stat (Newey-West, 10 lags) | 0.79 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.07 |
| Sharpe, gross, best half-life | 0.10 |
| **Sharpe, net of 5 bps/side** | **-0.40** |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | -0.73% |
| daily turnover | 5.3% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year | 1.17% / -0.96% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 44% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.03 | 0.07 | -0.04 | 0.04 | 0.02 | 0.15 | 0.02 | 0.07 | 0.02 | -0.06 | -0.05 | -0.05 | -0.07 | 0.06 | 0.03 | -0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.64 | -0.07 | -3.01% | 2.64% | 21.0% |
| 2 | -1.09 | -0.17 | -1.92% | 1.37% | 10.9% |
| 5 | -0.81 | -0.11 | -1.44% | 0.99% | 7.9% |
| 10 | -0.57 | 0.01 | -1.04% | 0.81% | 6.4% |
| 20 | -0.40 | 0.10 | -0.73% | 0.67% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.16 | 0.10 | 0.08 | 0.07 | 0.09 | 0.13 | 0.14 | 0.13 | 0.16 | 0.14 | 0.14 | 0.20 | 0.18 | 0.26 | 0.23 | 0.20 | 0.24 | 0.24 | 0.25 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.33 | -1.77 | -2.31 |
| 2013 | 0.03 | 0.89 | 0.32 |
| 2014 | 0.50 | -0.39 | -0.86 |
| 2015 | 0.66 | 1.40 | 0.86 |
| 2016 | -0.03 | -0.12 | -0.58 |
| 2017 | 0.30 | 0.91 | 0.37 |
| 2018 | 0.09 | 1.38 | 0.98 |
| 2019 | -0.34 | -0.87 | -1.39 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.37 | 0.00 |
