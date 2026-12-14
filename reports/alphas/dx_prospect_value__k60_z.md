# dx_prospect_value__k60_z

Minus the prospect-theory value of the last K monthly market-adjusted returns [K months=60, z].

Family D, catalogue idea P8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0075 |
| IC information ratio, annualised | -1.92 |
| IC t-stat (Newey-West, 10 lags) | -5.68 |
| years with positive IC | 0% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.60 |
| Sharpe, gross, best half-life | -0.61 |
| **Sharpe, net of 5 bps/side** | **-0.84** |
| Sharpe, net, traded one session later | -0.79 |
| Sharpe, net of the cost model ($100M) | -0.90 |
| annual return, net of 5 bps | -2.00% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.43% |
| long leg / short leg excess return a year | -1.20% / -0.22% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 97% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.19 | 0.20 | -0.13 | -0.03 | 0.06 | -0.52 | -0.08 | -0.53 | -0.15 | 0.09 | 0.32 | 0.03 | 0.26 | -0.09 | 0.58 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.91 | -0.60 | -2.24% | 0.51% | 4.0% |
| 2 | -0.89 | -0.64 | -2.18% | 0.37% | 2.9% |
| 5 | -0.88 | -0.65 | -2.17% | 0.32% | 2.6% |
| 10 | -0.87 | -0.64 | -2.10% | 0.30% | 2.4% |
| 20 | -0.84 | -0.61 | -2.00% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.75 | -0.75 | -0.76 | -0.76 | -0.76 | -0.77 | -0.77 | -0.78 | -0.77 | -0.78 | -0.77 | -0.77 | -0.79 | -0.78 | -0.77 | -0.77 | -0.78 | -0.78 | -0.78 | -0.78 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.43 | 0.96 | 0.71 |
| 2013 | -0.42 | -0.26 | -0.53 |
| 2014 | -0.54 | -1.02 | -1.30 |
| 2015 | -1.20 | -1.43 | -1.62 |
| 2016 | -0.60 | -0.12 | -0.34 |
| 2017 | -1.06 | -1.20 | -1.45 |
| 2018 | -0.54 | -0.19 | -0.43 |
| 2019 | -1.25 | -1.23 | -1.41 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -1.00 | -0.74 | -0.57 |
