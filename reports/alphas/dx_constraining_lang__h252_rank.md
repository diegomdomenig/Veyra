# dx_constraining_lang__h252_rank

Constraining language: minus the change in the constraining-word share of 10-K Item 7 against the previous 10-K, top leverage quintile only; held h sessions [h=252, rank].

Family D, catalogue idea TX12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0038 |
| IC information ratio, annualised | -0.71 |
| IC t-stat (Newey-West, 10 lags) | -1.81 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | -0.54 |
| Sharpe, gross, best half-life | -0.54 |
| **Sharpe, net of 5 bps/side** | **-0.80** |
| Sharpe, net, traded one session later | -0.81 |
| Sharpe, net of the cost model ($100M) | -1.01 |
| annual return, net of 5 bps | -2.42% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year | 0.80% / -2.43% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 12% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.02 | -0.02 | 0.03 | -0.04 | -0.05 | 0.02 | -0.02 | 0.02 | 0.04 | 0.00 | 0.02 | 0.04 | 0.03 | 0.00 | 0.01 | -0.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | -0.54 | -2.42% | 0.55% | 4.3% |
| 2 | -1.07 | -0.84 | -2.66% | 0.34% | 2.7% |
| 5 | -1.13 | -0.90 | -2.81% | 0.32% | 2.5% |
| 10 | -1.16 | -0.94 | -2.90% | 0.30% | 2.4% |
| 20 | -1.17 | -0.96 | -2.94% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.38 | -0.36 | -0.36 | -0.34 | -0.35 | -0.36 | -0.38 | -0.36 | -0.36 | -0.34 | -0.35 | -0.31 | -0.33 | -0.32 | -0.32 | -0.33 | -0.35 | -0.36 | -0.36 | -0.32 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.32 | 0.70 | 0.43 |
| 2013 | -0.14 | -0.46 | -0.76 |
| 2014 | 0.01 | 0.61 | 0.34 |
| 2015 | -1.09 | -0.98 | -1.23 |
| 2016 | -0.45 | -1.52 | -1.77 |
| 2017 | -0.26 | -0.24 | -0.50 |
| 2018 | -0.76 | -0.43 | -0.69 |
| 2019 | -0.69 | -1.86 | -2.13 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | 3.32 |
