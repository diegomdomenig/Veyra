# dx_prospect_value__k120_rank

Minus the prospect-theory value of the last K monthly market-adjusted returns [K months=120, rank].

Family D, catalogue idea P8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0049 |
| IC information ratio, annualised | -1.54 |
| IC t-stat (Newey-West, 10 lags) | -4.29 |
| years with positive IC | 0% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.67 |
| Sharpe, gross, best half-life | -0.71 |
| **Sharpe, net of 5 bps/side** | **-1.06** |
| Sharpe, net, traded one session later | -1.05 |
| Sharpe, net of the cost model ($100M) | -1.09 |
| annual return, net of 5 bps | -1.47% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.28% |
| long leg / short leg excess return a year | -0.12% / -0.82% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.04 | 0.28 | -0.19 | 0.09 | 0.18 | -0.12 | -0.06 | -0.18 | -0.19 | -0.08 | 0.12 | -0.06 | 0.05 | 0.08 | 0.21 | -0.95 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.12 | -0.67 | -1.64% | 0.41% | 3.2% |
| 2 | -1.10 | -0.73 | -1.59% | 0.29% | 2.3% |
| 5 | -1.09 | -0.74 | -1.57% | 0.26% | 2.1% |
| 10 | -1.08 | -0.73 | -1.52% | 0.24% | 1.9% |
| 20 | -1.06 | -0.71 | -1.47% | 0.23% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.49 | -0.50 | -0.51 | -0.52 | -0.52 | -0.52 | -0.53 | -0.54 | -0.54 | -0.55 | -0.55 | -0.55 | -0.56 | -0.55 | -0.55 | -0.55 | -0.55 | -0.55 | -0.56 | -0.56 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.82 | -0.39 | -0.71 |
| 2013 | -0.03 | 1.12 | 0.72 |
| 2014 | -0.27 | -0.50 | -0.91 |
| 2015 | -0.72 | -2.43 | -2.78 |
| 2016 | -0.32 | -0.97 | -1.34 |
| 2017 | -0.36 | -0.53 | -0.94 |
| 2018 | -0.53 | -0.67 | -1.02 |
| 2019 | -0.89 | -0.95 | -1.23 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.64 | -0.54 | -0.33 |
