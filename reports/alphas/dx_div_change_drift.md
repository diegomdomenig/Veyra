# dx_div_change_drift

Dividend changes at the ex-date: +1 for initiations (first payment in 504 sessions) and raises over 15%, -1 for cuts over 10% and for an omitted quarterly payment (1.5x the last gap + 10 sessions), held h sessions (a later ordinary payment ends it) [h=120, rank].

Family D, catalogue idea CA11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0026 |
| IC information ratio, annualised | -0.52 |
| IC t-stat (Newey-West, 10 lags) | -1.55 |
| years with positive IC | 25% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | 0.0092 / 2.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.95 |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, best half-life | 0.35 |
| **Sharpe, net of 5 bps/side** | **-0.03** |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 3.7% |
| cost-model cost a year | 0.59% |
| long leg / short leg excess return a year | 0.26% / 0.39% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.13 | -0.02 | -0.01 | 0.07 | -0.04 | 0.14 | 0.01 | 0.20 | 0.01 | -0.05 | -0.12 | 0.06 | -0.07 | 0.04 | 0.09 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.32 | -0.42% | 0.81% | 6.4% |
| 2 | -0.08 | 0.35 | -0.15% | 0.60% | 4.8% |
| 5 | -0.04 | 0.36 | -0.08% | 0.52% | 4.1% |
| 10 | -0.03 | 0.35 | -0.06% | 0.47% | 3.7% |
| 20 | -0.06 | 0.30 | -0.11% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.26 | -0.28 | -0.28 | -0.28 | -0.31 | -0.30 | -0.32 | -0.35 | -0.34 | -0.29 | -0.34 | -0.33 | -0.29 | -0.32 | -0.37 | -0.37 | -0.37 | -0.38 | -0.39 | -0.36 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.47 | 0.68 | 0.26 |
| 2013 | -0.77 | 1.03 | 0.59 |
| 2014 | -0.21 | 0.93 | 0.47 |
| 2015 | -0.37 | 1.49 | 1.15 |
| 2016 | 0.71 | 0.55 | 0.24 |
| 2017 | -0.72 | 1.41 | 1.03 |
| 2018 | 0.21 | -1.57 | -1.97 |
| 2019 | -0.45 | -1.54 | -1.89 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | -0.35 | -0.29 |
