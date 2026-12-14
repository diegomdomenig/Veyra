# dx_val_allowance_release__h252_rank

Valuation-allowance release: minus the one-year change in the allowance against deferred tax assets / assets a year earlier, for firms with a TTM loss in the last 3 years, held h sessions after the 10-K [h=252, rank].

Family D, catalogue idea FN5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0020 |
| IC information ratio, annualised | -0.39 |
| IC t-stat (Newey-West, 10 lags) | -1.09 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | -0.12 |
| Sharpe, gross, best half-life | -0.12 |
| **Sharpe, net of 5 bps/side** | **-0.32** |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -1.27% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.51% |
| long leg / short leg excess return a year | 0.42% / -0.94% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 21% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.06 | -0.13 | 0.11 | -0.10 | -0.14 | -0.21 | 0.00 | -0.10 | 0.08 | 0.10 | 0.16 | 0.27 | 0.18 | -0.10 | 0.15 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | -0.12 | -1.27% | 0.54% | 4.3% |
| 2 | -0.35 | -0.17 | -1.29% | 0.42% | 3.3% |
| 5 | -0.35 | -0.17 | -1.29% | 0.40% | 3.2% |
| 10 | -0.35 | -0.18 | -1.30% | 0.39% | 3.1% |
| 20 | -0.37 | -0.20 | -1.35% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.20 | -0.16 | -0.18 | -0.18 | -0.20 | -0.18 | -0.16 | -0.16 | -0.18 | -0.18 | -0.19 | -0.20 | -0.17 | -0.15 | -0.15 | -0.16 | -0.15 | -0.14 | -0.13 | -0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.49 | 0.18 | -0.00 |
| 2013 | -0.00 | -0.83 | -1.02 |
| 2014 | 0.10 | 0.71 | 0.44 |
| 2015 | -0.87 | -1.06 | -1.26 |
| 2016 | 0.93 | 1.27 | 1.11 |
| 2017 | -0.93 | -2.40 | -2.63 |
| 2018 | -0.45 | 0.07 | -0.16 |
| 2019 | 0.09 | 0.61 | 0.41 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | -0.22 | -0.31 |
