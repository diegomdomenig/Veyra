# dx_div_change_drift__h60_z

Dividend changes at the ex-date: +1 for initiations (first payment in 504 sessions) and raises over 15%, -1 for cuts over 10% and for an omitted quarterly payment (1.5x the last gap + 10 sessions), held h sessions (a later ordinary payment ends it) [h=60, z].

Family D, catalogue idea CA11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.27 |
| IC t-stat (Newey-West, 10 lags) | -0.80 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, best half-life | 0.43 |
| **Sharpe, net of 5 bps/side** | **0.02** |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -0.01 |
| annual return, net of 5 bps | 0.04% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.47% |
| long leg / short leg excess return a year | 0.63% / 0.05% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.10 | -0.05 | 0.01 | 0.03 | -0.07 | 0.08 | 0.01 | 0.14 | 0.02 | 0.02 | -0.05 | 0.10 | -0.01 | 0.04 | 0.06 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | 0.29 | -0.64% | 0.93% | 7.4% |
| 2 | -0.15 | 0.33 | -0.28% | 0.65% | 5.2% |
| 5 | -0.08 | 0.36 | -0.14% | 0.55% | 4.4% |
| 10 | -0.01 | 0.40 | -0.02% | 0.48% | 3.8% |
| 20 | 0.02 | 0.43 | 0.04% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.16 | -0.16 | -0.17 | -0.17 | -0.20 | -0.21 | -0.26 | -0.25 | -0.21 | -0.27 | -0.28 | -0.28 | -0.35 | -0.40 | -0.37 | -0.33 | -0.36 | -0.39 | -0.39 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.16 | 1.53 | 1.11 |
| 2013 | -0.38 | 1.26 | 0.83 |
| 2014 | -0.18 | 0.67 | 0.19 |
| 2015 | -0.32 | 1.33 | 0.94 |
| 2016 | 0.39 | 0.05 | -0.32 |
| 2017 | -0.71 | 1.54 | 1.14 |
| 2018 | 0.39 | -1.49 | -1.92 |
| 2019 | -0.12 | -1.15 | -1.51 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.16 | -0.15 |
