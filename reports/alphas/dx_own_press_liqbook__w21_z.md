# dx_own_press_liqbook__w21_z

Holder pressure, each holder weighted by the stock's book weight x its liquidity percentile in the book: 21-session book return; orthogonalised [w=21, z].

Family D, catalogue idea O2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.36 |
| IC t-stat (Newey-West, 10 lags) | 3.64 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.12 |
| Sharpe, gross, best half-life | 0.91 |
| **Sharpe, net of 5 bps/side** | **0.41** |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 0.87% |
| daily turnover | 6.4% |
| cost-model cost a year | 1.25% |
| long leg / short leg excess return a year | 1.06% / 0.85% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.11 | -0.03 | 0.02 | 0.05 | -0.02 | 0.04 | 0.10 | 0.04 | -0.02 | -0.02 | -0.04 | -0.08 | -0.04 | 0.02 | 0.03 | 0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.85 | 1.12 | -1.85% | 4.03% | 32.0% |
| 2 | -0.07 | 0.92 | -0.15% | 1.85% | 14.7% |
| 5 | 0.19 | 0.93 | 0.39% | 1.32% | 10.5% |
| 10 | 0.34 | 0.95 | 0.72% | 1.03% | 8.2% |
| 20 | 0.41 | 0.91 | 0.87% | 0.80% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.30 | 0.21 | 0.21 | 0.22 | 0.16 | 0.12 | 0.14 | 0.15 | 0.11 | 0.08 | 0.08 | 0.07 | 0.15 | 0.13 | 0.09 | 0.04 | 0.05 | 0.05 | 0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.26 | 0.95 | 0.36 |
| 2013 | 0.65 | 0.27 | -0.31 |
| 2014 | 0.76 | 1.04 | 0.56 |
| 2015 | 0.17 | 0.08 | -0.43 |
| 2016 | 0.38 | 1.24 | 0.83 |
| 2017 | -0.36 | 0.63 | 0.13 |
| 2018 | 0.69 | 2.48 | 1.96 |
| 2019 | 0.41 | 0.55 | 0.07 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.36 | 0.36 |
