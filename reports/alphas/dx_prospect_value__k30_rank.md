# dx_prospect_value__k30_rank

Minus the prospect-theory value of the last K monthly market-adjusted returns [K months=30, rank].

Family D, catalogue idea P8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0074 |
| IC information ratio, annualised | -1.45 |
| IC t-stat (Newey-West, 10 lags) | -3.95 |
| years with positive IC | 0% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | -0.36 |
| Sharpe, gross, best half-life | -0.36 |
| **Sharpe, net of 5 bps/side** | **-0.64** |
| Sharpe, net, traded one session later | -0.69 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -1.72% |
| daily turnover | 3.9% |
| cost-model cost a year | 0.67% |
| long leg / short leg excess return a year | -0.34% / -0.59% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.16 | 0.02 | -0.07 | -0.01 | 0.05 | -0.78 | -0.05 | -0.57 | -0.16 | 0.21 | 0.26 | 0.20 | 0.21 | -0.11 | 0.80 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.64 | -0.36 | -1.72% | 0.50% | 3.9% |
| 2 | -0.65 | -0.42 | -1.75% | 0.37% | 2.9% |
| 5 | -0.66 | -0.45 | -1.77% | 0.32% | 2.5% |
| 10 | -0.66 | -0.45 | -1.76% | 0.29% | 2.3% |
| 20 | -0.66 | -0.46 | -1.75% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.74 | -0.76 | -0.77 | -0.78 | -0.77 | -0.77 | -0.78 | -0.80 | -0.79 | -0.80 | -0.79 | -0.79 | -0.80 | -0.79 | -0.77 | -0.78 | -0.78 | -0.78 | -0.80 | -0.79 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.07 | -0.07 | -0.35 |
| 2013 | -0.17 | -0.08 | -0.40 |
| 2014 | -0.56 | -1.06 | -1.45 |
| 2015 | -1.78 | -1.68 | -1.92 |
| 2016 | -0.12 | 0.41 | 0.11 |
| 2017 | -1.12 | -1.22 | -1.54 |
| 2018 | -0.38 | 0.02 | -0.26 |
| 2019 | -0.74 | 0.32 | 0.12 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.76 | -0.89 | -0.61 |
