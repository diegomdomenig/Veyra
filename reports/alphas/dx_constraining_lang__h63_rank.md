# dx_constraining_lang__h63_rank

Constraining language: minus the change in the constraining-word share of 10-K Item 7 against the previous 10-K, top leverage quintile only; held h sessions [h=63, rank].

Family D, catalogue idea TX12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0042 |
| IC information ratio, annualised | -0.76 |
| IC t-stat (Newey-West, 10 lags) | -1.01 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.67 |
| Sharpe, gross, best half-life | -0.69 |
| **Sharpe, net of 5 bps/side** | **-0.90** |
| Sharpe, net, traded one session later | -0.96 |
| Sharpe, net of the cost model ($100M) | -0.97 |
| annual return, net of 5 bps | -2.39% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.48% |
| long leg / short leg excess return a year | -0.00% / -1.84% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 3% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.03 | 0.01 | 0.00 | -0.03 | -0.07 | 0.03 | 0.02 | 0.05 | 0.01 | -0.02 | -0.03 | 0.01 | -0.07 | 0.04 | 0.02 | -0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.05 | -0.67 | -2.44% | 0.82% | 6.5% |
| 2 | -0.97 | -0.74 | -2.51% | 0.35% | 2.8% |
| 5 | -0.95 | -0.72 | -2.44% | 0.32% | 2.6% |
| 10 | -0.93 | -0.71 | -2.41% | 0.31% | 2.5% |
| 20 | -0.90 | -0.69 | -2.39% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.42 | -0.54 | -0.50 | -0.59 | -0.56 | -0.61 | -0.56 | -0.55 | -0.54 | -0.45 | -0.29 | -0.32 | -0.16 | -0.34 | -0.33 | -0.64 | -0.52 | -0.64 | -0.75 | -0.66 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.25 | 0.62 | 0.43 |
| 2013 | -1.61 | -0.06 | -0.32 |
| 2014 | 2.07 | -0.20 | -0.41 |
| 2015 | 0.17 | -0.44 | -0.64 |
| 2016 | -1.61 | -1.36 | -1.56 |
| 2017 | -0.73 | -1.83 | -2.05 |
| 2018 | -1.64 | -0.55 | -0.75 |
| 2019 | -1.24 | -1.81 | -2.03 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |
