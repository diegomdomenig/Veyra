# dx_constraining_lang

Constraining language: minus the change in the constraining-word share of 10-K Item 7 against the previous 10-K, top leverage quintile only; held h sessions [h=126, rank].

Family D, catalogue idea TX12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0056 |
| IC information ratio, annualised | -0.99 |
| IC t-stat (Newey-West, 10 lags) | -1.82 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | -0.43 |
| Sharpe, gross, best half-life | -0.43 |
| **Sharpe, net of 5 bps/side** | **-0.80** |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -2.20 |
| annual return, net of 5 bps | -2.56% |
| daily turnover | 8.4% |
| cost-model cost a year | 7.26% |
| long leg / short leg excess return a year | -1.17% / -0.29% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 6% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.00 | -0.05 | 0.04 | -0.02 | -0.01 | 0.02 | -0.03 | 0.04 | -0.01 | -0.01 | -0.01 | 0.02 | 0.02 | 0.02 | 0.01 | -0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | -0.43 | -2.56% | 1.06% | 8.4% |
| 2 | -1.05 | -0.81 | -2.66% | 0.35% | 2.8% |
| 5 | -1.03 | -0.81 | -2.63% | 0.32% | 2.5% |
| 10 | -1.07 | -0.85 | -2.72% | 0.31% | 2.4% |
| 20 | -1.10 | -0.89 | -2.83% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.56 | -0.52 | -0.52 | -0.62 | -0.61 | -0.58 | -0.61 | -0.50 | -0.49 | -0.48 | -0.43 | -0.41 | -0.40 | -0.37 | -0.32 | -0.40 | -0.41 | -0.44 | -0.49 | -0.39 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.72 | -0.34 | -0.72 |
| 2013 | -0.35 | -1.73 | -2.10 |
| 2014 | -0.38 | 1.53 | 1.14 |
| 2015 | -1.63 | 0.09 | -0.30 |
| 2016 | -0.33 | -2.40 | -2.88 |
| 2017 | -1.20 | 0.28 | -0.19 |
| 2018 | -0.34 | 0.14 | -0.22 |
| 2019 | -0.96 | -0.37 | -0.64 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |
