# dx_jump_drift__w126_rank

Sum of signed jump returns (5-minute to 15:30 and overnight) over W sessions, over 63-session volatility [W=126, rank].

Family D, catalogue idea M7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.72 |
| IC t-stat (Newey-West, 10 lags) | 1.95 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, best half-life | 0.08 |
| **Sharpe, net of 5 bps/side** | **-0.29** |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | -0.45% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.40% |
| long leg / short leg excess return a year | 0.29% / -0.15% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 97% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.10 | 0.15 | 0.02 | 0.03 | 0.01 | 0.58 | 0.00 | 0.18 | 0.12 | -0.20 | -0.13 | -0.26 | -0.13 | 0.10 | 0.42 | -0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.72 | 0.02 | -1.06% | 0.84% | 6.6% |
| 2 | -0.54 | -0.02 | -0.80% | 0.51% | 4.1% |
| 5 | -0.47 | -0.02 | -0.70% | 0.42% | 3.3% |
| 10 | -0.39 | 0.02 | -0.59% | 0.37% | 2.9% |
| 20 | -0.29 | 0.08 | -0.45% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.20 | 0.21 | 0.20 | 0.19 | 0.18 | 0.18 | 0.21 | 0.20 | 0.19 | 0.21 | 0.21 | 0.23 | 0.21 | 0.20 | 0.19 | 0.19 | 0.21 | 0.20 | 0.19 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.26 | -0.13 | -0.50 |
| 2013 | 0.29 | 0.51 | 0.07 |
| 2014 | 0.14 | 0.66 | 0.23 |
| 2015 | 0.57 | -0.40 | -0.80 |
| 2016 | -0.25 | -2.23 | -2.61 |
| 2017 | 0.39 | 0.78 | 0.44 |
| 2018 | 0.25 | 1.46 | 1.14 |
| 2019 | -0.04 | -0.13 | -0.50 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.25 | 0.19 |
