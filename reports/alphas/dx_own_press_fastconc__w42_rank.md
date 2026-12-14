# dx_own_press_fastconc__w42_rank

Holder pressure, holders weighted by Herfindahl x turnover percentiles: leave-one-out 42-session book return of active 13F holders; orthogonalised [w=42, rank].

Family D, catalogue idea O2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 0.96 |
| IC t-stat (Newey-West, 10 lags) | 2.52 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 1.39 |
| Sharpe, gross, best half-life | 1.01 |
| **Sharpe, net of 5 bps/side** | **0.37** |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | 0.21 |
| annual return, net of 5 bps | 0.66% |
| daily turnover | 7.1% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year | 1.17% / 0.64% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.05 | -0.01 | 0.01 | 0.02 | -0.03 | 0.03 | 0.12 | -0.02 | -0.02 | 0.03 | -0.06 | -0.06 | -0.07 | 0.02 | 0.03 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.35 | 1.39 | -0.64% | 2.92% | 23.2% |
| 2 | 0.34 | 1.21 | 0.62% | 1.30% | 10.3% |
| 5 | 0.37 | 1.01 | 0.66% | 0.90% | 7.1% |
| 10 | 0.32 | 0.85 | 0.57% | 0.71% | 5.6% |
| 20 | 0.27 | 0.73 | 0.49% | 0.57% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.28 | 0.22 | 0.17 | 0.17 | 0.10 | 0.08 | 0.11 | 0.15 | 0.13 | 0.08 | 0.08 | 0.08 | 0.11 | 0.09 | 0.03 | 0.02 | 0.01 | -0.03 | -0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.69 | 1.94 | 1.15 |
| 2013 | 0.19 | 0.43 | -0.44 |
| 2014 | 0.50 | 1.54 | 0.80 |
| 2015 | 0.09 | -0.16 | -0.75 |
| 2016 | 0.34 | 1.75 | 1.21 |
| 2017 | -0.24 | 0.93 | 0.26 |
| 2018 | 0.56 | 1.28 | 0.70 |
| 2019 | 0.41 | 0.51 | -0.07 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.33 | 0.21 |
