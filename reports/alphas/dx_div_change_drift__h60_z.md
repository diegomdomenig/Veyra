# dx_div_change_drift__h60_z

Dividend changes at the ex-date: +1 for initiations (first payment in 504 sessions) and raises over 15%, -1 for cuts over 10% and for an omitted quarterly payment (1.5x the last gap + 10 sessions), held h sessions (a later ordinary payment ends it) [h=60, z].

Family D, catalogue idea CA11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0022 |
| IC information ratio, annualised | -0.43 |
| IC t-stat (Newey-West, 10 lags) | -1.26 |
| years with positive IC | 25% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | 0.0114 / 3.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.04 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, best half-life | 0.43 |
| **Sharpe, net of 5 bps/side** | **0.04** |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.01 |
| annual return, net of 5 bps | 0.06% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.50% |
| long leg / short leg excess return a year | 0.44% / 0.28% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.11 | -0.04 | 0.01 | 0.07 | -0.05 | 0.12 | 0.01 | 0.19 | 0.02 | -0.05 | -0.08 | 0.10 | -0.05 | 0.06 | 0.08 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.26 | 0.35 | -0.50% | 0.92% | 7.3% |
| 2 | -0.10 | 0.37 | -0.19% | 0.66% | 5.2% |
| 5 | -0.01 | 0.42 | -0.02% | 0.56% | 4.5% |
| 10 | 0.04 | 0.44 | 0.07% | 0.50% | 3.9% |
| 20 | 0.04 | 0.43 | 0.06% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.22 | -0.25 | -0.26 | -0.27 | -0.25 | -0.28 | -0.29 | -0.31 | -0.31 | -0.26 | -0.33 | -0.33 | -0.31 | -0.38 | -0.41 | -0.41 | -0.38 | -0.39 | -0.42 | -0.40 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.29 | 0.93 | 0.52 |
| 2013 | -0.56 | 1.35 | 0.92 |
| 2014 | -0.36 | 0.81 | 0.34 |
| 2015 | -0.33 | 1.58 | 1.21 |
| 2016 | 0.42 | 0.44 | 0.09 |
| 2017 | -0.59 | 1.36 | 0.98 |
| 2018 | 0.28 | -1.63 | -2.06 |
| 2019 | -0.30 | -1.28 | -1.64 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | -0.30 | -0.21 |
