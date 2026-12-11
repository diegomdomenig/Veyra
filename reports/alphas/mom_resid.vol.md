# mom_resid.vol

12-1 month industry-relative return over its volatility (residual momentum).

Family C, catalogue idea C2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0097 |
| IC information ratio, annualised | 1.46 |
| IC t-stat (Newey-West, 10 lags) | 4.13 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, best half-life | 0.38 |
| **Sharpe, net of 5 bps/side** | **0.14** |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | 0.14 |
| annual return, net of 5 bps | 0.39% |
| daily turnover | 3.6% |
| cost-model cost a year | 0.44% |
| long leg / short leg excess return a year | 0.94% / 0.15% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 86% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.17 | 0.10 | 0.08 | 0.01 | -0.03 | 0.87 | 0.03 | 0.35 | 0.10 | -0.28 | -0.28 | -0.22 | -0.25 | 0.16 | 0.83 | -0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.46 | -0.12% | 1.21% | 9.6% |
| 2 | 0.13 | 0.42 | 0.36% | 0.60% | 4.7% |
| 5 | 0.14 | 0.38 | 0.39% | 0.45% | 3.6% |
| 10 | 0.12 | 0.34 | 0.35% | 0.38% | 3.0% |
| 20 | 0.11 | 0.31 | 0.31% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.97 | 0.92 | 0.88 | 0.87 | 0.89 | 0.89 | 0.89 | 0.88 | 0.86 | 0.84 | 0.82 | 0.83 | 0.83 | 0.80 | 0.78 | 0.78 | 0.78 | 0.77 | 0.76 | 0.75 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.95 | 0.34 | 0.06 |
| 2013 | 0.57 | 0.39 | 0.02 |
| 2014 | 0.98 | 0.69 | 0.35 |
| 2015 | 2.61 | 2.03 | 1.85 |
| 2016 | -0.24 | -1.38 | -1.63 |
| 2017 | 1.32 | 0.91 | 0.64 |
| 2018 | 1.33 | 0.64 | 0.42 |
| 2019 | 0.23 | -0.55 | -0.74 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.83 | 1.08 | 1.01 |
