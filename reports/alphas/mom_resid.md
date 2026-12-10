# mom_resid

12-1 month industry-relative return over its volatility (residual momentum).

Family C, catalogue idea C2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0098 |
| IC information ratio, annualised | 1.46 |
| IC t-stat (Newey-West, 10 lags) | 4.13 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, best half-life | 0.41 |
| **Sharpe, net of 5 bps/side** | **0.21** |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | 0.19 |
| annual return, net of 5 bps | 0.71% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.48% |
| long leg / short leg excess return a year | 0.93% / 0.45% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 86% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.18 | 0.09 | 0.08 | 0.01 | 0.91 | 0.04 | 0.41 | 0.09 | -0.33 | 0.87 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.06 | 0.48 | 0.19% | 1.16% | 9.2% |
| 2 | 0.20 | 0.44 | 0.68% | 0.56% | 4.4% |
| 5 | 0.21 | 0.41 | 0.71% | 0.41% | 3.3% |
| 10 | 0.20 | 0.37 | 0.65% | 0.34% | 2.7% |
| 20 | 0.17 | 0.33 | 0.56% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.98 | 0.93 | 0.89 | 0.89 | 0.90 | 0.90 | 0.90 | 0.89 | 0.88 | 0.86 | 0.84 | 0.85 | 0.85 | 0.83 | 0.80 | 0.80 | 0.80 | 0.79 | 0.78 | 0.77 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.96 | 0.42 | 0.20 |
| 2013 | 0.56 | 0.59 | 0.29 |
| 2014 | 0.96 | 0.83 | 0.57 |
| 2015 | 2.64 | 1.85 | 1.70 |
| 2016 | -0.25 | -1.15 | -1.35 |
| 2017 | 1.33 | 0.96 | 0.75 |
| 2018 | 1.31 | 0.38 | 0.19 |
| 2019 | 0.28 | -0.48 | -0.64 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.84 | 1.08 | 1.00 |
