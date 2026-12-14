# dx_insider_gift_timing__h30_rank

Minus the number of large stock gifts (officers/directors, >= $1M and >= 5% of the holding) filed in the last h sessions [h=30, rank].

Family D, catalogue idea IN9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0056 |
| IC information ratio, annualised | 1.03 |
| IC t-stat (Newey-West, 10 lags) | 2.86 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.56 |
| Sharpe, gross, best half-life | -0.38 |
| **Sharpe, net of 5 bps/side** | **-0.78** |
| Sharpe, net, traded one session later | -0.74 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | -1.42% |
| daily turnover | 3.8% |
| cost-model cost a year | 0.52% |
| long leg / short leg excess return a year | 0.57% / -1.27% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.03 | -0.09 | 0.02 | -0.05 | -0.14 | -0.35 | 0.01 | -0.23 | -0.02 | 0.19 | 0.15 | 0.15 | 0.20 | -0.13 | 0.20 | -0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.35 | -0.56 | -2.75% | 1.35% | 10.7% |
| 2 | -1.10 | -0.52 | -2.22% | 0.92% | 7.3% |
| 5 | -0.99 | -0.48 | -1.97% | 0.75% | 6.0% |
| 10 | -0.88 | -0.43 | -1.69% | 0.62% | 4.9% |
| 20 | -0.78 | -0.38 | -1.42% | 0.47% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.56 | 0.53 | 0.51 | 0.52 | 0.54 | 0.54 | 0.54 | 0.55 | 0.48 | 0.39 | 0.45 | 0.42 | 0.43 | 0.43 | 0.48 | 0.48 | 0.52 | 0.55 | 0.50 | 0.44 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.19 | -0.74 | -1.16 |
| 2013 | 0.85 | 0.84 | 0.46 |
| 2014 | 0.59 | -1.12 | -1.56 |
| 2015 | 1.03 | -0.37 | -0.84 |
| 2016 | 0.06 | 1.45 | 1.03 |
| 2017 | 0.53 | -2.74 | -3.19 |
| 2018 | 0.36 | -0.23 | -0.57 |
| 2019 | 0.85 | -0.52 | -0.84 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.63 | 0.58 | 0.43 |
