# dx_hf_liquidity_shock__s10_z

Minus the rise of 5-minute price impact (|r| on sqrt dollar volume, to 15:30): mean over S sessions / mean of the 252 before [S=10, z].

Family D, catalogue idea M9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 0.90 |
| IC t-stat (Newey-West, 10 lags) | 2.44 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, best half-life | 0.31 |
| **Sharpe, net of 5 bps/side** | **0.07** |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 0.24% |
| daily turnover | 4.1% |
| cost-model cost a year | 0.68% |
| long leg / short leg excess return a year | 0.33% / 0.77% |
| beta to the equal-weighted market | -0.07 |
| universe coverage | 94% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.32 | -0.36 | 0.02 | 0.06 | 0.09 | 0.10 | 0.76 | 0.12 | 0.35 | 0.17 | -0.25 | -0.35 | -0.27 | -0.33 | 0.20 | 0.80 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.76 | 0.10 | -2.30% | 2.34% | 18.6% |
| 2 | -0.38 | 0.13 | -1.15% | 1.28% | 10.2% |
| 5 | -0.16 | 0.21 | -0.50% | 0.90% | 7.1% |
| 10 | -0.02 | 0.27 | -0.05% | 0.67% | 5.3% |
| 20 | 0.07 | 0.31 | 0.24% | 0.51% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.38 | 0.40 | 0.42 | 0.45 | 0.47 | 0.51 | 0.52 | 0.53 | 0.54 | 0.54 | 0.53 | 0.57 | 0.58 | 0.56 | 0.58 | 0.58 | 0.59 | 0.60 | 0.59 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.75 | 0.35 | 0.11 |
| 2013 | 0.57 | 0.72 | 0.37 |
| 2014 | 0.60 | 1.11 | 0.81 |
| 2015 | 1.43 | 1.56 | 1.38 |
| 2016 | -1.16 | -1.84 | -2.05 |
| 2017 | 0.18 | 0.06 | -0.21 |
| 2018 | 0.58 | 1.20 | 0.92 |
| 2019 | 0.19 | -0.23 | -0.40 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.53 | 0.41 |
