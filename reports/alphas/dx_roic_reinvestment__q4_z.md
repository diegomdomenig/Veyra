# dx_roic_reinvestment__q4_z

Incremental ROIC x reinvestment: rank of (change in TTM operating income / change in invested capital) times rank of invested-capital growth over q quarters, for firms whose invested capital (assets - current liabilities - cash) grew over 15% [q=4, z].

Family D, catalogue idea FN13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 0.98 |
| IC t-stat (Newey-West, 10 lags) | 2.82 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, best half-life | 0.15 |
| **Sharpe, net of 5 bps/side** | **-0.10** |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | -0.37% |
| daily turnover | 5.3% |
| cost-model cost a year | 1.63% |
| long leg / short leg excess return a year | 0.28% / 0.23% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 21% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.01 | 0.07 | -0.04 | 0.02 | 0.07 | 0.22 | -0.01 | 0.10 | -0.04 | -0.11 | -0.11 | -0.00 | -0.02 | 0.24 | 0.12 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.15 | -0.37% | 0.67% | 5.3% |
| 2 | -0.40 | -0.11 | -0.81% | 0.33% | 2.6% |
| 5 | -0.41 | -0.14 | -0.83% | 0.31% | 2.4% |
| 10 | -0.41 | -0.14 | -0.82% | 0.29% | 2.3% |
| 20 | -0.39 | -0.13 | -0.79% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.41 | 0.43 | 0.41 | 0.38 | 0.37 | 0.38 | 0.38 | 0.38 | 0.36 | 0.35 | 0.32 | 0.31 | 0.35 | 0.33 | 0.34 | 0.31 | 0.27 | 0.26 | 0.28 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.52 | 0.45 | 0.18 |
| 2013 | 0.49 | -0.02 | -0.32 |
| 2014 | 0.10 | -0.39 | -0.66 |
| 2015 | 0.72 | 1.04 | 0.80 |
| 2016 | 0.11 | 0.22 | -0.02 |
| 2017 | 0.79 | 0.24 | -0.02 |
| 2018 | 0.71 | 0.43 | 0.19 |
| 2019 | 0.07 | -0.83 | -1.07 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.45 | 0.59 |
