# rx_comp_mut_mom_6m_xown

Mutual named competitors (10-K): their 126-session residual return, orthogonalised to own 12-1 momentum each session.

Family B, catalogue idea B5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 0.91 |
| IC t-stat (Newey-West, 10 lags) | 2.56 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, best half-life | 0.85 |
| **Sharpe, net of 5 bps/side** | **0.54** |
| Sharpe, net, traded one session later | 0.54 |
| Sharpe, net of the cost model ($100M) | 0.46 |
| annual return, net of 5 bps | 1.27% |
| daily turnover | 3.8% |
| cost-model cost a year | 0.67% |
| long leg / short leg excess return a year | 2.67% / -0.73% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 21% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.07 | -0.01 | 0.05 | 0.03 | -0.02 | 0.16 | 0.08 | 0.01 | 0.04 | -0.08 | -0.07 | -0.08 | -0.06 | 0.01 | 0.05 | 0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.15 | 0.86 | 0.43% | 1.73% | 13.7% |
| 2 | 0.49 | 0.87 | 1.15% | 0.64% | 5.0% |
| 5 | 0.54 | 0.85 | 1.27% | 0.47% | 3.8% |
| 10 | 0.51 | 0.79 | 1.19% | 0.40% | 3.2% |
| 20 | 0.44 | 0.69 | 1.02% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.40 | 0.47 | 0.47 | 0.49 | 0.48 | 0.45 | 0.47 | 0.49 | 0.44 | 0.47 | 0.47 | 0.41 | 0.40 | 0.37 | 0.34 | 0.33 | 0.32 | 0.34 | 0.38 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.59 | 0.71 | 0.35 |
| 2013 | 0.55 | 1.38 | 1.03 |
| 2014 | 0.58 | 1.73 | 1.42 |
| 2015 | -0.28 | 0.36 | 0.08 |
| 2016 | 0.65 | 0.59 | 0.28 |
| 2017 | 0.67 | 0.21 | -0.07 |
| 2018 | -0.14 | 0.46 | 0.18 |
| 2019 | 0.81 | 1.51 | 1.20 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.19 | 0.69 |
