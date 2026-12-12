# rx_comp_sym_mom_12_1_xown

Named-competitor graph, both directions (10-K): competitors' 12-1 month residual return, orthogonalised to own 12-1 momentum each session.

Family B, catalogue idea B5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.96 |
| IC t-stat (Newey-West, 10 lags) | 2.91 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 1.03 |
| Sharpe, gross, best half-life | 0.98 |
| **Sharpe, net of 5 bps/side** | **0.58** |
| Sharpe, net, traded one session later | 0.57 |
| Sharpe, net of the cost model ($100M) | 0.53 |
| annual return, net of 5 bps | 0.85% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.41% |
| long leg / short leg excess return a year | 1.42% / -0.01% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 69% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.04 | 0.09 | -0.03 | -0.03 | -0.00 | 0.18 | -0.01 | 0.05 | -0.00 | -0.08 | -0.12 | -0.16 | -0.07 | 0.07 | 0.07 | 0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.11 | 1.03 | 0.18% | 1.20% | 9.5% |
| 2 | 0.53 | 1.06 | 0.77% | 0.52% | 4.1% |
| 5 | 0.58 | 1.02 | 0.85% | 0.39% | 3.1% |
| 10 | 0.58 | 0.98 | 0.85% | 0.33% | 2.6% |
| 20 | 0.55 | 0.92 | 0.81% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.28 | 0.25 | 0.27 | 0.26 | 0.27 | 0.26 | 0.26 | 0.24 | 0.26 | 0.25 | 0.25 | 0.26 | 0.25 | 0.25 | 0.26 | 0.26 | 0.27 | 0.26 | 0.24 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.48 | 0.77 | 0.31 |
| 2013 | 0.09 | 1.63 | 1.26 |
| 2014 | 0.37 | 1.19 | 0.82 |
| 2015 | 0.34 | 0.98 | 0.61 |
| 2016 | 0.34 | 0.47 | 0.07 |
| 2017 | 0.67 | 2.13 | 1.74 |
| 2018 | -0.08 | 0.07 | -0.32 |
| 2019 | 0.01 | 0.54 | 0.12 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.26 | 0.28 |
