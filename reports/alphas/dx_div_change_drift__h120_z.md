# dx_div_change_drift__h120_z

Dividend changes at the ex-date: +1 for initiations (first payment in 504 sessions) and raises over 15%, -1 for cuts over 10% and for an omitted quarterly payment (1.5x the last gap + 10 sessions), held h sessions (a later ordinary payment ends it) [h=120, z].

Family D, catalogue idea CA11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0025 |
| IC information ratio, annualised | -0.51 |
| IC t-stat (Newey-West, 10 lags) | -1.53 |
| years with positive IC | 25% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | 0.0093 / 2.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.97 |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, best half-life | 0.35 |
| **Sharpe, net of 5 bps/side** | **-0.03** |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 3.7% |
| cost-model cost a year | 0.58% |
| long leg / short leg excess return a year | 0.27% / 0.37% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.13 | -0.02 | -0.01 | 0.07 | -0.04 | 0.14 | 0.01 | 0.20 | 0.01 | -0.04 | -0.11 | 0.07 | -0.07 | 0.04 | 0.08 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.33 | -0.41% | 0.81% | 6.4% |
| 2 | -0.08 | 0.36 | -0.15% | 0.60% | 4.7% |
| 5 | -0.04 | 0.36 | -0.08% | 0.52% | 4.1% |
| 10 | -0.03 | 0.35 | -0.06% | 0.47% | 3.7% |
| 20 | -0.06 | 0.30 | -0.12% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.25 | -0.28 | -0.27 | -0.28 | -0.31 | -0.29 | -0.31 | -0.35 | -0.33 | -0.28 | -0.33 | -0.32 | -0.28 | -0.32 | -0.37 | -0.37 | -0.37 | -0.38 | -0.39 | -0.36 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.45 | 0.75 | 0.33 |
| 2013 | -0.76 | 1.03 | 0.58 |
| 2014 | -0.21 | 0.91 | 0.45 |
| 2015 | -0.37 | 1.48 | 1.14 |
| 2016 | 0.71 | 0.53 | 0.22 |
| 2017 | -0.72 | 1.42 | 1.04 |
| 2018 | 0.21 | -1.56 | -1.97 |
| 2019 | -0.44 | -1.56 | -1.92 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | -0.34 | -0.28 |
