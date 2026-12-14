# dx_new_exec_first_buy__h30_rank

A new chief's first purchase: +1 for h sessions after the first open-market purchase by a CEO/CFO-titled officer within 183 days of their Form 3 [h=30, rank].

Family D, catalogue idea IN12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.01 |
| IC t-stat (Newey-West, 10 lags) | 0.02 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.46 |
| Sharpe, gross, best half-life | -0.25 |
| **Sharpe, net of 5 bps/side** | **-0.35** |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | -3.06% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.63% |
| long leg / short leg excess return a year | -3.98% / 1.80% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.10 | 0.02 | -0.05 | 0.02 | 0.03 | -0.10 | -0.02 | -0.03 | -0.07 | 0.09 | 0.11 | 0.03 | 0.09 | -0.01 | 0.04 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.62 | -0.46 | -3.83% | 0.83% | 6.6% |
| 2 | -0.37 | -0.21 | -3.60% | 1.27% | 10.0% |
| 5 | -0.45 | -0.33 | -4.32% | 0.92% | 7.3% |
| 10 | -0.46 | -0.35 | -4.40% | 0.76% | 6.0% |
| 20 | -0.35 | -0.25 | -3.06% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.09 | 0.07 | 0.11 | 0.15 | 0.15 | 0.11 | 0.12 | 0.38 | 0.18 | 0.18 | 0.31 | 0.55 | 0.54 | 0.41 | 0.36 | 0.39 | 0.36 | 0.45 | 0.30 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.19 | 0.97 | 0.85 |
| 2013 | -0.25 | 0.24 | 0.10 |
| 2014 | 0.57 | -0.09 | -0.21 |
| 2015 | 1.58 | -0.41 | -0.53 |
| 2016 | -1.50 | -0.17 | -0.25 |
| 2017 | 0.02 | 0.60 | 0.41 |
| 2018 | -0.79 | -1.74 | -1.80 |
| 2019 | -0.29 | 0.28 | 0.16 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.06 | 0.00 |
