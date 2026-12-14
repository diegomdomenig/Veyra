# dx_div_change_drift__h240_z

Dividend changes at the ex-date: +1 for initiations (first payment in 504 sessions) and raises over 15%, -1 for cuts over 10% and for an omitted quarterly payment (1.5x the last gap + 10 sessions), held h sessions (a later ordinary payment ends it) [h=240, z].

Family D, catalogue idea CA11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -0.49 |
| IC t-stat (Newey-West, 10 lags) | -1.46 |
| years with positive IC | 25% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | 0.0092 / 2.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.93 |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, best half-life | 0.32 |
| **Sharpe, net of 5 bps/side** | **-0.03** |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.56% |
| long leg / short leg excess return a year | 0.33% / 0.30% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.13 | -0.02 | -0.02 | 0.06 | -0.04 | 0.17 | 0.02 | 0.21 | 0.01 | -0.04 | -0.14 | 0.04 | -0.08 | 0.06 | 0.10 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.32 | -0.35% | 0.76% | 6.0% |
| 2 | -0.06 | 0.34 | -0.13% | 0.57% | 4.5% |
| 5 | -0.03 | 0.34 | -0.07% | 0.50% | 4.0% |
| 10 | -0.03 | 0.32 | -0.06% | 0.45% | 3.5% |
| 20 | -0.06 | 0.28 | -0.11% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | -0.25 | -0.25 | -0.24 | -0.28 | -0.29 | -0.32 | -0.35 | -0.34 | -0.30 | -0.33 | -0.30 | -0.27 | -0.30 | -0.34 | -0.37 | -0.36 | -0.36 | -0.38 | -0.35 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.37 | 0.68 | 0.26 |
| 2013 | -0.74 | 1.21 | 0.79 |
| 2014 | -0.27 | 0.60 | 0.15 |
| 2015 | -0.28 | 1.52 | 1.22 |
| 2016 | 0.61 | 0.07 | -0.21 |
| 2017 | -0.68 | 1.23 | 0.87 |
| 2018 | 0.24 | -0.76 | -1.15 |
| 2019 | -0.39 | -1.46 | -1.76 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | -0.25 | -0.29 |
