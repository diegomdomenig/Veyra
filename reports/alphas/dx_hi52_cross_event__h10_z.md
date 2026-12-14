# dx_hi52_cross_event__h10_z

Held H sessions after a first cross of the 52-week high or low on 1.5x volume (both long; Huddart, Lang & Yetman 2009) [H=10, z].

Family D, catalogue idea P4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.07 |
| IC t-stat (Newey-West, 10 lags) | 0.21 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0041 / 0.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.80 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, best half-life | 0.70 |
| **Sharpe, net of 5 bps/side** | **0.08** |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 0.13% |
| daily turnover | 6.0% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year | 0.93% / 0.22% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.22 | -0.20 | -0.09 | 0.07 | -0.01 | -0.07 | 0.08 | 0.09 | 0.09 | 0.28 | 0.03 | -0.08 | -0.03 | -0.04 | 0.02 | 0.13 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | 0.28 | -2.83% | 3.58% | 28.4% |
| 2 | -0.33 | 0.46 | -1.04% | 2.25% | 17.8% |
| 5 | -0.15 | 0.61 | -0.37% | 1.60% | 12.7% |
| 10 | -0.04 | 0.67 | -0.08% | 1.12% | 8.9% |
| 20 | 0.08 | 0.70 | 0.13% | 0.76% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | -0.12 | -0.07 | 0.04 | 0.15 | 0.15 | 0.04 | 0.05 | 0.02 | -0.03 | 0.05 | 0.09 | 0.13 | 0.11 | 0.11 | 0.15 | 0.16 | 0.20 | 0.16 | 0.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.03 | 0.11 | -0.44 |
| 2013 | 0.06 | 0.91 | 0.27 |
| 2014 | 0.92 | 1.68 | 1.03 |
| 2015 | 0.61 | 1.43 | 0.85 |
| 2016 | -0.43 | -0.90 | -1.55 |
| 2017 | -0.59 | 0.12 | -0.64 |
| 2018 | -0.15 | -0.30 | -0.93 |
| 2019 | -0.14 | 2.34 | 1.78 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.14 | -0.36 |
