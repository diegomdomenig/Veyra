# dx_own_press_fastconc__w10_rank

Holder pressure, holders weighted by Herfindahl x turnover percentiles: leave-one-out 10-session book return of active 13F holders; orthogonalised [w=10, rank].

Family D, catalogue idea O2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0054 |
| IC information ratio, annualised | 1.59 |
| IC t-stat (Newey-West, 10 lags) | 4.74 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.72 |
| Sharpe, gross, best half-life | 1.41 |
| **Sharpe, net of 5 bps/side** | **0.64** |
| Sharpe, net, traded one session later | 0.52 |
| Sharpe, net of the cost model ($100M) | 0.41 |
| annual return, net of 5 bps | 1.19% |
| daily turnover | 9.2% |
| cost-model cost a year | 1.58% |
| long leg / short leg excess return a year | 1.49% / 1.10% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.12 | -0.01 | 0.02 | 0.02 | -0.01 | 0.10 | 0.13 | 0.05 | -0.03 | -0.04 | -0.05 | -0.11 | -0.07 | 0.03 | 0.05 | 0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.37 | 1.72 | -2.56% | 5.52% | 43.8% |
| 2 | -0.17 | 1.45 | -0.31% | 2.75% | 21.8% |
| 5 | 0.17 | 1.40 | 0.32% | 2.00% | 15.9% |
| 10 | 0.45 | 1.42 | 0.82% | 1.54% | 12.2% |
| 20 | 0.64 | 1.41 | 1.19% | 1.16% | 9.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.54 | 0.36 | 0.21 | 0.14 | 0.18 | 0.11 | 0.08 | 0.13 | 0.23 | 0.27 | 0.18 | 0.24 | 0.28 | 0.35 | 0.27 | 0.23 | 0.15 | 0.15 | 0.22 | 0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.37 | 2.79 | 1.88 |
| 2013 | 0.26 | 1.80 | 0.81 |
| 2014 | 1.15 | 2.11 | 1.33 |
| 2015 | 1.22 | 0.77 | 0.02 |
| 2016 | 0.30 | 1.18 | 0.52 |
| 2017 | -0.07 | 0.56 | -0.23 |
| 2018 | 0.53 | 1.97 | 1.32 |
| 2019 | 0.53 | 0.53 | -0.21 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.61 | 0.52 |
