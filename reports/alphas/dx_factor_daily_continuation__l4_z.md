# dx_factor_daily_continuation__l4_z

Style-factor part of the last L sessions' return (continues) minus the stock-specific part (reverts) [L=4, z].

Family D, catalogue idea X2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0060 |
| IC information ratio, annualised | 1.77 |
| IC t-stat (Newey-West, 10 lags) | 4.14 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, best half-life | 0.44 |
| **Sharpe, net of 5 bps/side** | **-0.23** |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.68% |
| daily turnover | 13.7% |
| cost-model cost a year | 2.86% |
| long leg / short leg excess return a year | 0.73% / 0.55% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.30 | 0.08 | -0.16 | -0.06 | 0.14 | -0.39 | -0.40 | -0.12 | -0.20 | 0.15 | 0.24 | 0.12 | 0.20 | -0.09 | 0.42 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.61 | 0.96 | -6.57% | 8.75% | 69.4% |
| 2 | -1.11 | 0.84 | -2.78% | 4.65% | 36.9% |
| 5 | -0.51 | 0.82 | -1.31% | 3.17% | 25.1% |
| 10 | -0.26 | 0.69 | -0.71% | 2.32% | 18.4% |
| 20 | -0.23 | 0.44 | -0.68% | 1.72% | 13.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.60 | 0.11 | 0.02 | 0.14 | 0.27 | 0.31 | 0.25 | 0.03 | -0.08 | -0.08 | -0.10 | -0.05 | -0.09 | -0.05 | -0.01 | 0.02 | -0.08 | -0.06 | -0.09 | -0.16 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.53 | 3.02 | 2.28 |
| 2013 | 0.36 | 1.33 | 0.52 |
| 2014 | 0.74 | -0.69 | -1.31 |
| 2015 | 0.84 | -0.96 | -1.58 |
| 2016 | 0.12 | 2.14 | 1.53 |
| 2017 | 0.54 | 0.20 | -0.53 |
| 2018 | 0.72 | -1.07 | -1.71 |
| 2019 | 0.96 | 0.02 | -0.66 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.62 | 0.42 | 0.80 |
